---
type: Concept
title: 发布节奏与路线争议——从 Phase I 到「可能永远双构建」
description: 三阶段路线图、PEP 779 门槛、abi3t 补位、PEP 805 的公开质疑，以及截至 2026 年底的真实状态
tags: [free-threading, 路线图, pep779, pep803, pep805, 治理]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:26:00+08:00" }
sources:
  - id: pep779
    resource: https://peps.python.org/pep-0779/
    title: PEP 779 – Criteria for supported status for free-threaded Python
  - id: pep803
    resource: https://peps.python.org/pep-0803/
    title: 'PEP 803 – "abi3t": Stable ABI for Free-Threaded Builds'
  - id: pep805
    resource: https://peps.python.org/pep-0805/
    title: PEP 805 – Safe Parallel Python
  - id: summit2026
    resource: https://blog.python.org/2026/09/language-summit-2026-free-threading-post-era/
    title: Free-Threaded Python Post-Era（Python Language Summit 2026）
---

# 发布节奏与路线争议——从 Phase I 到「可能永远双构建」

## 三阶段路线图

PEP 703 被接受时就写明了三阶段，但没有写时间表：

| 阶段 | 目标 | 落地版本 | 状态 |
|---|---|---|---|
| Phase I | FT 构建可用，但**明确标注实验性** | 3.13 | 已完成 |
| Phase II | FT 构建**官方支持**，但**仍非默认** | 3.14 | 已完成 |
| Phase III | FT 构建**成为默认** | 未定 | **无承诺** |

## Phase II 的入场券：PEP 779

PEP 779（2025-03 提出，2025-06 接受）把「官方支持」从模糊愿望变成可检验的门槛：

| 门槛 | 要求 | 当时实测 |
|---|---|---|
| 单线程性能 | ≤ 15%（硬指标） | 约 10%（macOS 约 3%） |
| 内存占用 | ≤ 20%（pyperformance 几何均值） | 15~20% |
| API 稳定性 | 无需对 3.13 的 FT API 做破坏性变更 | 达成 |
| 内部文档 | 补齐 free-threading 内部机制文档 | 达成 |

同时 SC 在接受意见中加了一条**常被忽略**的要求：

> 准备高层并发原语（high-level concurrency primitives），让用户不必深入理解线程机制就能安全使用并行。

这条要求在 2026 年的语言峰会上才被正式摆上台面（见下文）。

## Phase II 的补位：PEP 803 `abi3t`

FT 构建最初不支持 Stable ABI。后果是打包灾难：

- `cryptography` 每次发版需额外 14 个 `cp314t` 轮子；
- 若无稳定 ABI，支持两个 FT 小版本所占的 PyPI 空间，约等于所有非 EOL 的 GIL 构建之和。

PEP 803（2025-08 提出，2026-03 SC 决议通过，目标 3.15）引入 `abi3t`：

- 与 `abi3` 的关系：`abi3t` 允许的 API 是 `abi3` 的**子集**，兼容的解释器是 `abi3` 的**超集**；
- 关键变化：`PyObject` 结构变为不透明（扩展不能用 `o->ob_type`，必须用 `Py_TYPE(o)`）；
- 导出入口：从 `PyInit_*` 改为 PEP 793 的 `PyModExport_*`；
- 轮子标签：`cp315-abi3.abi3t`（同时兼容 GIL 与 FT 构建）。

这意味着 3.15 是第一个「FT 轮子数量可回到 O(1)」的版本。

## 争议起点：PEP 805「One CPython, not two」

2026-08-20，CPython 核心开发者 Mark Shannon（Arm）发布 **PEP 805 – Safe Parallel Python**（Draft）。动机段落直指 Phase III 的可行性：

> 支持者期待 free-threading 在几年内成为 CPython 的默认版本。作者认为这将会**非常困难，且可能不可能**。把 FT 构建设为默认会破坏大量在 FT 下不安全的应用与库。
>
> 作者担心，如果没有本 PEP 或类似方案，我们将**永远被困在 Python 的两个构建中**：FT 用户不愿放弃并行，GIL 用户不敢承担 FT 风险。

PEP 805 提的是另一条路线：

| 机制 | 作用 |
|---|---|
| `__shareable__` 对象状态 | `IMMUTABLE` / `LOCAL` / `PROTECTED` / `SYNCHRONIZED` 四态 |
| `ThreadGroup` | 默认所有线程在一个组内**串行**（等价 GIL）；显式新建组才并行 |
| `freeze()` / `protect()` | 把对象移出「可变且共享」的危险象限 |
| VM 强制检查 | 非法跨组访问抛 `IllegalThreadAccessException` |

它自述「应视为对 PEP 703 的补充而非竞争」，且在性能论证中称：全部线程在一个 ThreadGroup 时，JIT 可消除检查，性能接近 GIL 构建。

> 关键事实：PEP 805 目前是 **Draft**，无参考实现，SC 未给出立场。它不是官方路线变更。

## Summit 2026：「Post-Era」的真实含义

2026-09 语言峰会有一场题为 *Free-Threaded Python Post-Era* 的议题。标题容易被误读为「FT 时代结束」，实际讨论的是 **FT 之后的下一个阶段**：给 Python 提供高层并发原语。

三位的论证框架是「速度 / 简单 / 安全」三角：

- C：快且简单，但不安全；
- Erlang：安全且简单，但慢（通信要复制）；
- Rust：快且安全，但不简单（借用检查器）。

他们给 FT Python 的定位是「像 C」——简单且快，但把正确性负担交给程序员。提出的方案是 **BOC（Behavior-Oriented Concurrency）**：`Cown`（带所有权的锁）+ `@when` 装饰器 + 调度器，能静态保证无死锁、无数据竞争。已有 PoC 包 `bocpy`（基于子解释器）。

社区反应是「欢迎研究，但不赞成钦定唯一方案」——Larry Hastings 明确反对 `anoint a single way`。

## 时间线（截至 2026-12）

| 时间 | 事件 | 方向 |
|---|---|---|
| 2023-10 | SC 接受 PEP 703，附回滚保留条款 | 启动 |
| 2024-10 | 3.13 发布，FT 实验性 | Phase I |
| 2025-06 | PEP 779 接受 | 门槛确立 |
| 2025-10 | 3.14 发布，FT 官方支持（非默认） | Phase II |
| 2026-03 | PEP 803 `abi3t` 获 SC 决议 | 生态补位 |
| 2026-08 | PEP 805 提出（Draft） | 路线争议 |
| 2026-09 | Summit 讨论高层并发原语 | 下一步 |
| 2026-10 | 3.15 发布；macOS 官方二进制默认安装 FT 支持 | 推进 |
| 2026-12 | 3.16 开发中（alpha），默认构建仍是 GIL | 现状 |

## 如何判断「搁置」传言

| 说法 | 判定 | 依据 |
|---|---|---|
| 官方要搁置 FT 构建 | ❌ 无证据 | 3.15 仍按计划推进，macOS 默认捆绑 |
| 官方要回滚 PEP 703 | ❌ 无证据 | 回滚权从未行使 |
| Phase III 时间表可信 | ❌ 不可信 | PEP 779 只定义 Phase II；703 里的「2028–2030」原文是 *suggestion* |
| 未来需另立 PEP 定义默认化标准 | ✅ 成立 | 官方维护者 2026-06 在讨论帖中明确 |
| 长期停在「双构建」稳态 | ⚠️ 最可能的终局 | 核心开发者公开表达的担忧 |

## 对使用者的实际结论

**不要押注默认化时间表。** 任何「等 no-GIL 成默认再迁移」的策略都在赌一个没有 PEP 背书的日期。可执行的选择只有两个：

1. 现在按「可选构建 + `cp315t`/`abi3t`」的形态做适配，收益立刻可得；
2. 继续用默认构建 + `multiprocessing`/子解释器，把 FT 当作观察对象。

## 延伸阅读

- 什么时候真该用：[选型决策指南](10-decision-guide.md)
- 代价的量化：[代价、限制与真实开销](09-costs-limits.md)
- 官方：[PEP 779 讨论帖（144 帖）](https://discuss.python.org/t/pep-779-criteria-for-supported-status-for-free-threaded-python/84319)
