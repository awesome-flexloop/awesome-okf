---
type: Concept
title: 容器锁与临界区——list/dict/set 的并发协议
description: 每对象锁、Python 临界区的挂起恢复语义、乐观无锁读的失败回退路径，以及 borrowed reference 的替代方案
tags: [free-threading, locking, critical-section, container, cpython]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:18:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: 'PEP 703 – Section: Container Thread-Safety'
  - id: howto315-ext
    resource: https://docs.python.org/3.15/howto/free-threading-extensions.html
    title: C API Extension Support for Free Threading（临界区一节）
---

# 容器锁与临界区——list/dict/set 的并发协议

## 三层递进的设计

去掉 GIL 之后，`list`/`dict`/`set` 的每个操作都要回答一个问题：怎么在不串行化全局的前提下，避免 `ob_size` 与元素数组不一致？

答案是三层机制，按「是否加锁」排序：

| 层 | 机制 | 开销 | 适用 |
|---|---|---|---|
| L1 | 每对象锁 | 一次 `PyMutex` 加解锁 | 所有修改操作 |
| L2 | Python 临界区 | 加锁 + 栈管理 + 可能挂起 | 嵌套操作、可能阻塞的操作 |
| L3 | 乐观无锁读 | 一次原子读 + 条件自增 + 复核 | `list[i]`、`dict[k]`、迭代器 |

## L1：每对象锁（`ob_mutex`）

free-threading 构建下每个 `PyObject` 带一个 `PyMutex` 类型的 `ob_mutex` 字段（未加锁时只占 1 字节，非常轻量）。

**必须持有该锁的操作**（举例）：

- `list.append`、`list.insert`、`list.clear`、`list.__repr__`、`list.extend`
- `dict.__setitem__`、`PyDict_SetItem`、`dict.clear`
- `set.add`、`set.clear`、`setiter_iternext`

**无需锁、直接原子访问的操作**：

- `len(list)`、`len(dict)`、`len(set)`——只读一个字段

**需要同时锁两个对象的操作**：

- `list.extend(list/set/dict_items)` 的特化实现
- `list + list`、`list.__eq__(list)`、`dict.__eq__(dict)`

> ⚠️ **不要直接锁 `ob_mutex`**。官方文档明确警告：用 `PyMutex_Lock(&obj->ob_mutex)` 与临界区 API 混用同一把锁会导致死锁，因为 CPython 内部可能对**任意** Python 对象使用临界区。扩展类型需要自己的锁时，应在结构体里加独立的 `PyMutex` 字段。

## L2：Python 临界区（critical section）

### 为什么需要它

朴素加锁会引入 GIL 时代不存在的死锁：

```c
/* 线程 A */
Py_BEGIN_CRITICAL_SECTION(x);
  /* 内部调用触发对 y 的操作 */
  do_something(x);        /* 这里可能去锁 y */
Py_END_CRITICAL_SECTION();

/* 线程 B：反序拿锁 → 死锁 */
```

GIL 时代不会死锁，因为只有一把锁、且阻塞调用会自动释放它。

### 临界区的语义

临界区 = 建立在 `PyMutex` 之上的**死锁避免层**。每个线程维护一个「活跃临界区栈」。规则：

1. 进入时尝试获取对象的 mutex；若该对象已被自己或他人持有，**先挂起所有外层临界区**（释放它们的锁），再等待；
2. 嵌套操作完成时恢复最近一次被挂起的临界区；
3. 线程从 `ATTACHED` 转到 `DETACHED`（等价于旧语义的「释放 GIL」）时，自动挂起所有活跃临界区；
4. 遇到可能阻塞的操作（I/O、等锁）时同样挂起。

关键推论：**临界区不保证全程独占**。块内任何可能阻塞的调用都会让锁被临时释放，其他线程可以趁虚而入。这与「GIL 在阻塞调用时被释放」的行为同构。

### API

| 宏 / API | 用途 |
|---|---|
| `Py_BEGIN_CRITICAL_SECTION(obj)` / `Py_END_CRITICAL_SECTION` | 锁一个对象 |
| `Py_BEGIN_CRITICAL_SECTION2(a, b)` / `Py_END_CRITICAL_SECTION2` | 同时锁两个对象（按地址排序加锁，避免顺序死锁） |
| `PyCriticalSection` / `PyCriticalSection2`（3.15 起公共 API） | 可显式控制生命周期的形式 |

这些宏在**默认构建中是 no-op**，因此可以无条件写进代码、同时支持两种构建。

### 使用约束

- 必须成对出现，且在同一 C 作用域内（它们建立了新作用域）；
- 最多同时锁两个对象，更多对象必须重构代码；
- 不要指望嵌套临界区能「同时持有」多个锁——内层可能挂起外层；
- 保护纯内部状态时，普通 mutex 或 `threading.Lock` 更合适；临界区是为**保护 Python 对象**设计的。

## L3：乐观无锁读

`list[i]` / `dict[k]` / 迭代器 `next` / `x in list` 走无锁快路径。原因很实际：`dict` 存放模块的全局函数与类方法，是**天然高共享**的热点，若每次 `LOAD_METHOD` 都加锁，基本程序都无法扩展。

快路径算法（list 为例）：

```c
PyObject **ob_item = atomic_load(&a->ob_item);
PyObject *item = atomic_load(&ob_item[i]);
if (!item || !_Py_TRY_INCREF(item)) goto retry;
if (item != atomic_load(&ob_item[i]))      { Py_DECREF(item); goto retry; }
if (ob_item != atomic_load(&a->ob_item))   { Py_DECREF(item); goto retry; }
return item;
```

三次校验各自防一类竞态：元素被替换、数组被替换（扩容）、元素本身已销毁。任一步失败就落到加锁的 `retry` 路径。

> 这套机制的正确性依赖 QSBR：即使对象已被释放，其内存也不会在此期间被复用。见 [内存管理与安全回收](03-memory-management.md)。

## borrowed reference 的替代

GIL 时代这个写法是安全的：

```c
PyObject *item = PyList_GetItem(list, idx);
Py_INCREF(item);                     /* 中间没有线程能改 list */
```

free-threading 下，`PyList_GetItem` 与 `Py_INCREF` 之间对象可能已被释放。必须改用返回**强引用**的 API：

| borrowed（不安全） | strong（安全） |
|---|---|
| `PyList_GetItem` / `PyList_GET_ITEM` | `PyList_GetItemRef` |
| `PyDict_GetItem` / `PyDict_GetItemWithError` / `PyDict_GetItemString` | `PyDict_GetItemRef` / `PyDict_GetItemStringRef` |
| `PyDict_SetDefault` | `PyDict_SetDefaultRef` |
| `PyWeakref_GetObject` / `PyWeakref_GET_OBJECT` | `PyWeakref_GetRef` |
| `PyImport_AddModule` | `PyImport_AddModuleRef` |
| `PyCell_GET` | `PyCell_Get` |

`PyTuple_GetItem` 不需要替换（元组不可变）。另外，为解析关键字参数而使用 `PyDict_GetItem` 通常也是安全的——那些 dict 实际上是线程私有的。

## `PyDict_Next`：显式的例外

`PyDict_Next` **不加锁**。遍历可能被并发修改的 dict 时，必须自己包临界区：

```c
Py_BEGIN_CRITICAL_SECTION(dict);
PyObject *key, *value;
Py_ssize_t pos = 0;
while (PyDict_Next(dict, &pos, &key, &value)) {
    /* ... */
}
Py_END_CRITICAL_SECTION();
```

## Python 层的对等语义

内置类型的内部锁只为「不破坏数据结构」服务，**不为你的业务原子性服务**：

```python
# 即使有内部锁，这依然不是原子操作
d = {}
def bump(k):
    d[k] = d.get(k, 0) + 1      # 读-改-写，三步之间可被插入
```

需要业务原子性时，用 `threading.Lock`，不要指望内置类型的内部锁。官方文档对此有明确提示：**尽可能使用 `threading.Lock` 或其他同步原语，而不是依赖内置类型的内部锁**。

## 延伸阅读

- 应用层语义：[Python 层线程安全模型](06-thread-safety-model.md)
- 迁移实战：[C 扩展迁移三步法](../examples/c-extension-porting.md)
- 官方：[Thread Safety Guarantees](https://docs.python.org/3.15/builtins.html#threadsafety)
