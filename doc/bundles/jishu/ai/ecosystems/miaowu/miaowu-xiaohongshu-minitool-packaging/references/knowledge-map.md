---
type: reference
title: 知识地图（三层结构 · I/E 落点 · 迁移实践）
description: miaowu-xiaohongshu-minitool-packaging 束的三层知识地图——概念层（打包发布链 6 篇）、方法层（I1–I5 洞察与 T-001–T-010 构造物）、参考层（S1–S5 信源与 18 项 P0 核验），并给出 4 条脱平台迁移实践 M1–M4 与 examples 两问判定
tags: [meoo, miaowu, xiaohongshu, minitool, packaging, knowledge-map]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T14:50:00+08:00"
status: draft
stale_after: "2027-05-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/PFuhblOZMXxInsk3Y3Hpuw
    title: （邀测中～）用 Meoo 一键发布小红书小工具！（微信公众号「秒悟Meoo」，2026-11-15）
---

# 知识地图

## 1. 三层结构

| 层 | 文件 | 回答的问题 |
|---|---|---|
| 概念层 | [00 概览](../concepts/00-overview.md) → [01 准备与硬约束](../concepts/01-prepare-and-constraints.md) → [02 从 Meoo 打包](../concepts/02-package-from-meoo.md) → [03 小红书上传与送审](../concepts/03-upload-in-builder-hub.md) → [04 挂载与邀测](../concepts/04-mount-and-beta.md) → [05 上线清单](../concepts/05-adoption-checklist.md) | 怎么做：把已有 Meoo 应用打包为小红书小工具并上传审核的完整链路 |
| 方法层 | [insights.md](../insights.md) · [patterns.md](../patterns.md) | 为什么这么做：五条洞察与一个可迁移模式 |
| 参考层 | [source-ledger.md](source-ledger.md) · [verification.md](verification.md) · 本页 | 事实从哪来、可信到什么程度、能迁移到哪 |

## 2. 核心事实与构造物映射

| 构造物 | 支撑事实 | 所属篇章 |
|---|---|---|
| T-001 五步打包发布链操作卡 | F-013–F-048 | [00 概览](../concepts/00-overview.md) |
| T-002 打包前形态闸登记表 | F-014–F-017；`S3` | [01 准备与硬约束](../concepts/01-prepare-and-constraints.md) |
| T-003 打包方式二选一决策表 | F-025–F-031 | [02 从 Meoo 打包](../concepts/02-package-from-meoo.md) |
| T-004 打包后产物清单 | F-033–F-035 | [02 从 Meoo 打包](../concepts/02-package-from-meoo.md) |
| T-005 小红书创作服务平台上传动作表 | F-037–F-045；`S2`、`S3` | [03 小红书上传与送审](../concepts/03-upload-in-builder-hub.md) |
| T-006 源文与官方文档口径差异对照表 | F-016、F-020、F-021、F-038–F-042；`S2`、`S3` | [04 挂载与邀测](../concepts/04-mount-and-beta.md) |
| T-007 路线代际对照表 | F-003、F-038；`S4` | [04 挂载与邀测](../concepts/04-mount-and-beta.md) |
| T-008 最小提示词骨架 | F-022、F-023 | [02 从 Meoo 打包](../concepts/02-package-from-meoo.md) |
| T-009 提交前核对清单 | F-014–F-045 | [05 上线清单](../concepts/05-adoption-checklist.md) |
| T-010 邀测与路径时效自查表 | F-003、F-011、F-048；`S2` | [04 挂载与邀测](../concepts/04-mount-and-beta.md) |

## 3. 脱平台迁移实践（M1–M4）

| 编号 | 实践 | 剥离 Meoo/小红书后仍成立的部分 |
|---|---|---|
| M1 | **打包前先做形态闸** | 任何「从已有 Web 应用导出静态包交给宿主平台」的场景都先过四问：是否静态、是否双端适配、是否依赖外部服务/数据库、是否超体积上限 |
| M2 | **打包方式分叉先选隔离策略** | 同一应用同时服务自建站点与受限宿主时，先决定「原地改」还是「复制独立项目」；复制项目的命名与维护边界写清楚 |
| M3 | **产物清单化交接** | 打包产物不止一个 ZIP：把「可运行包 + 可选发布材料（草稿/提审材料）」列成交接清单，交给宿主平台后台逐项完成 |
| M4 | **路线先验时效** | 平台能力会迭代（打包上传 → 应用内直发）；沿用旧教程前先看发布日期与当前官方文档是否仍载，再决定照做 |

## 4. examples 两问判定

1. 源文是否有读者可照做的安装/配置/代码/实测流程？→ **部分是**：有可照做的点击与上传流程（F-019–F-047），但没有可运行的代码、命令或配置文件。
2. 这些流程是否经作者实测、具备可复现性（版本、输入输出、步骤顺序齐备）？→ **否**：无成品链接、无模型版本、无 ZIP 样例、无审核结果证据；示例提示词未实跑。

第 2 问为否 → **不设 `examples/`**。

## 5. 与同组各束的分工

| 束 | 管什么 | 与本束关系 |
|---|---|---|
| [miaowu-xiaohongshu-minitool-guide](../miaowu-xiaohongshu-minitool-guide/index.md) | 2026-12-15 教程文：Meoo 点选直发路线、六步发布链、《捕梦网》规格提示词 | **路线代际对照**：对方是后一代「在 Meoo 内点选直发」；本束是前一代「打包 ZIP 上传 Builder Hub」 |
| [miaowu-treasure-tool-awards](../miaowu-treasure-tool-awards/index.md) | 宝藏小工具大赏活动规则与投稿 | 本束不涉及活动条款与评奖 |
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 平台功能全景 | 上游事实源 |
| [miaowu-cloud-readiness](../miaowu-cloud-readiness/index.md) | 云服务自测与上线就绪 | 与本文「运行时不能调用外部服务或使用数据库」互为注脚 |
| 本束 `miaowu-xiaohongshu-minitool-packaging` | 已有应用打包成静态 ZIP → 小红书创作服务平台上传审核 → 审核通过后挂载 | 把「打包移交」这段链路拆成可核验事实、硬约束与操作卡 |
