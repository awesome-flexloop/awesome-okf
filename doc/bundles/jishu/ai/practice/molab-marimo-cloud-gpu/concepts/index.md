---
okf_version: "0.2"
type: concept
title: "concepts/ 索引"
description: "molab + marimo 云端 GPU Notebook 教程的概念文档索引——全景、算力与 GPU、marimo 模型、AI 协作、分享与 GitHub、存储与限制、四元组洞察与可迁移模式"
tags: [molab, marimo, cloud-notebook, index]
---

# concepts/ 索引

本目录按「**先看全景与合规 → 再核算力与模型 → 再看协作与分享 → 最后看存储边界与洞察**」的顺序组织 8 篇概念文档。

## 文档列表

| 文档 | 主题 | 关键事实 |
|---|---|---|
| [00-overview.md](00-overview.md) | 全景：molab 是什么、两处信源、能力清单、适用人群 | F-001–F-014 |
| [01-compute-and-gpu.md](01-compute-and-gpu.md) | 算力与 GPU：4C/32G 默认、RTX Pro 6000 Blackwell 规格、12h/90min 会话、GPU 资格三处口径 | F-010–F-021、F-063 |
| [02-marimo-notebook-model.md](02-marimo-notebook-model.md) | marimo 是什么：响应式、纯 .py、无隐藏状态、SQL、包管理、安装与常用命令 | F-022–F-029 |
| [03-work-with-ai.md](03-work-with-ai.md) | 与 AI 协作：marimo pair、内置 AI 助手、模型来源口径与端点限制 | F-030–F-034 |
| [04-sharing-and-github.md](04-sharing-and-github.md) | 分享与 GitHub 同步：静态预览、WASM、badge、slides/apps、iframe 嵌入 | F-035–F-044 |
| [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md) | 存储、密钥与限制：持久化白名单、1GB 上限、`.env`、远程存储、滥用清单、地域限制 | F-045–F-062 |
| [06-insights.md](06-insights.md) | 四条四元组洞察（I-1–I-4） | 基于 F-001–F-063 |
| [07-transferable-pattern.md](07-transferable-pattern.md) | 可迁移模式「免费云算力试用四查」（L1） | 基于 F-001–F-063 |

## 阅读建议

- **先判断「能不能用」**：读 [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md) 的「滥用清单」与「地域限制」两节，再读 [01-compute-and-gpu.md](01-compute-and-gpu.md) 的「GPU 资格三处口径」。
- **准备动手**：读 [02-marimo-notebook-model.md](02-marimo-notebook-model.md) 了解 marimo 与 Jupyter 的差异，再按 [01-first-gpu-notebook-walkthrough.md](../examples/01-first-gpu-notebook-walkthrough.md) 走查。
- **关注方法论**：读 [06-insights.md](06-insights.md) 与 [07-transferable-pattern.md](07-transferable-pattern.md)。

> **叙述纪律**：文中 `F-NNN` 均指向 [source-ledger.md](../references/source-ledger.md)；官方单厂商口径、第三方短帖观点与本束推算分开标注；凡「Select users」「case-by-case」「may be banned」等限定表述，不得读作保证。

```{toctree}
:hidden:
:maxdepth: 2

00-overview
01-compute-and-gpu
02-marimo-notebook-model
03-work-with-ai
04-sharing-and-github
05-storage-secrets-and-limits
06-insights
07-transferable-pattern
```
