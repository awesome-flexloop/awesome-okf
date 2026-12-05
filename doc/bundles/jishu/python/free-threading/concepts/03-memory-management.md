---
type: Concept
title: 内存管理与安全回收——mimalloc 与 QSBR
description: free-threading 构建为什么弃用 pymalloc、mimalloc 的四堆结构，以及 QSBR 如何让无锁读安全
tags: [free-threading, mimalloc, qsbr, memory, cpython]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:16:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: 'PEP 703 – Section: Memory Management'
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（3.15 文档，内存一节）
---

# 内存管理与安全回收——mimalloc 与 QSBR

## 为什么必须换掉 pymalloc

`pymalloc` 是为单线程优化的小对象分配器：arena（256KB）→ pool（4KB）→ block（按 size class）三级结构，空闲链表全是裸指针操作，靠 GIL 保证串行。

去掉 GIL 后它有三个致命问题：

1. 空闲链表无锁并发会损坏堆（直接崩溃，不是数据错乱）；
2. 给整个分配器加一把锁，等于把 GIL 换成更细的 GIL，扩展性依旧上不去；
3. 分配器元数据分散在 arena 内部，GC 无法廉价地「枚举所有对象」。

于是 PEP 703 引入 **mimalloc**（Microsoft 的通用分配器），并做了三处定制：多堆隔离、与 GC 协作的对象枚举、与 QSBR 协作的页面回收。

## 四堆结构

free-threading 构建下 mimalloc 把内存分成**四个独立堆**（当前实现）：

| 堆 | 承载对象 |
|---|---|
| GC 对象堆 | 支持循环回收的对象（`dict`、`list`、类实例等） |
| 普通对象堆 | 非 GC 对象（`int`、`str`、`bytes` 等） |
| 其他堆 1 | 内部结构（如类型相关分配） |
| 其他堆 2 | 剩余类别 |

分堆的代价是**碎片不可互通**：A 堆的空闲内存无法给 B 堆使用。这是内存占用上升的原因之一，也是官方文档明确说明的设计取舍。

## 三个可观测后果

**1. `None` 等非 GC 对象变大。** AMD64 上，默认构建的 `None` 占 16 字节，free-threading 构建占 32 字节——因为 GC 相关信息从「对象前置分配」改成「对象头的一部分」。GC 对象（`dict`/`list`）两种构建尺寸相同。

**2. 内存不立即归还 OS。** mimalloc 会延迟 purge。可通过 `MIMALLOC_PURGE_DELAY=0` 缩短延迟，但会降低分配器性能。

**3. free list 下沉到线程。** 原先挂在解释器上的小对象 free list（元组、数值等）被移动到 `PyThreadState`，避免跨线程争用。

## QSBR：让无锁读安全的关键

### 要解决的问题

乐观无锁读（`list[i]`、`dict[k]`）的窗口是这样的：

```
T1: 读到 item 指针
T2: 从 list 里删掉 item，引用计数归零，销毁，内存被重新分配
T1: 尝试对已失效指针做条件自增
```

只把 `++` 改成「非零才 +1」不够——因为归零之后对象会被析构，那块内存可能已经被别的东西复用。必须保证**在 T1 读取期间，这块内存不会被复用**。

### QSBR 的思路

QSBR（quiescent state based reclamation）是 RCU 家族的一种安全内存回收（SMR）方案：

1. 读者进入临界区时登记一个「纪元」（epoch）号；
2. 写者释放内存时不真的 free，而是把该内存挂到「等待回收」列表，并记录它所属的纪元；
3. 只有当所有读者都经过了至少一个静止状态（quiescent state，即不在读临界区内），旧纪元的内存才真正释放。

效果：读路径完全无锁无原子（只需登记/退出的轻量操作），写路径付出延迟回收的代价。

### 3.14 之后的具体实现细节

CPython 在 `InternalDocs/qsbr.md` 中记录了实现细节。关键点：

- 使用 QSBR 的数据结构至少包括 **`list` 对象**与 **`dict` 的键对象**；
- `gc.collect()` 会让所有被 QSBR 持有的内存真正释放（但 RSS 未必立刻下降，因为底层分配器可能还没还给 OS）；
- mimalloc 的页面（page）回收也部分走 QSBR，因此「页内全部 block 释放」到「页真正释放」之间也有延迟。

```python
# 观测内存是否真的回落
import gc, resource
def rss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
before = rss_mb()
# ... 大量临时对象 ...
gc.collect()          # 触发 QSBR 实际释放
print(rss_mb())
```

> 注意：`ru_maxrss` 是峰值，不是当前值。要测当前 RSS 请读 `/proc/self/statm`（Linux）或使用 `psutil`。

## 与 GC 的协作

mimalloc 的另一个价值是让 GC 能够**通过遍历分配器结构枚举全部对象**，从而：

- 移除对象链表（`_gc_prev` / `_gc_next` 两个字段省掉了）；
- 支持非分代、单代收集（见 [停世界 GC](05-gc-stop-the-world.md)）；
- 在 STW 暂停期间仍能安全定位所有存活对象。

## 内存开销的量化

PEP 779 记录的水平：free-threading 构建相对默认构建 **内存占用约 +15~20%**（pyperformance 几何均值）。官方判断是：这是「高效安全 free-threading 的代价」，短期内不可能压到与默认构建持平而不牺牲性能。

主要来源：

| 来源 | 量级 |
|---|---|
| interned 字符串永生化 | 取决于 intern 用量 |
| 非 GC 对象头变大（16→32 字节） | 与对象数量成正比 |
| 四堆碎片不互通 | 与分配模式相关 |
| QSBR 延迟释放 | 与读临界区频率相关 |
| mimalloc 延迟 purge | 与负载波动相关 |

## 调优清单

- 长时间运行的服务：定期 `gc.collect()`，或在批次边界主动释放；
- 内存敏感场景：评估 `MIMALLOC_PURGE_DELAY=0` 的性能代价后再启用；
- 大量短生命周期字符串：避免 `sys.intern()` 用于动态生成的值（会永久驻留）；
- 容器化部署：给 free-threading 镜像的 memory limit 留出 20% 余量。

## 延伸阅读

- 容器层的无锁读：[容器锁与临界区](04-container-locks.md)
- GC 暂停机制：[停世界 GC 与线程状态](05-gc-stop-the-world.md)
- 官方文档：[Python support for free threading — Increased memory usage](https://docs.python.org/3.15/howto/free-threading-python.html)
