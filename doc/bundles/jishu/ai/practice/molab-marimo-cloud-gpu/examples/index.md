---
okf_version: "0.2"
type: example
title: "examples/ 索引"
description: "molab + marimo 云端 GPU Notebook 的两篇纸面演练——首次挂载 GPU 走查与会话预算/checkpoint 演练（均未实测）"
tags: [molab, marimo, examples, walkthrough]
---

# examples/ 索引

> **重要**：本目录两篇均为**纸面演练**——基于官方文档与规则页编写的步骤与清单，**未在 molab 注册、未挂载 GPU、未实际运行**。所有界面位置、菜单名称以官方 docs 抓取时点（2026-12-19）为准，可能随版本变化。

| 文档 | 场景 | 产出 |
|---|---|---|
| [01-first-gpu-notebook-walkthrough.md](01-first-gpu-notebook-walkthrough.md) | 从合规预检到挂载 GPU、跑第一个单元格、保存产物 | 一份可执行的首次上手清单 |
| [02-session-budget-and-checkpoint-drill.md](02-session-budget-and-checkpoint-drill.md) | 12h/90min 会话预算下设计 checkpoint 与产物外置 | 一份长任务预算表与故障演练 |

## 使用建议

- 先做 [05-storage-secrets-and-limits.md](../concepts/05-storage-secrets-and-limits.md) 的「合规自检清单」，再走 01；
- 计划跑训练/长计算前，先走 02。

```{toctree}
:hidden:
:maxdepth: 2

01-first-gpu-notebook-walkthrough
02-session-budget-and-checkpoint-drill
```
