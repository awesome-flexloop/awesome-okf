---
type: Concept
title: GIL 是什么，以及为什么要拆掉它
description: 从全局解释器锁的定义、历史成因与真实代价出发，说明 free-threading 要解决的问题边界
tags: [free-threading, no-gil, gil, cpython, concurrency]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:10:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: PEP 703 – Making the Global Interpreter Lock Optional in CPython
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（3.15 文档）
---

# GIL 是什么，以及为什么要拆掉它

## 一句话定义

GIL（global interpreter lock，全局解释器锁）是 CPython 内部的一把互斥锁：**同一进程内，任意时刻只有一个线程在执行 Python 字节码**。它不是 Python 语言规范的一部分，而是 CPython 这个实现的内部机制——Jython、IronPython、PyPy-STM 都曾以不同方式绕开它。

因此严格说，「Python 有 GIL」这个说法不准确，应该是「CPython 有 GIL」。

## GIL 到底在保护什么

把 CPython 拆到对象层面看，有三个数据结构被假定「只有一个线程在动」：

| 结构 | 为什么怕并发 |
|---|---|
| `PyObject` 头部引用计数 | `ob_refcnt` 是普通整数，`++`/`--` 在多核上非原子，两个线程同时增减会丢更新 |
| `pymalloc` 分配器元数据 | arena/pool/block 三级结构的空闲链表被无锁并发操作会直接损坏堆 |
| 容器内部数组（`list` 的 `ob_item`、`dict` 的哈希表） | 扩容、插入、删除都在改同一块数组与 `ob_size` |

GIL 用一把全局锁，一次性让上述三个假设成立。这是它的**核心价值**：用最少的代码量买到了整个运行时的正确性。

> 关键认知：GIL 首先是一个正确性机制，其次才是一个性能负担。它真正扮演的角色是「便宜的并发正确性来源」，而非单纯的性能优化。

## 代价：不只是「多线程不能并行」

GIL 的成本分三层，越往下越容易被忽略。

**第一层：CPU 密集多线程无法扩展。** 4 核机器上跑 4 个计算线程，总耗时与单线程基本相同，甚至因为切换开销更慢。

**第二层：生态被迫发明绕行方案。** 绕过 GIL 的现成手段各有硬伤：

| 方案 | 机制 | 硬伤 |
|---|---|---|
| `multiprocessing` | 多进程 | 进程间序列化/反序列化成本；CUDA 上下文不共享；调试与日志放大 |
| 子解释器（`concurrent.interpreters`） | 独立 GIL/独立运行时 | 对象默认不能跨解释器共享，必须复制或走通道 |
| C 扩展内部放 GIL | `Py_BEGIN_ALLOW_THREADS` | 只在纯 C 计算段有效，Python 层编排仍被串行化 |
| 异步（asyncio） | 单线程事件循环 | 解决 I/O 并发，不解决 CPU 并行 |

PEP 703 引用的一线证词正好戳中这一点：PyTorch 常用 72 个进程替代 1 个进程；scikit-learn 为绕 GIL 维护了 `joblib` 与 `loky` 两套基础设施；HMMER 类生物信息方法在 8 线程时就被 GIL 卡住，而业界实现普遍需要 64~128 线程/进程。

**第三层：API 设计被扭曲。** 库作者为规避 GIL 设计的接口（强制多进程、强制序列化、强制 buffer 协议）会让最终用户承担复杂度。这就是 PEP 703 把 GIL 同时列为「可用性问题」的原因。

## 拆 GIL 的历史尝试，以及它们为什么失败

| 项目 | 年代 | 结局 |
|---|---|---|
| Greg Stein 的 free-threading patch | 1999 | 单线程性能下降 40%+，未采纳 |
| Gilectomy（Larry Hastings） | 2016 | 直接删锁导致原子操作成本吞掉收益，放弃 |
| PyPy-STM | 2010s | 软件事务内存开销过大，未进入主流 |
| PEP 554 子解释器 | 2018→ | 长期停留在「能用但不好用」 |
| **PEP 703（Sam Gross）** | 2023 接受 | 现代方案：偏向引用计数 + 无锁容器 + 安全内存回收 + STW GC |

失败模式高度一致：**只处理了「锁」，没处理锁背后的一整套隐式假设**。Gilectomy 的教训是决定性的——删掉 GIL 之后，原子操作与缓存行争用（cache-line bouncing）的成本会吃掉并行收益，除非同时重构引用计数与内存回收协议。

## free-threading 的方案定位

PEP 703 的做法不是「删掉 GIL」，而是「造出第二个构建，用四组局部机制替代 GIL 的隐式保证」：

```mermaid
flowchart LR
    GIL["GIL 提供的不变量<br/>同一时刻仅一个线程改对象"]
    GIL --> RC["引用计数<br/>偏向计数 + 永生对象 + 延迟/按线程计数"]
    GIL --> MEM["内存分配<br/>pymalloc → mimalloc"]
    GIL --> CON["容器并发<br/>每对象锁 + 临界区 + 乐观无锁读"]
    GIL --> GC["循环 GC<br/>停世界暂停 + 单代"]
```

四者缺一不可，这也是它工程量大、必须分阶段推进的根本原因。

## 澄清三个常见误解

**误解一：「free-threading = 多线程一定更快」。** 只有「CPU 密集 + 线程间数据独立」的工作负载才真正受益。若线程共享同一批热点对象，引用计数与对象锁的争用会显著吃掉收益。

**误解二：「GIL 保证线程安全」。** GIL 只保护解释器内部结构不被破坏，不保证你的业务逻辑原子性。`x += 1` 在 GIL 下依然可能丢失更新（字节码层面被中断）。free-threading 并没有让这件事变好，只是把「不可依赖」变成了「更明显不可依赖」。

**误解三：「去掉 GIL 就不用锁了」。** 相反，free-threading 要求你在**应用层**显式同步共享可变状态，这与 Java/C++ 的线程模型一致，而 Python 用户群体长期没有这个习惯——这正是 PEP 805 质疑默认化的核心论点（见 [发布节奏与路线争议](08-release-timeline.md)）。

## 下一步

- 想知道替代 GIL 的四组机制具体怎么实现：读 [PEP 703 设计全景](01-pep703-design.md)
- 想知道现在能不能用、怎么装：读 [运行时开关与构建识别](07-runtime-switch.md)
- 想知道值不值得用：读 [代价、限制与真实开销](09-costs-limits.md) 与 [选型决策指南](10-decision-guide.md)
