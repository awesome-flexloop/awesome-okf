---
type: Concept
title: 停世界 GC 与线程状态——无 GIL 下如何安全扫描
description: free-threading 构建的线程三态、两次 STW 暂停、放弃分代的理由，以及线程状态 API 的语义迁移
tags: [free-threading, gc, stop-the-world, thread-state, cpython]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:20:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: 'PEP 703 – Section: Garbage Collection'
  - id: howto315-ext
    resource: https://docs.python.org/3.15/howto/free-threading-extensions.html
    title: C API Extension Support for Free Threading（线程状态一节）
---

# 停世界 GC 与线程状态——无 GIL 下如何安全扫描

## 循环 GC 的根本依赖

CPython 的循环 GC 要做一件事：计算每个对象的 `gc_refs = 引用计数 - 外部引用数`，若为零且无传递可达路径，则判为循环垃圾。

这个算法要求扫描期间**引用关系不变**。默认构建靠 GIL 保证——GC 全程持锁，其他线程根本跑不起来。

去掉 GIL 之后，唯一的办法是**暂停所有其他线程**：stop-the-world（STW）。

## 线程状态三态

`PyThreadState` 新增 `status` 字段（内部字段，非公开 API），取值：

| 状态 | 含义 | 与 GIL 时代的对应 |
|---|---|---|
| `ATTACHED` | 已附着，可访问/修改 Python 对象 | 相当于「持有 GIL」 |
| `DETACHED` | 已分离，不得访问 Python 对象 | 相当于「释放了 GIL」 |
| `GC` | 被 GC 暂停 | 无对应（GIL 时代不存在） |

关键差异：**多个线程可以同时处于 ATTACHED**。这是「无 GIL」的字面含义。

### 状态迁移

```mermaid
stateDiagram-v2
    [*] --> DETACHED: 线程创建
    DETACHED --> ATTACHED: 调用 Python API（原 PyEval_RestoreThread 语义）
    ATTACHED --> DETACHED: 释放 / 阻塞 / PyEval_SaveThread
    DETACHED --> GC: GC 线程 CAS 直接改（不唤醒）
    ATTACHED --> GC: eval breaker 请求暂停，线程自行让出
    GC --> DETACHED: STW 结束统一置位
    GC --> ATTACHED: 原 ATTACHED 线程重新附着
```

- `DETACHED` 线程：GC 线程可用原子 CAS 直接改成 `GC`，无需唤醒它；
- `ATTACHED` 线程：通过现有的 eval breaker 机制通知，线程在下一个安全点自行转 `GC`。

## 两次暂停，为什么

每个 GC 周期需要两轮循环检测：

1. **第一轮**：识别循环垃圾；
2. 调用 finalizer 与 `tp_clear`（此时**恢复其他线程**，避免引入 GIL 时代不存在的死锁）；
3. **第二轮**：识别 finalize 之后仍然不可达的对象。

因此一次完整回收包含**两次 STW 暂停**，中间有一段「全世界恢复运行」的窗口。

> 设计取舍很明确：宁可多一次暂停，也不在持有暂停的情况下调用用户代码（finalizer 可能做任意事情，包括等锁）。

## 放弃分代收集

默认构建用三代（0/1/2），年轻代回收频繁、代价小。free-threading 下改为**单代**：

- 年轻代频繁回收意味着频繁 STW，多线程程序的吞吐会明显塌陷；
- 代价是老对象也要一起扫，单次 GC 更贵，但次数更少。

```python
# 观察分代数量：free-threading 构建下 gc.get_stats() 只有 1 代
import gc
print(len(gc.get_stats()))      # 默认构建 3；free-threading 构建 1
```

这带来一个调优差异：GIL 构建下「调大 `gc.set_threshold` 减少年轻代回收」是常见手法；free-threading 下阈值调节的收益结构不同，需要按实测调整。

## 对象头的变化

移除 `_gc_prev` / `_gc_next`（链表指针）后，GC 相关状态移入 `ob_gc_bits`：

| 项 | 默认构建 | free-threading 构建 |
|---|---|---|
| 追踪链表 | `_gc_prev`/`_gc_next` | 无（通过 mimalloc 遍历枚举） |
| GC 位 | `_gc_next` 低位 | `ob_gc_bits` |
| 非 GC 对象头 | 16 字节（AMD64） | 32 字节 |

对象枚举方式的改变是 mimalloc 引入的直接收益——见 [内存管理与安全回收](03-memory-management.md)。

## 对扩展作者的影响

### 你仍然要「管理线程状态」

即使没有 GIL，这些 API 仍需使用：

- `PyThreadState_Ensure()` / `PyThreadState_Release()`（3.15 新增，带终结保护）
- `PyEval_SaveThread()` / `PyEval_RestoreThread()`
- `Py_BEGIN_ALLOW_THREADS` / `Py_END_ALLOW_THREADS`

原因：非 Python 创建的线程进入 Python API 前必须有有效的 thread state。

### 阻塞时仍要「放线程」

```c
/* 依然必须这样写 */
Py_BEGIN_ALLOW_THREADS
read(fd, buf, n);              /* 阻塞 I/O */
Py_END_ALLOW_THREADS
```

虽然不再有 GIL 可释放，但这个宏现在的作用是**允许其他线程运行循环 GC**（以及进入 DETACHED 后自动挂起活跃临界区）。漏写不会立刻报错，但会拖慢 GC 的推进。

### `PyGILState_*` 的软弃用

3.15 起 `PyGILState_Ensure()` / `PyGILState_Release()` 被标记为 **soft deprecated**：不会被移除，现有代码继续可用，但今后不会再有新的 `PyGILState` API。新代码应使用 `PyThreadState_Ensure()` 一族，它们同时提供解释器终结保护（PEP 788）。

## 一个真实的崩溃场景

```python
import threading, sys

frame = sys._getframe()

def worker():
    frame.f_locals            # ⚠️ 该 frame 正在主线程执行

t = threading.Thread(target=worker)
t.start()
```

官方文档明确：在 free-threading 构建下，访问**正在另一线程执行的 frame** 的 `f_locals` 是**不安全的，可能导致解释器崩溃**。这不是「可能算错值」，而是直接崩。调试器、profiler、`inspect` 类工具需要特别注意；3.15 起 `PyGILState` 之外的 `sys.monitoring.StopTheWorld` 是调试器安全访问多线程状态的正确入口。

## 延伸阅读

- 引用计数与释放时机：[引用计数体系](02-reference-counting.md)
- 应用层线程安全：[Python 层线程安全模型](06-thread-safety-model.md)
- 源码：`Python/gc_free_threading.c`、`Python/qsbr.c`、`InternalDocs/qsbr.md`
