---
type: Concept
title: 选型决策指南——free-threading vs 多进程 vs 子解释器 vs asyncio
description: 四种并行/并发方案的适用边界、成本模型与决策树，附常见误选场景
tags: [free-threading, 选型, multiprocessing, subinterpreters, asyncio]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:30:00+08:00" }
sources:
  - id: pep703
    resource: https://peps.python.org/pep-0703/
    title: PEP 703 – Alternatives（multiprocessing / 子解释器对比）
  - id: pep734
    resource: https://peps.python.org/pep-0734/
    title: PEP 734 – Multiple Interpreters in the Stdlib
  - id: pep805
    resource: https://peps.python.org/pep-0805/
    title: PEP 805 – Safe Parallel Python（安全性论证）
---

# 选型决策指南——free-threading vs 多进程 vs 子解释器 vs asyncio

## 四种方案的本质差别

| 方案 | 并行单元 | 内存共享 | 故障隔离 | 通信成本 | 上手成本 |
|---|---|---|---|---|---|
| asyncio | 协程（单线程） | 全部共享 | 无 | 极低 | 中 |
| threading（GIL） | 线程 | 全部共享 | 无 | 极低 | 低 |
| threading（FT） | 线程 | 全部共享 | 无 | 极低 | **高**（要自己保证正确性） |
| 子解释器 | 解释器 | 需显式共享/复制 | 部分 | 中 | 中高 |
| multiprocessing | 进程 | 需显式共享/序列化 | 强 | 高 | 中 |

关键洞察：**这四者不是替代关系，而是覆盖不同的成本结构。**

- asyncio 优化的是「等待时间」（I/O 密集）；
- FT threading 优化的是「CPU 时间」且要求数据可分片；
- multiprocessing 用「隔离」换「通信成本」；
- 子解释器是中间态：比进程轻、比线程隔离。

## 决策树

```mermaid
flowchart TD
    Start{"任务瓶颈在哪?"}
    Start -->|"等待 I/O<br/>网络/磁盘/DB"| A1["asyncio 或线程池"]
    A1 --> A2{"需要 CPU 并行吗?"}
    A2 -->|"不需要"| Done1["asyncio / ThreadPoolExecutor<br/>（GIL 构建即可）"]
    A2 -->|"需要"| B
    Start -->|"CPU 计算"| B{"数据能否按线程分片<br/>（无共享热点）?"}
    B -->|"能"| C{"依赖栈是否支持 FT<br/>（cp315t/abi3t 轮子）?"}
    C -->|"支持"| D["free-threading + ThreadPoolExecutor<br/>期望接近线性加速"]
    C -->|"不支持"| E["multiprocessing / 子解释器"]
    B -->|"不能<br/>（大量共享可变状态）"| F{"共享状态的粒度?"}
    F -->|"粗粒度大对象"| G["子解释器 + 通道<br/>或 multiprocessing 共享内存"]
    F -->|"细粒度高频读写"| H["重新设计数据流<br/>否则任何方案都不划算"]
```

## 逐场景判断

### 场景 A：Web 服务 / API 网关

**结论：不要用 FT。** 瓶颈是 I/O 等待，GIL 在 I/O 时会释放，asyncio 或线程池已经够用。引入 FT 只会多担 8% 的单线程开销与内存增长。

### 场景 B：数据预处理（CPU 密集 + 分片）

**结论：FT 的理想场景。** 典型形态是「N 个文件 / N 个 chunk，各线程处理各自的片，最后合并」。

```python
from concurrent.futures import ThreadPoolExecutor

def process_chunk(chunk):
    return sum(x * x for x in chunk)      # 线程私有数据，零共享

chunks = [list(range(i, i + 10_000)) for i in range(0, 80_000, 10_000)]
with ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(process_chunk, chunks))
```

前提条件：依赖栈有 FT 轮子（numpy/pandas 需确认版本）。

### 场景 C：科学计算（numpy / pandas 为主）

**结论：先确认库状态，再决定。** 这类库的 heavy lifting 本来就在 C 层释放 GIL，FT 的增量收益来自「Python 层编排」的并行化。若你的时间主要花在 `df.groupby(...).agg(...)` 内部，FT 帮助有限；若花在「几百次小 DataFrame 操作的循环」上，FT 收益明显。

### 场景 D：长驻服务 + 大量共享缓存

**结论：不要用 FT。** 共享大 dict 作为缓存是引用计数与对象锁的重灾区，加速比可能 < 1。用多进程 + 共享内存，或改用 Redis 之类外部缓存。

### 场景 E：需要崩溃隔离

**结论：multiprocessing / 子解释器。** 线程共享地址空间，一个线程段错误整进程死。FT 不改变这一点。

### 场景 F：GPU 编排（PyTorch DataLoader 类）

**结论：FT 的理论甜点，但要查生态。** PEP 703 的动机章节大量引用 PyTorch 场景：72 个进程替代 1 个进程的调试灾难、CUDA 上下文不共享。FT 若成熟，这类「Python 层薄编排 + 重 C 计算」场景收益最大。

## 收益估算：先算边界再动手

```
期望加速比 ≈ 1 / (s + p/n)
    s = 串行部分占比（含 Python 层锁竞争）
    p = 可并行部分占比
    n = 有效并行度
```

再乘上 FT 的单线程折损 `(1 - overhead)`：

```
实际加速比 ≈ (1 - overhead) / (s + p/n)
```

若 `overhead = 8%` 且 `s = 30%`，即使 `n = ∞`，上限也只有 `0.92 / 0.30 ≈ 3.07x`。**先估 s，再决定要不要投入。**

## 迁移成本估算

| 项 | 工作量 | 说明 |
|---|---|---|
| 依赖栈核查 | 0.5~2 天 | 逐包查 `cp315t`/`abi3t` 轮子 |
| 代码审计 | 视规模 | 用三问法过一遍共享状态（见 [线程安全模型](06-thread-safety-model.md)） |
| 加锁改造 | 视规模 | 优先用 `queue.Queue` / 不可变数据替代手工锁 |
| 并发测试 | 1~2 周 | `pytest-run-parallel` + TSAN |
| CI 双构建 | 0.5 天 | matrix 加一个 `3.15t` |
| C 扩展适配 | 1~4 周/个 | 见 [C 扩展迁移](../examples/c-extension-porting.md) |

## 一个反直觉的结论

**FT 的最大价值可能不是「让老代码变快」，而是「让新代码不必再为并行而变形」。**

在 GIL 时代，为了并行你必须把算法改造成「可 pickle 的纯函数 + 进程池」，这会反向污染 API 设计（scikit-learn 的 `joblib`/`loky` 就是典型案例）。FT 成熟后，同一套线程模型可以直接表达并行，代码形状更接近问题本身。

但如果你的现有代码已经为多进程做过改造、跑得很稳，那么迁移到 FT 的期望收益要打折——你已经在用「隔离换通信成本」的方案，FT 只是换一种成本结构，不是净赚。

## 决策速查表

| 你的情况 | 建议 |
|---|---|
| I/O 密集 | asyncio / 线程池，不碰 FT |
| CPU 密集 + 数据可分片 + 依赖支持 | FT，收益最大 |
| CPU 密集 + 依赖不支持 FT | 多进程，等生态 |
| 大量共享可变状态 | 重构数据流，或继续多进程 |
| 需要崩溃隔离 | 多进程 / 子解释器 |
| 库作者 | 现在就开始双构建测试，成本最低 |
| 打包/发布 | 3.15 起用 `abi3.abi3t`，一次编译覆盖两种构建 |

## 延伸阅读

- 代价量化：[代价、限制与真实开销](09-costs-limits.md)
- 生态状态：[生态兼容状态与工具链](../references/ecosystem-status.md)
- 路线不确定性：[发布节奏与路线争议](08-release-timeline.md)
