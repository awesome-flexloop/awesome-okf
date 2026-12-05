---
type: Concept
title: 代价、限制与真实开销——量化 free-threading 的账单
description: 单线程损失、内存增长、行为变更与五类已知限制，附可复现的测量方法
tags: [free-threading, 性能, 内存, 限制, 基准]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:28:00+08:00" }
sources:
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（Known limitations 一节）
  - id: pep779
    resource: https://peps.python.org/pep-0779/
    title: PEP 779 – Rationale（性能与内存数据）
  - id: bench
    resource: https://github.com/faster-cpython/benchmarking-public
    title: Faster CPython 公开基准仓
---

# 代价、限制与真实开销——量化 free-threading 的账单

## 账单总览

| 项 | 量级 | 可优化性 |
|---|---|---|
| 单线程性能 | +1%（macOS aarch64）～ +8%（x86-64 Linux） | 部分（随版本持续收窄） |
| 内存占用 | +15~20% | 有限（设计取舍） |
| 对象头大小 | 非 GC 对象 16→32 字节 | 无（结构决定） |
| 启动时 GIL 回退风险 | 依赖生态 | 随生态改善 |
| 行为差异 | 2 项默认值翻转 + 若干时序变化 | 代码适配 |

官方文档给出的单线程开销是「约 1%（macOS aarch64）到 8%（x86-64 Linux）」，pyperformance 全量套件的平均值。PEP 779 的评估当时是「约 10%（macOS 约 3%）」——两组数字的差异来自版本优化与平台，不矛盾。

> 这个 1%~8% 是**平均值**。你的具体负载可能远高于它：基准套件里既有几乎零开销的 case，也有 20%+ 的重灾区（通常是引用计数密集的小对象循环）。

## 五类已知限制

官方文档明确列出的硬限制只有四条，加上迭代器共五条：

### 1. frame 的 `f_locals` 跨线程访问会崩溃

```python
import sys, threading
f = sys._getframe()

def bad():
    return f.f_locals        # ⚠️ 该 frame 正在另一线程执行
```

**后果是解释器崩溃，不是异常。** 调试器、profiler、`inspect.stack()` 的深度使用都需重新审视。3.15 提供的正确入口是 `sys.monitoring.StopTheWorld` 上下文管理器。

### 2. 迭代器不保证线程安全

同一迭代器被多线程并发访问，可能出现**重复元素或丢失元素**。注意这不是「崩溃」而是「静默错误」，最难排查。

### 3. 永生对象不可回收

代码常量与 interned 字符串永不释放。长时间运行的服务若动态 intern 大量字符串，会稳定涨内存。

### 4. 内存占用系统性偏高

五个具体原因（见 [内存管理与安全回收](03-memory-management.md)）：interned 字符串永生、非 GC 对象头变大、QSBR 延迟释放、mimalloc 四堆碎片、引用计数延迟释放。

### 5. 单线程性能必然有损

因为每条引用计数路径都要承担「多线程保护」的成本。这个成本对单线程程序无法消除——这正是「双构建」而非「单构建自适应」的结构性原因。

## 行为变更（比性能更容易踩）

### Context 继承翻转

```python
import contextvars, threading
ctx = contextvars.copy_context()
v = contextvars.ContextVar("v", default="none")
v.set("parent")

def worker():
    print(v.get())

threading.Thread(target=worker).start()
```

| 构建 | 输出 | 原因 |
|---|---|---|
| 默认构建 | `none` | 线程以空 `Context()` 启动 |
| FT 构建 | `parent` | `thread_inherit_context` 默认 true，继承调用者上下文副本 |

这会影响日志链路追踪、请求 ID 透传、异步框架的隐式上下文。**同一份代码在两种构建下行为不同**，是最容易上线后才发现的问题。

### warnings 过滤器

`context_aware_warnings` 在 FT 构建下默认 true，`warnings.catch_warnings` 改用 context variable 而非全局列表。多线程下 `catch_warnings` 的行为因此不同。

## 自己动手测量（别信通用基准）

### 单线程开销

```python
"""ssb.py —— 单线程基准，两个构建各跑一次对比"""
import time, sys, sysconfig

def cpu_loop(n=5_000_000):
    """引用计数密集：最容易被 FT 拖慢的形态"""
    total = 0
    for i in range(n):
        total += i
    return total

def alloc_loop(n=1_000_000):
    """小对象分配密集"""
    d = {}
    for i in range(n):
        d[i] = (i, str(i))
    return len(d)

def bench(fn, *a):
    t0 = time.perf_counter()
    fn(*a)
    return time.perf_counter() - t0

ft = sysconfig.get_config_var("Py_GIL_DISABLED") == 1
label = "free-threading" if ft else "GIL"
print(f"构建: {label}")
for name, fn in (("cpu_loop", cpu_loop), ("alloc_loop", alloc_loop)):
    best = min(bench(fn) for _ in range(3))
    print(f"  {name}: {best:.3f}s")
```

```bash
python3.15  ssb.py > gil.txt
python3.15t ssb.py > ft.txt
diff -u gil.txt ft.txt
```

### 多线程扩展性

```python
"""scaling.py —— 观察加速比是否接近线性"""
import threading, time, os

def work(n):
    s = 0
    for i in range(n):
        s += i * i
    return s

def run(threads, n=2_000_000):
    t0 = time.perf_counter()
    ts = [threading.Thread(target=work, args=(n,)) for _ in range(threads)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    return time.perf_counter() - t0

base = min(run(1) for _ in range(3))
for k in (2, 4, os.cpu_count() or 8):
    t = min(run(k) for _ in range(3))
    print(f"{k} 线程: {t:.3f}s  加速比 {base / t:.2f}x")
```

判定标准：

| 结果 | 含义 |
|---|---|
| 4 线程加速比 ≈ 3.5~4.0x | 正常，工作负载适合 FT |
| 4 线程加速比 ≈ 1.0x | GIL 仍开启，或负载不并行（先查 `_is_gil_enabled()`） |
| 4 线程加速比 < 1.0x | 争用严重：共享热点对象太多 |
| 单线程反而慢 3 倍 | 落在引用计数重灾区，考虑换算法而非换构建 |

### 内存

```python
import resource, gc
def rss_kb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
```

Windows 上 `resource` 不可用，改用 `psutil.Process().memory_info().rss`。

## 性能优化清单（针对 FT 构建）

1. **减少跨线程共享可变对象**——这是最大的杠杆。把「共享大 dict」改成「每线程私有 dict + 最终合并」。
2. **用不可变数据交换**：tuple / frozenset / str 的跨线程代价远低于可变对象。
3. **避开热点计数**：全局计数器改用 `itertools.count()` 或分片计数后合并。
4. **减少 intern**：动态生成的字符串不要 `sys.intern()`。
5. **调 GC 阈值**：FT 构建单代收集，阈值策略需重新实测。
6. **批量处理**：把 N 次小操作合并为一次大操作，摊薄锁与原子开销。
7. **确认 GIL 真的关着**：`sys._is_gil_enabled()` 是所有优化的前提。

## 延伸阅读

- 该不该用：[选型决策指南](10-decision-guide.md)
- 并行实战与陷阱：[纯 Python 并行实战](../examples/pure-python-parallel.md)
- 基准工具：`pyperformance`、`pytest-benchmark`、`pyperf`
