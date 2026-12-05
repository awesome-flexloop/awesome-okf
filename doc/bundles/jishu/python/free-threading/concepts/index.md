# 概念文档

本目录包含 11 篇概念文档，按「问题 → 机制 → 语义 → 决策」四段组织。建议按序号顺序阅读；只想解决具体问题时可跳读（每篇开头都有场景说明）。

## 第一段：问题与方案（00–01）

* [00-GIL 是什么，以及为什么要拆掉它](00-gil-and-why-remove.md) — GIL 的定义、它真正保护的三类不变量、三层代价、历史上的失败尝试。
* [01-PEP 703 设计全景](01-pep703-design.md) — 双构建决策、四类改动（引用计数/内存/容器/GC）、C API 三个配套。

## 第二段：四组核心机制（02–05）

* [02-引用计数体系](02-reference-counting.md) — 偏向引用计数（BRC）四状态机、永生对象、延迟计数、按线程计数及其对释放时机的影响。
* [03-内存管理与安全回收](03-memory-management.md) — 为什么弃用 pymalloc、mimalloc 四堆、QSBR 如何让无锁读安全、内存 +15~20% 的来源。
* [04-容器锁与临界区](04-container-locks.md) — `ob_mutex`、临界区的挂起恢复语义与死锁避免、乐观无锁读的失败回退、borrowed reference 替代表。
* [05-停世界 GC 与线程状态](05-gc-stop-the-world.md) — 线程三态、两次 STW 暂停、放弃分代的理由、`f_locals` 崩溃场景。

## 第三段：语义与操作（06–07）

* [06-Python 层线程安全模型](06-thread-safety-model.md) — 内置类型三档保证、四类明确不安全的操作、三问法判断准则、行为差异清单。
* [07-运行时开关与构建识别](07-runtime-switch.md) — 三层状态判断（构建能力/文本标识/运行实况）、`PYTHON_GIL`、C 扩展回退、轮子标签。

## 第四段：判断与决策（08–10）

* [08-发布节奏与路线争议](08-release-timeline.md) — Phase I/II/III、PEP 779 门槛、`abi3t` 补位、PEP 805 的公开质疑、截至 2026-12 的真实状态。
* [09-代价、限制与真实开销](09-costs-limits.md) — 单线程损失与内存增长的量化、五类已知限制、可复现的测量脚本。
* [10-选型决策指南](10-decision-guide.md) — 四种并行方案的边界、决策树、收益估算公式、迁移成本表。

```{toctree}
:hidden:
:maxdepth: 7

00-gil-and-why-remove
01-pep703-design
02-reference-counting
03-memory-management
04-container-locks
05-gc-stop-the-world
06-thread-safety-model
07-runtime-switch
08-release-timeline
09-costs-limits
10-decision-guide
```
