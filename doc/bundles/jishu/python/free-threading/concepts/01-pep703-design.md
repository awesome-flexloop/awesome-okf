---
type: Concept
title: PEP 703 设计全景——四类改动如何替代 GIL
description: 从构建配置到引用计数、内存管理、容器并发、GC 暂停，逐层拆解 PEP 703 的完整技术方案
tags: [free-threading, pep703, cpython, 架构]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:12:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: PEP 703 – Making the Global Interpreter Lock Optional in CPython
  - id: howto315-ext
    resource: https://docs.python.org/3.15/howto/free-threading-extensions.html
    title: C API Extension Support for Free Threading
---

# PEP 703 设计全景——四类改动如何替代 GIL

## 构建层面的第一刀：双构建而非单运行时

PEP 703 最容易被忽略的设计决策是：**不修改默认构建的行为，而是新增一个构建配置**。

| 维度 | 默认构建（GIL） | free-threaded 构建 |
|---|---|---|
| 配置开关 | 默认 | `./configure --disable-gil` |
| 预处理宏 | 未定义 | `Py_GIL_DISABLED=1` |
| ABI 标签 | `cp315` | `cp315t`（多字母 `t` 表示 threading） |
| 单线程性能 | 基准 | 有额外开销（见 [代价与限制](09-costs-limits.md)） |
| 运行时 GIL | 始终开启 | 可通过 `PYTHON_GIL=0` / `-X gil` 切换 |

这个决策的意义在于：**所有正确性风险被约束在可选路径内**。指导委员会接受 PEP 703 时的保留条款（渐进、少破坏、可整体回滚）正是靠「双构建」这个结构来兑付的。

## 改动一：引用计数

CPython 的引用计数是 `ob_refcnt` 上的非原子 `++`/`--`。直接改成原子操作（`lock inc`）虽然正确，但会引入全局的原子指令开销与缓存行争用，这是 Gilectomy 失败的直接原因之一。

PEP 703 的组合方案是四层：

1. **偏向引用计数（biased reference counting, BRC）**——每个对象有 owner 线程，owner 用非原子本地计数，其他线程用原子共享计数。
2. **永生对象（immortalization）**——代码常量与 `sys.intern()` 字符串的引用计数永不修改，彻底消除争用。
3. **延迟引用计数（deferred RC）**——对模块、模块级函数、类作用域方法、descriptor、`threading.local` 实例，栈引用不计入引用计数。
4. **按线程引用计数（per-thread RC）**——对堆类型、code 对象、模块 `__dict__`，每个线程维护独立计数数组，零时才汇总。

细节见 [引用计数体系](02-reference-counting.md)。

## 改动二：内存管理

`pymalloc` 的空闲链表无锁并发不安全。PEP 703 用 **mimalloc** 整体替换，并额外获得两个能力：

- 遍历 mimalloc 内部结构即可枚举全部 Python 对象，**不再需要维护对象链表**（GC 因此可以移除 `_gc_prev`/`_gc_next`）；
- mimalloc 的 size-class 分堆，使 `dict` 的只读操作在多数情况下**无需加锁**即可安全读取。

细节见 [内存管理与安全回收](03-memory-management.md)。

## 改动三：容器并发

这是最影响日常代码的一层。方案是三层递进：

| 层 | 机制 | 适用操作 |
|---|---|---|
| 1 | 每对象轻量锁（`ob_mutex`，`PyMutex`） | `list.append`、`dict[k]=v`、`set.add`、`clear`、`repr` |
| 2 | Python 临界区（critical section） | 嵌套操作与可能阻塞的操作，自动挂起/恢复外层锁以避免死锁 |
| 3 | 乐观无锁读 | `list[i]`、`dict[k]`、迭代器 next、`in` 判断 |

第 3 层的实现是典型的 RCU 思路：条件自增（只在计数非零时 +1）+ 二次一致性复核 + QSBR 延迟回收。伪代码：

```c
PyObject **ob_item = atomic_load(&a->ob_item);
PyObject *item = atomic_load(&ob_item[i]);
if (!item || !_Py_TRY_INCREF(item)) goto retry;      /* 条件自增 */
if (item != atomic_load(&ob_item[i])) { ... goto retry; }
if (ob_item != atomic_load(&a->ob_item)) { ... goto retry; }
return item;

retry:                                                /* 慢路径：加锁重试 */
  Py_BEGIN_CRITICAL_SECTION(a->ob_mutex);
  ...
```

细节见 [容器锁与临界区](04-container-locks.md)。

## 改动四：循环垃圾回收

原 GC 靠 GIL 保证扫描期间引用关系不变。去掉 GIL 后必须**暂停所有其他线程**（stop-the-world），并因此放弃分代收集（高频 STW 在多线程下代价过高）。

配套改动：

- `PyThreadState` 新增三态：`ATTACHED` / `DETACHED` / `GC`；
- 原「获取 GIL」的语义变为「进入 ATTACHED 状态」，`PyEval_RestoreThread` 等公开 API 签名不变；
- 移除 `_gc_prev`/`_gc_next`，GC 位与状态移入 `ob_gc_bits`。

细节见 [停世界 GC 与线程状态](05-gc-stop-the-world.md)。

## C API 层的三个配套

去掉 GIL 之后，C 扩展的隐式假设全部暴露。PEP 703 与后续 PEP 提供的配套：

| 配套 | 作用 |
|---|---|
| `Py_mod_gil` 模块槽 | 扩展声明自己支持无 GIL；未声明则导入时**自动重新启用 GIL**并告警 |
| 临界区宏 `Py_BEGIN_CRITICAL_SECTION(2)` | 扩展侧保护对象状态，3.15 起成为公共 API（`PyCriticalSection`） |
| 强引用 API（`PyList_GetItemRef` 等） | 替代不安全的 borrowed reference 用法 |
| `abi3t`（PEP 803，3.15） | 为 free-threading 提供稳定 ABI，避免轮子数量爆炸 |

## 一张图看清全貌

```mermaid
flowchart TD
    Build["--disable-gil 构建<br/>Py_GIL_DISABLED=1, ABI tag t"]
    Build --> RC["引用计数<br/>BRC / immortal / deferred / per-thread"]
    Build --> Mem["内存<br/>mimalloc 四堆 + QSBR"]
    Build --> Cont["容器<br/>ob_mutex + 临界区 + 乐观读"]
    Build --> GC["GC<br/>STW 暂停 + 单代 + ob_gc_bits"]
    Build --> CAPI["C API<br/>Py_mod_gil / critical section / *Ref / abi3t"]
    RC --> Sem["Python 层语义<br/>见 06 线程安全模型"]
    Mem --> Sem
    Cont --> Sem
    GC --> Sem
    CAPI --> Sem
```

## 阅读建议

| 你的角色 | 优先读 |
|---|---|
| 应用开发者 | 06 线程安全模型 → 07 运行时开关 → 10 选型决策 |
| 库作者 | 06 → 09 代价 → examples/c-extension-porting |
| 源码研究者 | 02 → 03 → 04 → 05（按依赖顺序） |
| 打包/发布 | 07 → examples/abi3t-wheels → references/ecosystem-status |
