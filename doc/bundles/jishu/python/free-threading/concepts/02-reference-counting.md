---
type: Concept
title: 引用计数体系——偏向计数、永生对象与延迟计数
description: free-threading 构建下引用计数的四种形态及其状态机、代价与可观测影响
tags: [free-threading, reference-counting, brc, immortal, cpython]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:14:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: 'PEP 703 – Section: Reference Counting'
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（3.15 文档）
---

# 引用计数体系——偏向计数、永生对象与延迟计数

## 问题起点

默认构建下，`Py_INCREF` 就是一条 `ob_refcnt++`。它成立的前提是「同一时刻只有一个线程在改它」——这正是 GIL 免费提供的。

去掉 GIL 后有两条路：

- **全原子**：所有引用计数走 `lock xadd`。正确但昂贵，热点对象的缓存行会在核间反复弹跳。
- **分层**：让大多数情况走非原子快速路径，只有真正跨线程时才付原子代价。

PEP 703 选后者，并把「大多数情况」拆成三种可识别的形态。

## 一、偏向引用计数（BRC）

核心观察：**即使多线程程序，绝大多数对象也只被一个线程访问**。于是给每个对象记一个 owner 线程。

| 字段 | 含义 | 访问方式 |
|---|---|---|
| `ob_ref_local` | owner 线程的计数 | owner 线程非原子增减 |
| `ob_ref_shared` | 其他线程的计数 | 原子增减 |
| `ob_tid` | owner 线程标识 | 创建时写入 |

真实计数 = 合并后的 local + shared。3.13 实现把三个信息放进对象头部的独立字段（PEP 703 原文讨论过单 64 位打包方案，最终采用分字段实现）。

### 共享计数的四个状态位

`ob_ref_shared` 低两位是状态标记，PEP 703 定义了四个状态：

| 位模式 | 状态 | 含义 | 迁移方向 |
|---|---|---|---|
| `0b00` | Default | 正常共享计数 | → Queued |
| `0b01` | Weakrefs | 存在弱引用 | → Queued |
| `0b10` | Queued | 已排队等待合并 | → Merged |
| `0b11` | Merged | 已合并到 local | 对象即将销毁 |

状态机的意义：跨线程减计数**不直接释放对象**，而是把对象挂进「待合并队列」，由 owner 线程在 eval breaker（字节码主循环的安全点）里完成合并与释放。这避免了「一个线程正在用，另一个线程把它析构了」的窗口。

> 可观测后果：在 free-threading 下，`__del__` 可能比你预期更晚触发。需要确定性释放时显式调用 `gc.collect()`。

## 二、永生对象（immortalization）

某些对象的引用计数如果被频繁修改，会成为全局争用点。PEP 703 把它们标记为 immortal：引用计数永不变化、永不释放。

3.14 起永生范围限定为两类：

- **代码常量**：数字字面值、字符串字面值、以及由常量组成的元组字面值；
- **经 `sys.intern()` 内化的字符串**。

默认构建中，interned 字符串在最后一个引用消失时会从内化表移除；free-threading 下它们**永生化**，存活到解释器关闭。这是内存增长的一个来源。

## 三、延迟引用计数（deferred RC）

对「生命周期长、被多线程频繁引用」的对象，栈上的引用不计入计数，可以显著降低开销。

当前启用范围（3.14/3.15 一致）：

- 模块对象
- 模块顶层函数
- 类作用域中定义的方法
- descriptor 对象
- `threading.local` 创建的线程局部对象

代价：这些对象在内部计数归零时**不会立即释放**，而是等下一次 GC 运行、确认无栈引用后才释放。也就是说，它们的销毁路径从「引用计数驱动」变成「GC 驱动」。

## 四、按线程引用计数（per-thread RC）

针对「被大量线程同时引用」的少数类型，连原子共享计数都嫌贵，于是每个线程维护一个本地计数数组，以对象分配的全局唯一 ID 为索引。

当前适用：

- 堆类型对象（Python 里 `class` 创建的类）
- code 对象
- 模块对象的 `__dict__`

真实计数只有在对象的本地计数降到零时才汇总计算。线程退出时，把本地非零计数加回对象自身字段。

代价：释放时机被推迟到「引用它的线程到达安全点或退出」。同样，`gc.collect()` 会强制合并并允许释放。

## 四种形态如何协同

```mermaid
flowchart TD
    New["对象创建"] --> Owner["记录 owner 线程 ob_tid"]
    Owner --> Fast["owner 线程访问<br/>非原子 local++"]
    Owner --> Cross["跨线程访问<br/>原子 shared++"]
    Fast --> Zero{"local 归零?"}
    Cross --> Zero2{"shared 归零?"}
    Zero2 -->|"否"| Queue["挂入待合并队列<br/>状态 = Queued"]
    Queue --> Merge["eval breaker 中合并<br/>状态 → Merged"]
    Merge --> Dealloc["销毁"]
    Zero -->|"是"| Dealloc
    New --> Imm["常量/interned 字符串<br/>immortal：计数恒定"]
    Imm --> Never["永不释放"]
    New --> Def["模块/函数/descriptor<br/>deferred：栈引用不计数"]
    Def --> GCPath["由 GC 而非引用计数释放"]
    New --> PerThread["堆类型/code/module dict<br/>per-thread 计数数组"]
    PerThread --> GCPath
```

## 对 Python 代码的实际影响

| 现象 | 原因 | 应对 |
|---|---|---|
| `__del__` 延迟触发 | Queued 状态需等 eval breaker | 显式 `gc.collect()` |
| 内存不回落 | QSBR + mimalloc 延迟归还 | `gc.collect()`；必要时 `MIMALLOC_PURGE_DELAY=0` |
| `sys.getrefcount` 数值变化 | local/shared 分离，返回值语义不同 | 不要在 free-threading 下依赖精确计数 |
| interned 字符串永久驻留 | 永生化 | 避免在长时间运行的进程里 intern 海量动态字符串 |
| 弱引用行为差异 | Weakrefs 状态位的处理路径不同 | 用 `weakref.finalize` 而非依赖 `__del__` 时机 |

## 一个容易踩的坑

```python
# 不要这样假设：对象在 del 之后立刻释放
import gc
obj = BigThing()
del obj
# free-threading 下，资源可能还没归还；如果持有文件句柄/锁，可能出问题
```

正确做法是用上下文管理器或显式 `close()`，而不是依赖 GC 时机。这在 GIL 构建下也是好习惯，只是 free-threading 把它从「建议」变成「必需」。

## 延伸阅读

- 内存回收路径：[内存管理与安全回收](03-memory-management.md)
- GC 暂停机制：[停世界 GC 与线程状态](05-gc-stop-the-world.md)
- 源码位置：`Include/object.h`（对象头）、`Objects/obmalloc.c`（默认构建分配器）、`Python/gc_free_threading.c`（free-threading GC）
