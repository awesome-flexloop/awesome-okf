---
okf_version: "0.2"
type: bundle
title: "molab + marimo 云端 GPU Notebook 教程：免费 Blackwell 96GB、会话预算与合规边界"
description: "两处公开信源（微信公众号短帖 + molab.marimo.io/notebooks 及其官方文档/公告/规则页）的 OKF v0.2 转化——molab 是 marimo 的免费云端 notebook 工作区：默认 4 CPU/32GB RAM，可挂 NVIDIA RTX Pro 6000 Blackwell（96GB VRAM、125 TFLOPS，marimo 口径），会话最长 12 小时、闲置 90 分钟自动关停；marimo 为响应式纯 .py notebook；含 GitHub 同步、WASM 预览、slides/apps、marimo pair 与内置 AI；存储仅持久化源码/文件浏览器上传/.env/persistent_cache；官方规则页含滥用清单与地域限制（含 China/Hong Kong/Macau）；63 条编号事实、20 项 P0 核验与 4 条四元组洞察，附可迁移模式「免费云算力试用四查」"
tags: [molab, marimo, cloud-notebook, gpu, rtx-pro-6000, blackwell, free-compute, wechat-article, compliance, storage]
generated:
  by: seven-concepts-cmd
  at: "2026-12-20T09:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-20T09:10:00+08:00"
status: draft
stale_after: "2027-03-20"
sources:
  - id: wx-molab-tip
    resource: https://mp.weixin.qq.com/s/VBZ0duX1T1sWeLt4IGzGdw
    title: 免费 96GB 显存的 Blackwell
    author: 小cho的ai日记
    last_modified: 2026-12-16
  - id: molab-discover
    resource: https://molab.marimo.io/notebooks
    title: molab Discover · cloud-hosted marimo notebooks
  - id: marimo-blog-reintroducing-molab
    resource: https://marimo.io/blog/reintroducing-molab
    title: "molab, now with GPUs! (Reintroducing molab)"
    author: marimo
    last_modified: 2026-06-01
  - id: marimo-docs-molab
    resource: https://docs.marimo.io/guides/molab/
    title: Run in the cloud with molab — marimo docs
    last_modified: 2026-12-19
  - id: marimo-vs-colab
    resource: https://marimo.io/features/vs-colab-alternative
    title: marimo as a Colab alternative
  - id: molab-storage-policy
    resource: https://marimo.io/pages/molab/storage
    title: Storage on molab
    last_modified: 2026-08-26
  - id: marimo-blog-seamless-storage
    resource: https://marimo.io/blog/seamless-storage-in-molab
    title: Seamless storage in molab
    author: marimo
    last_modified: 2026-08-26
  - id: marimo-docs-home
    resource: https://docs.marimo.io/
    title: "marimo: The Reactive Python Notebook — docs"
  - id: nvidia-rtx-pro-6000
    resource: https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/
    title: NVIDIA RTX PRO 6000 Blackwell Workstation Edition
  - id: molab-restrictions
    resource: https://molab.marimo.io/pages/molab/restrictions
    title: molab restrictions on use
    last_modified: 2026-12-04
---

# molab + marimo 云端 GPU Notebook 教程：免费 Blackwell 96GB、会话预算与合规边界

> **类型**：公开信源转化的**平台使用教程 + 合规边界解读**（纸面教程，**未在 molab 注册或实测**）
> **主源一**：微信公众号「小cho的ai日记」2026-12-16 07:00 短帖《免费 96GB 显存的 Blackwell》（F-001–F-006）
> **主源二**：molab Discover 页 `https://molab.marimo.io/notebooks` 与 marimo 官方文档/公告/规则页（F-007–F-062）
> **采集**：2026-12-20；微信短帖 WebFetch 返回空，改用 curl + 浏览器 UA 取到 `content_noencode`；官方页面经 WebFetch 直取
> **性质声明**：微信短帖是**第三方个人推荐**；算力、会话、存储、限制条款来自 marimo 官方页面（单厂商口径，未第三方核验）；**官方规则页明确列有地域限制（含 China / Hong Kong / Macau）**，微信短帖未提及——使用前必须先读 [05-storage-secrets-and-limits.md](concepts/05-storage-secrets-and-limits.md)
> **数据时点**：官方 docs 抓取日 2026-12-19，规则页更新 2026-12-04，`stale_after: 2027-03-20`

## 本文概要

**molab**（`molab.marimo.io`）是 marimo 的免费云端 notebook 工作区：每个 notebook 默认 **4 CPU + 32 GB RAM**（F-011），可在 app header 的 **notebook specs** 按钮挂载 **NVIDIA RTX Pro 6000 Blackwell** GPU（**96 GB VRAM、125 TFLOPS**，marimo 口径，F-012–F-013）；会话最长 **12 小时**，闲置超过 **90 分钟**自动关停（F-014）。它的底座是开源响应式 Python notebook **marimo**：存为纯 `.py`、无隐藏状态、确定性执行、可当脚本/应用/幻灯片、原生 SQL 与内置包管理（F-022–F-028）。

微信短帖用一句话概括了上手路径：**注册 → 新建 notebook → 点 specs 挂 GPU；单次 12 小时、闲置 90 分钟自动关、存好 checkpoint、别挖矿搞穿透**（F-005–F-006）。但官方规则页同时给出了短帖没有展开的硬边界：**滥用清单**（挖矿、代理/穿透、文件托管、转售计算、转售 AI 端点等）、**可能导致 notebook 无警告终止的行为**（SSH 远程控制、绕过 marimo 编辑器改用 ComfyUI、非交互任务），以及**地域限制名单（含 China / Hong Kong / Macau）**（F-055–F-058）。

本束把这两处信源拆成**算力与 GPU、marimo notebook 模型、AI 协作、分享与 GitHub 同步、存储/密钥/限制、洞察与可迁移模式**六部分教程，并显式登记口径冲突（GPU 资格在 blog / docs / 微信短帖三处表述不一致）。

## ⚠️ 阅读前必知的三件事

1. **先查合规，再谈免费**：官方 `restrictions on use` 页（更新于 2026-12-04）明确「Accounts originating from certain countries and regions are not permitted」，名单包含 **China、Hong Kong、Macau**；违规账号可被无通知封禁，申诉窗口 14 个日历日，逾期账号与数据永久删除（F-057、F-058）。微信短帖没有提及这一点。**本束只做信息整理，不构成规避地域限制的建议。**
2. **GPU 资格口径随时间变化**：2026-06-01 公告称「can now attach ... to any notebook」且「GPUs and all — for free, as long as usage is reasonable」（F-016、F-017）；2026-12-19 抓取的官方 docs 写的是「Select users can attach a GPU… verified academic users, and to others on a case-by-case basis」（F-018）；微信短帖（2026-12-16）写「直接给」。**以你登录后 notebook specs 面板的实际可用性与官方 docs 为准**。
3. **12 小时与 90 分钟是硬预算，持久化有白名单**：2026-08-26 起，只有源码、文件浏览器上传的文件、`.env` 与 `mo.persistent_cache` 会跨会话保留；**大于 1 GB 的文件不保存**，其余工作区内容在关闭时清除（F-045–F-048）。长任务必须自己写 checkpoint，并优先把产物写到远程存储（F-051）。

## 文档结构

### concepts/ — 规则拆解与洞察

| 文档 | 主题 |
|---|---|
| [00-overview.md](concepts/00-overview.md) | 全景：molab 是什么、两处信源、能力清单、适用人群与阅读路径 |
| [01-compute-and-gpu.md](concepts/01-compute-and-gpu.md) | 算力与 GPU：4C/32G 默认、RTX Pro 6000 Blackwell 规格、12h/90min 会话、GPU 资格三处口径 |
| [02-marimo-notebook-model.md](concepts/02-marimo-notebook-model.md) | marimo 是什么：响应式、纯 .py、无隐藏状态、SQL、包管理、安装与常用命令 |
| [03-work-with-ai.md](concepts/03-work-with-ai.md) | 与 AI 协作：marimo pair、内置 AI 助手、模型来源口径与端点限制 |
| [04-sharing-and-github.md](concepts/04-sharing-and-github.md) | 分享与 GitHub 同步：静态预览、WASM、badge、slides/apps、iframe 嵌入 |
| [05-storage-secrets-and-limits.md](concepts/05-storage-secrets-and-limits.md) | 存储、密钥与限制：持久化白名单、1GB 上限、`.env`、远程存储、滥用清单、地域限制 |
| [06-insights.md](concepts/06-insights.md) | 四条四元组洞察（I-1–I-4） |
| [07-transferable-pattern.md](concepts/07-transferable-pattern.md) | 可迁移模式「免费云算力试用四查」（L1） |

### examples/ — 纸面演练

| 文档 | 说明 |
|---|---|
| [01-first-gpu-notebook-walkthrough.md](examples/01-first-gpu-notebook-walkthrough.md) | 从合规预检到挂载 GPU 的纸面走查（未实测） |
| [02-session-budget-and-checkpoint-drill.md](examples/02-session-budget-and-checkpoint-drill.md) | 12h/90min 会话预算与 checkpoint 演练（纸面清单） |

### references/ — 信源登记与核验

| 文档 | 说明 |
|---|---|
| [source-ledger.md](references/source-ledger.md) | 10 个信源 + F-001–F-063 编号事实（含 1 条 derived 口径对照） |
| [verification.md](references/verification.md) | 20 项 P0 核验 + V 门四视角意见 |
| [open-questions.md](references/open-questions.md) | U-1–U-8 未披露与待核验项 |

## 核心事实速查

| 项 | 值 |
|---|---|
| molab 定位 | marimo 的免费云端 notebook 工作区（F-010） |
| 默认算力 | 4 CPU + 32 GB RAM（F-011） |
| GPU | NVIDIA RTX Pro 6000 Blackwell：96 GB VRAM、125 TFLOPS（marimo 口径）（F-012） |
| 挂载入口 | app header 的 notebook specs 按钮（F-013） |
| GPU 资格 | 三处口径不一：blog「any notebook」/ docs「select users、verified academic + case-by-case」/ 微信短帖「直接给」（F-017、F-018、F-063） |
| 会话 | 最长 12 小时；闲置 > 90 分钟自动关停（F-014） |
| 底座 | CoreWeave Cloud sandboxes（2026-06-01 公告）（F-015） |
| marimo | 开源响应式 Python notebook，纯 `.py`、无隐藏状态、确定性执行（F-022–F-024） |
| 内置 AI | 免费开放开源模型、无需 API key；可配 marimo pair 接 Claude Code/Codex/OpenCode（F-030–F-033） |
| 分享 | 默认 public 但不可发现；可 fork；GitHub 同步；`/wasm`；slides/apps；iframe（F-035–F-044） |
| 持久化 | 源码 + 文件浏览器上传（<1GB）+ `.env` + `mo.persistent_cache`；>1GB 不保存（F-045–F-049） |
| 滥用与终止 | 禁止挖矿/代理穿透/文件托管/转售计算/AI 端点等；SSH、绕过编辑器、非交互任务可被终止（F-055、F-056） |
| 地域限制 | 名单含 China / Hong Kong / Macau（F-057） |
| 申诉 | 封禁后 14 个日历日内申诉，逾期永久删除（F-058） |
| 事实规模 | F-001–F-063（62 条主源/官方页 + 1 条 derived 口径对照） |

## 阅读路径

1. **我只想知道「免费 GPU 是真是假、能不能用」** → [01-compute-and-gpu.md](concepts/01-compute-and-gpu.md) → [05-storage-secrets-and-limits.md](concepts/05-storage-secrets-and-limits.md)（先看地域与用途限制）；
2. **我想按短帖步骤跑起来** → [01-first-gpu-notebook-walkthrough.md](examples/01-first-gpu-notebook-walkthrough.md)（先做合规预检）；
3. **我想知道 marimo 与 Jupyter/Colab 的差别** → [02-marimo-notebook-model.md](concepts/02-marimo-notebook-model.md)；
4. **我想接 coding agent 或分享/嵌入 notebook** → [03-work-with-ai.md](concepts/03-work-with-ai.md) → [04-sharing-and-github.md](concepts/04-sharing-and-github.md)；
5. **我想跑长任务不丢产物** → [05-storage-secrets-and-limits.md](concepts/05-storage-secrets-and-limits.md) → [02-session-budget-and-checkpoint-drill.md](examples/02-session-budget-and-checkpoint-drill.md)；
6. **我关心方法论与可复用模式** → [06-insights.md](concepts/06-insights.md) → [07-transferable-pattern.md](concepts/07-transferable-pattern.md)。

## 主题关联

- [Jupyter Notebook 教程](../../../document/jupyter/jupyter-notebook/index.md)：同库既有束——传统 notebook 生态；本束的 marimo 以「响应式 + 纯 .py + 无隐藏状态」作为对照面。
- [WSL + Python 打造 Agent 插件体系](../wsl-python-agent-plugin-stack/index.md)：同分组既有束——本地 Python/Agent 工程栈；本束补充「云端 notebook + 远程 GPU」路径。
- [云知声 U2Flash 免费月活动解读与接入排障](../u2flash-free-month/index.md)：同分组既有束——另一类「限时免费算力/API」活动的核验转化；两者共用「先核验资格与时效，再谈使用」的方法。

## 已知边界

- **未实测**：未注册 molab、未挂载 GPU、未运行 notebook；`examples/` 两篇均为纸面演练。
- **官方单厂商口径**：算力、会话、存储与限制均来自 marimo 官方页面，无第三方交叉核验；「125 TFLOPS」为 marimo 公告口径，NVIDIA 产品页只核到 96GB GDDR7 ECC / 1792 GB/s / 600W（F-020）。
- **口径随时间变化**：GPU 资格、免费范围、存储政策均可能调整（2026-06-01 与 2026-08-26 各有一轮变更）。
- **地域限制须逐条核对**：官方规则页名单以抓取时点为准，可能更新（F-057）。
- **时效敏感**：平台规则易变，`stale_after: 2027-03-20`。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```
