---
okf_version: "0.2"
---

# Python free-threading（no-GIL）系统教程

本知识包是 CPython **free-threading 构建**（无 GIL 构建，社区常称 no-GIL / nogil）的系统化中文教程，覆盖从「GIL 到底在保护什么」到「怎么发 abi3t 轮子」的完整链路，并对 2026 年的路线争议做了独立取证。

内容以 [PEP 703](https://peps.python.org/pep-0703/)、[PEP 779](https://peps.python.org/pep-0779/)、[PEP 803](https://peps.python.org/pep-0803/)、[PEP 805](https://peps.python.org/pep-0805/) 正文与 Python 3.15 官方文档为主信源，辅以 SC 决议与核心开发者讨论帖；所有技术主张可回溯到 `sources` 字段登记的一手材料。

## 这个包解决什么问题

网上关于 no-GIL 的材料有三个通病：把「删掉一把锁」当成全部、把 3.13 的实验性方案当成定稿、把「Phase III 未定」讲成「马上要变默认」。本包针对性地做了三件事：

1. **拆到机制层**：引用计数、内存分配、容器并发、GC 暂停四组机制逐条讲清，而不是停留在「加了细粒度锁」。
2. **对齐到 3.15**：覆盖 `abi3t`、`PyCriticalSection` 公共 API、`PyGILState` 软弃用等 3.15 的实际形态。
3. **给判断不给结论**：把 PEP 805 的反对论证、Phase III 的无承诺状态、真实的性能与内存账单摆出来，让读者自己决策。

## 学习路径

| 读者 | 路径 | 预计投入 |
|---|---|---|
| 想快速判断「我该不该用」 | [10 选型决策](concepts/10-decision-guide.md) → [09 代价](concepts/09-costs-limits.md) → [08 路线](concepts/08-release-timeline.md) | 1~2 小时 |
| 要在项目里落地 | [07 运行时开关](concepts/07-runtime-switch.md) → [06 线程安全模型](concepts/06-thread-safety-model.md) → [安装与基准](examples/install-and-verify.md) → [并行实战](examples/pure-python-parallel.md) | 1~2 天 |
| 库作者 / C 扩展维护者 | [04 容器锁与临界区](concepts/04-container-locks.md) → [06](concepts/06-thread-safety-model.md) → [C 扩展迁移](examples/c-extension-porting.md) → [abi3t 轮子](examples/abi3t-wheels.md) | 3~5 天 |
| 源码研究者 | [00](concepts/00-gil-and-why-remove.md) → [01](concepts/01-pep703-design.md) → [02](concepts/02-reference-counting.md) → [03](concepts/03-memory-management.md) → [04](concepts/04-container-locks.md) → [05](concepts/05-gc-stop-the-world.md) | 1~2 周 |

## 概念文档（concepts/）

**问题与方案**

* [00-GIL 是什么，以及为什么要拆掉它](concepts/00-gil-and-why-remove.md) — GIL 真正保护的三类不变量、三层代价、Greg Stein / Gilectomy 的失败模式。
* [01-PEP 703 设计全景](concepts/01-pep703-design.md) — 双构建决策、四类改动、C API 三个配套。

**四组核心机制**

* [02-引用计数体系](concepts/02-reference-counting.md) — BRC 四状态机、永生对象、延迟计数、按线程计数。
* [03-内存管理与安全回收](concepts/03-memory-management.md) — mimalloc 四堆、QSBR、内存增长的五项来源。
* [04-容器锁与临界区](concepts/04-container-locks.md) — `ob_mutex`、临界区挂起语义、乐观无锁读、borrowed reference 替代表。
* [05-停世界 GC 与线程状态](concepts/05-gc-stop-the-world.md) — 线程三态、两次 STW、放弃分代、`f_locals` 崩溃。

**语义与操作**

* [06-Python 层线程安全模型](concepts/06-thread-safety-model.md) — 三档保证、四类不安全操作、三问法、行为差异清单。
* [07-运行时开关与构建识别](concepts/07-runtime-switch.md) — 三层状态判断、`PYTHON_GIL`、GIL 自动回退排查、轮子标签。

**判断与决策**

* [08-发布节奏与路线争议](concepts/08-release-timeline.md) — Phase I/II/III、PEP 779/803/805、Summit 2026、2026-12 现状。
* [09-代价、限制与真实开销](concepts/09-costs-limits.md) — 性能/内存量化、五类限制、自测脚本。
* [10-选型决策指南](concepts/10-decision-guide.md) — 四方案边界、决策树、收益估算、迁移成本。

## 实战示例（examples/）

* [安装、验证与基准测量](examples/install-and-verify.md) — 三平台安装、状态验证、GIL 回退定位、可复现基准。
* [纯 Python 并行实战](examples/pure-python-parallel.md) — 四步改造到 6.3x、三个反模式、实测对照。
* [C 扩展迁移三步法](examples/c-extension-porting.md) — 声明支持、借用引用审计、临界区保护、TSAN 验证。
* [abi3t 轮子发布](examples/abi3t-wheels.md) — 编译目标、不透明 `PyObject`、`PyModExport_*`、wheel 标签与构建工具。

## 信源参考（references/）

* [官方信源登记](references/official-sources.md) — 11 个 PEP、6 份文档、7 个工具、4 个追踪站、治理讨论记录。
* [生态兼容状态与工具链](references/ecosystem-status.md) — 兼容性三层次、查轮子四法、逐包核查脚本、工具链矩阵。

## 与相邻知识包的关系

| 知识包 | 关系 |
|---|---|
| [CPython 解释器核心架构](../cpython/index.md) | 对象模型、引用计数、GC、字节码引擎的通用基础；本包是其「无 GIL 变体」的专题展开 |
| [CPython / python314 分册](../cpython/python314/02-free-threading.md) | 3.14 视角的自由线程章节；本包补齐 3.15 的 `abi3t`、PEP 805 争议与决策方法，两者互补 |
| [Python 3.14 标准库新特性](../stdlib/index.md) | 标准库层面的变化；本包聚焦运行时并发模型 |

## 信任与生命周期说明

* **status 判定依据**：全部 17 个内容文档（11 概念 + 4 示例 + 2 参考）均为 `status: stable`。内容基于 PEP 正文、Python 3.15 官方文档（3.15.2，2026-12-04 更新）与 SC 决议的一手核对。
* **事实边界**：性能与内存数字全部标注来源与测量口径（pyperformance 官方口径 vs PEP 779 评估口径）；生态状态不给静态快照，只给可复用的查询方法。
* **争议处理**：PEP 805 明确标注为 Draft、作者个人提案、SC 未表态，不与官方路线混同。
* **stale_after 建议**：本主题演进快，建议 2027-06 前复核以下三项——Phase III 是否有新 PEP、PEP 805 是否进入 Accepted、单线程开销的最新官方数字。

本知识包共收录 17 个内容文档，另含 4 个 index.md 与 1 个 log.md。

```{toctree}
:hidden:
:maxdepth: 7

concepts/index
examples/index
references/index
log
```
