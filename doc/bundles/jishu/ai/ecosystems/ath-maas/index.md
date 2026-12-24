---
okf_version: "0.2"
type: bundle
id: ath-maas
title: ATH-MaaS 组织全景：37 个仓库的可视化学习地图
description: ATH-MaaS（原 AIDC-AI）组织 2026-12-23 快照的全景教程——37 个公开仓库的十簇能力地图、四条主线（Ovis / Marco / 生成对齐 / Pixelle 应用栈）、文字渲染质量链与四条可迁移洞察，附 20 个 Mermaid 图与口径核验记录。
tags: [ath-maas, aidc-ai, ovis, marco, pixelle, 多模态, 图像生成, 偏好对齐, 文字渲染, 推理agent, 组织全景, 可视化教程]
generated:
  by: doubao-main-agent
  at: "2026-12-23T16:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-23T16:00:00+08:00"
status: stable
stale_after: "2027-06-30"
session: sc-20261223-ath-maas
sources:
  - id: org
    resource: https://github.com/ATH-MaaS
  - id: inventory
    resource: references/source-inventory.md
  - id: facts
    resource: references/facts.md
  - id: verification
    resource: references/verification.md
---

# ATH-MaaS 组织全景：37 个仓库的可视化学习地图

`ATH-MaaS`（旧名 `AIDC-AI`）在 2026-12-23 有 **37 个公开仓库**：35 个有提交、2 个空仓；受跟踪文件 6,059 个、`.py` 文件 2,653 个；29 个 README 挂 arXiv、24 个挂 Hugging Face；末次提交横跨 2024-11 到 2026-12。本包把这张仓库清单变成一张可读、可跳转、可核验的知识地图。[F-001～F-018]

> **组织说明边界**：组织身份（“Alibaba Token Hub 的 Model-as-a-Service 团队”）来自组织本地说明与既有 Pixelle-Video 束的记载，未另行抓取官方组织页；本包所有性能数字均为 README 自述，未独立复现。[F-001、F-021]

## 阅读入口

| 想解决的问题 | 页面 |
|---|---|
| 这个组织有哪些仓库、规模多大、怎么排时间线 | [组织全景](concepts/00-org-overview.md) |
| 37 个仓库怎么分簇、按问题怎么找 | [能力地图与分类学](concepts/01-taxonomy-map.md) |
| Ovis 家族（理解 / 统一模型 / 文字渲染 / 嵌入）怎么演进 | [多模态理解与嵌入](concepts/02-multimodal-understanding.md) |
| 图像/视频生成怎么更快、更对齐、更可控，字写错了怎么修怎么判 | [生成、对齐与文字渲染](concepts/03-generation-and-alignment.md) |
| Marco-o1 / DeepResearch / complex-mcp / 多语言 / 语音 | [推理、Agent、多语言与语音](concepts/04-reasoning-agent-and-language.md) |
| Pixelle-MCP / Studio / Video 与 ComfyUI-Copilot 怎么选 | [Pixelle 应用栈](concepts/05-pixelle-aigc-stack.md) |
| 能迁移的工程模式与四条洞察 | [工程模式与洞察](concepts/06-patterns-and-insights.md) |
| 想动手：怎么定位仓库、固定快照、跑最小路径 | [示例一](examples/00-navigate-and-read.md) · [示例二](examples/01-run-upstream-samples.md) |
| 每个仓库的 commit / 分支 / 许可 / 文件数 | [信源台账](references/source-inventory.md) |
| 每条事实的编号与证据级别 | [事实登记 F-001～F-112](references/facts.md) |
| 计数怎么复核、哪些是自述、信源稳定性怎么处理 | [核验记录](references/verification.md) |

## 可视化图表导览

| 图 | 位置 | 看什么 |
|---|---|---|
| 组织时间线（timeline） | [组织全景](concepts/00-org-overview.md) | 2024 → 2026 的发布节奏 |
| 四条主线总图（flowchart） | [组织全景](concepts/00-org-overview.md) | Ovis / Marco / 对齐 / 应用栈的关系 |
| 十簇能力地图（flowchart） | [能力地图](concepts/01-taxonomy-map.md) | 37 个仓库如何分成 10 簇 |
| 仓库形态决策图 | [能力地图](concepts/01-taxonomy-map.md) | 拿到仓库先问“有没有可运行代码” |
| Ovis 家族谱系（flowchart） | [多模态理解](concepts/02-multimodal-understanding.md) | Ovis1.0 → 2 → U1 / 2.5 → Image / Embedding |
| 生成五层工具箱 | [生成与对齐](concepts/03-generation-and-alignment.md) | 基座→对齐→适配→文字→视频 |
| Diffusion-SDPO 梯度流 / TextVerifier 打分流 | [生成与对齐](concepts/03-generation-and-alignment.md) | 两个核心机制的一图读懂 |
| Marco 家族与 complex-mcp 结构 | [推理与 Agent](concepts/04-reasoning-agent-and-language.md) | 6 子项目、8+7 工具沙箱 |
| Pixelle 应用栈分层与三张架构图 | [Pixelle 应用栈](concepts/05-pixelle-aigc-stack.md) | 四个应用仓的职责边界 |

## 范围与骨架

- **快照边界**：2026-12-23 可见的 37 个公开仓库；每个仓库固定到 GitHub origin + 短 commit hash，不引用本机临时路径（G0）。
- **不含**：star 数、融资/商业数据、外部链接在线可达性、模型实测与 benchmark 复现。
- **组织形态**：采用单 anchor bundle（目录即一个知识包），位于 `jishu/ai/ecosystems/ath-maas/`，与同级的 `kanzan/`、`volcengine/` 一致。`Pixelle-Video` 已有独立产品束，本包不重复其细节，只做交叉引用。
- **文件构成**：7 篇概念 + 2 篇示例 + 3 篇信源/核验 + 3 个子索引 + 根索引 + 日志，共 17 个 Markdown 文件；事实编号 F-001～F-112。

## 七概念产出

采用知识沉淀链路 `R→I→E→V`，session `sc-20261223-ath-maas`；C（原子提交）等待用户明确授权。

| 阶段 | 产出 |
|---|---|
| R | [F-001～F-112](references/facts.md) 事实台账 + [37 仓信源台账](references/source-inventory.md)；数量断言全部脚本计数 |
| I | [I-1～I-4](concepts/06-patterns-and-insights.md) 四条四元组洞察：薄仓库厚价值、统一/专精双轨、评测即产品、入口集成决定采纳 |
| E | [E-1](concepts/06-patterns-and-insights.md) 候选可迁移模式「组织级知识包的三轴定位 + 形态分类」（L1-draft，教学推演） |
| V | [核验记录](references/verification.md)：19 项计数断言独立重算一致，修正 2 处口径（`.py` 2,651→2,653；磁盘 6,050→6,049） |
| C | 未提交、未推送（未获授权） |

## 质量与维护

| 检查 | 当前状态与证据 |
|---|---|
| G0 信源稳定性 | 不引用本地实验区路径或 `file:///` 地址；全部用 GitHub URL + commit；空仓 2 个单列 |
| G1 事实 | 112 条编号事实，标注 实测 / README 自述 / 仓库标注 三级证据 |
| G2 洞察 | 四条均含 陈述 / 证据 / 反常识 / 行动 |
| G3 模式 | E-1 含触发场景、核心步骤、7 条反模式与迁移推演，标为 L1-draft |
| 计数断言 | 19 项 R/V 独立重算一致；两处口径修正留痕（见核验记录） |
| 文档门禁 | 见 [日志](log.md) |
| Git 提交 | 未授权，不执行 |

**维护触发点**：组织新增/归档仓库、ComfyUI-Copilot API 服务状态变化、许可证文件变更，或超过 `stale_after`（2027-06-30）时，重新抓取 37 仓清单并重跑计数脚本更新 F-001～F-020。

返回[生态索引](../index.md) · 更新记录见[日志](log.md)。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```