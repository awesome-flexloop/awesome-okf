---
type: Example
title: C 扩展迁移三步法——从 GIL 依赖到 free-threading 兼容
description: 声明支持、审计借用引用、用临界区保护共享状态，附完整 C 代码与 TSAN 验证流程
tags: [free-threading, c-extension, c-api, 临界区, 迁移]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:38:00+08:00" }
sources:
  - id: howto315-ext
    resource: https://docs.python.org/3.15/howto/free-threading-extensions.html
    title: C API Extension Support for Free Threading
  - id: porting
    resource: https://py-free-threading.github.io/porting/
    title: Porting Extension Modules to Support Free-Threading
---

# C 扩展迁移三步法——从 GIL 依赖到 free-threading 兼容

## 先分清两件事

| 目标 | 含义 | 难度 |
|---|---|---|
| **能跑** | FT 构建下可导入、不崩，必要时自动回退 GIL | 低（加一行声明） |
| **能并行** | FT 构建下真正多线程安全，不重新启用 GIL | 高（审计 + 加锁 + 测试） |

绝大多数扩展应该先做到「能跑」（第一步），再逐步做到「能并行」。**不要跳过第一步直接改并发逻辑**——那会让你在两种失败模式之间来回调试。

## 第一步：声明支持（5 分钟）

### 多阶段初始化（推荐）

```c
static struct PyModuleDef_Slot module_slots[] = {
    /* ... 其他 slot ... */
#if PY_VERSION_HEX >= 0x030D0000
    {Py_mod_gil, Py_MOD_GIL_NOT_USED},
#endif
    {0, NULL}
};
```

要点：

- `PY_VERSION_HEX >= 0x030D0000` 是 3.13，因为 `Py_mod_gil` 从 3.13 才有；
- `Py_MOD_GIL_NOT_USED` 的含义是「本模块不需要 GIL」，**不是**「本模块已线程安全」；
- 若你还不确定线程安全，先别加这个 slot——让 CPython 自动回退 GIL 反而更安全。

### 单阶段初始化（遗留代码）

```c
static struct PyModuleDef moduledef = {
    PyModuleDef_HEAD_INIT, "mymodule", NULL, -1, my_methods,
};

PyMODINIT_FUNC
PyInit_mymodule(void)
{
    PyObject *m = PyModule_Create(&moduledef);
    if (m == NULL) {
        return NULL;
    }
#ifdef Py_GIL_DISABLED
    PyUnstable_Module_SetGIL(m, Py_MOD_GIL_NOT_USED);
#endif
    return m;
}
```

`PyUnstable_Module_SetGIL` 只在 FT 构建中存在，因此必须用 `#ifdef Py_GIL_DISABLED` 保护。

### 验证第一步

```bash
python3.15t -c "import mymodule, sys; print(sys._is_gil_enabled())"
# 输出 False → 声明生效
# 输出 True  → 未生效（检查 slot 是否被正确注册）
```

## 第二步：审计三类不安全用法

### 2.1 借用引用（borrowed reference）

```c
/* 危险：GIL 时代安全，FT 下不安全 */
PyObject *item = PyList_GetItem(list, idx);
Py_INCREF(item);                 /* item 可能已被别的线程释放 */
```

替换为强引用 API：

| 旧 | 新 |
|---|---|
| `PyList_GetItem` / `PyList_GET_ITEM` | `PyList_GetItemRef` |
| `PyDict_GetItem` / `PyDict_GetItemWithError` | `PyDict_GetItemRef` |
| `PyDict_GetItemString` | `PyDict_GetItemStringRef` |
| `PyDict_SetDefault` | `PyDict_SetDefaultRef` |
| `PyWeakref_GetObject` | `PyWeakref_GetRef` |
| `PyImport_AddModule` | `PyImport_AddModuleRef` |
| `PyCell_GET` | `PyCell_Get` |

```c
/* 安全 */
PyObject *item = PyList_GetItemRef(list, idx);
if (item == NULL) { return NULL; }   /* 同时处理了 IndexError */
/* 用完必须 Py_DECREF(item) */
```

需要兼容旧版本时用 `pythoncapi-compat` 提供回填实现。

### 2.2 直接读结构体字段

```c
/* 危险：字段可能被并发修改 */
long n = Py_SIZE(obj);
PyObject *t = obj->ob_type;          /* 应改为 Py_TYPE(obj) */
```

规则：**凡是可能被并发修改的字段，都不能直接读**；用访问器宏/函数。

### 2.3 不带锁的宏

`PyList_GET_ITEM`、`PyList_SET_ITEM`、`PySequence_Fast_GET_SIZE` 这些「零检查宏」在容器可能被并发修改时**不安全**。

```c
/* 危险 */
PyObject *x = PyList_GET_ITEM(list, 0);

/* 安全：加临界区 */
Py_BEGIN_CRITICAL_SECTION(list);
PyObject *x = Py_NewRef(PyList_GET_ITEM(list, 0));
Py_END_CRITICAL_SECTION();
```

## 第三步：用临界区保护共享状态

### 3.1 保护扩展对象的内部字段

假设扩展类型有一个计数器：

```c
typedef struct {
    PyObject_HEAD
    PyObject *count;        /* 内部计数对象 */
} CounterObject;
```

```c
/* 读 */
static PyObject *
Counter_get(CounterObject *self, void *closure)
{
    PyObject *result;
    Py_BEGIN_CRITICAL_SECTION(self);
    result = Py_NewRef(self->count);
    Py_END_CRITICAL_SECTION();
    return result;
}

/* 写（消费 new_count 的引用） */
static int
Counter_set(CounterObject *self, PyObject *new_count, void *closure)
{
    Py_BEGIN_CRITICAL_SECTION(self);
    Py_XSETREF(self->count, new_count);
    Py_END_CRITICAL_SECTION();
    return 0;
}
```

这些宏在默认构建中是 **no-op**，可以无条件保留。

### 3.2 保护跨对象操作

```c
/* 同时锁两个对象：按地址排序，实现自动避免顺序死锁 */
Py_BEGIN_CRITICAL_SECTION2(a, b);
/* 操作 a 与 b */
Py_END_CRITICAL_SECTION2();
```

### 3.3 遍历 dict

```c
Py_BEGIN_CRITICAL_SECTION(dict);
PyObject *key, *value;
Py_ssize_t pos = 0;
while (PyDict_Next(dict, &pos, &key, &value)) {
    /* PyDict_Next 本身不加锁，靠外层临界区保护 */
}
Py_END_CRITICAL_SECTION();
```

### 3.4 全局状态与缓存

```c
/* 情况一：全局缓存 → 用普通 PyMutex 保护（不是临界区） */
static PyMutex cache_lock = {0};
static PyObject *cache = NULL;   /* 受 cache_lock 保护 */

/* 情况二：可直接改线程局部 */
static _Thread_local int scratch[256];
```

官方建议：**临界区是为保护 Python 对象设计的**；保护纯内部状态时，用普通 `PyMutex` 或 `threading.Lock` 语义更清晰。

### 3.5 内存分配规则（容易忽略）

FT 构建强制要求：

- 只有 Python 对象用 object domain（`PyObject_Malloc` 等）分配；
- buffer / 存储 / 非 PyObject 结构必须用 `PyMem_Malloc`。

```c
/* 错误：用 object domain 分配 buffer */
char *buf = PyObject_Malloc(1024);

/* 正确 */
char *buf = PyMem_Malloc(1024);
```

## 第四步：验证

### 4.1 两种构建都要过测试

```bash
# 默认构建
python3.15 -m pytest tests/ -q

# FT 构建（GIL 开启，验证向后兼容）
PYTHON_GIL=1 python3.15t -m pytest tests/ -q

# FT 构建（GIL 关闭，验证并行正确性）
PYTHON_GIL=0 python3.15t -m pytest tests/ -q
```

### 4.2 TSAN 检测数据竞争

```bash
./configure --disable-gil --with-thread-sanitizer
make -j"$(nproc)"
```

TSAN 会报告 C 层的真实数据竞争。注意：CPython 自身在开发期也可能有已知 TSAN 报告，需要区分噪音与真问题。

### 4.3 压力测试

```python
"""用 Python 层压力测试触发竞态"""
import threading
import mymodule

errors = []

def hammer():
    try:
        for _ in range(10_000):
            mymodule.func()          # 反复调用被测函数
    except Exception as e:
        errors.append(e)

threads = [threading.Thread(target=hammer) for _ in range(16)]
[t.start() for t in threads]
[t.join() for t in threads]
print(f"errors={len(errors)}")
```

并发 bug 的特点是「单次跑不出来」。至少要跑 16 线程 × 1 万次。

## 构建配置

### Linux / macOS

```bash
python3.15t -m pip install -e .          # 自动使用 FT 头文件
```

### Windows（有坑）

官方 Windows 安装器的限制导致 `Py_GIL_DISABLED` **不会被自动定义**，必须手动传给编译器：

```
cl.exe /DPy_GIL_DISABLED=1 ...
```

在 `setup.py` 中：

```python
import sysconfig
extra = []
if sysconfig.get_config_var("Py_GIL_DISABLED"):
    extra.append(("Py_GIL_DISABLED", "1"))
```

### Limited API 的处理

FT 构建（3.14 及更早）不支持 Limited API / Stable ABI。若你原本用 `py_limited_api=True`：

```python
# 3.14 及更早的临时方案
setup(..., ext_modules=[..., Extension(..., py_limited_api=not sysconfig.get_config_var("Py_GIL_DISABLED"))])
```

3.15 起有正式方案（`abi3t`），见 [abi3t 轮子发布](abi3t-wheels.md)。

## 迁移检查清单

- [ ] 加了 `Py_mod_gil` slot 或 `PyUnstable_Module_SetGIL` 调用
- [ ] `import` 后 `sys._is_gil_enabled()` 为 False
- [ ] 所有 borrowed reference 用法已替换为 `*Ref` API
- [ ] 不再直接读可并发修改的结构体字段
- [ ] 共享状态有临界区或 `PyMutex` 保护
- [ ] 没有直接锁 `ob_mutex`
- [ ] buffer 用 `PyMem_Malloc`，对象用 object domain
- [ ] 三种模式（GIL / FT+GIL / FT 无 GIL）都通过测试
- [ ] TSAN 无新增报告
- [ ] 16 线程 × 1 万次压力测试通过

## 常见坑

| 症状 | 原因 |
|---|---|
| 加 slot 后崩溃 | slot 未在 `PyModuleDef_Slot` 数组末尾正确结束，或用了单阶段初始化却加多阶段 slot |
| GIL 仍被启用 | slot 写在了错误的模块定义上；或某个依赖先导入了不兼容扩展 |
| 偶发段错误 | 借用引用未替换；或直接锁了 `ob_mutex` 与临界区混用 |
| 死锁 | 临界区内做阻塞调用后又假设锁仍持有；或同时锁 >2 个对象 |
| Windows 编译报 `Py_GIL_DISABLED` 未定义 | 未手动 `/D` 传入 |

## 延伸阅读

- 临界区语义细节：[容器锁与临界区](../concepts/04-container-locks.md)
- 稳定 ABI 打包：[abi3t 轮子发布](abi3t-wheels.md)
- 官方：[C API Extension Support for Free Threading](https://docs.python.org/3.15/howto/free-threading-extensions.html)
