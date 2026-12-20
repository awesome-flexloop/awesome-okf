---
okf_version: "0.2"
type: Concept
title: "全景：molab 是什么，这两处信源说了什么"
description: "molab 是 marimo 的免费云端 notebook 工作区；微信短帖给出「注册→新建 notebook→specs 挂 GPU」三步与 12h/90min/checkpoint 提醒；官方页面补齐算力、AI、分享、存储与限制条款"
tags: [molab, marimo, overview, cloud-notebook]
sources:
  - id: wx-molab-tip
    resource: https://mp.weixin.qq.com/s/VBZ0duX1T1sWeLt4IGzGdw
    title: 免费 96GB 显存的 Blackwell
    author: 小cho的ai日记
    last_modified: 2026-12-16
  - id: molab-discover
    resource: https://molab.marimo.io/notebooks
    title: molab Discover · cloud-hosted marimo notebooks
---

# 全景：molab 是什么，这两处信源说了什么

## 1. 两处信源

| 信源 | 形态 | 时点 | 说了什么 | 事实编号 |
|---|---|---|---|---|
| 微信公众号「小cho的ai日记」短帖《免费 96GB 显存的 Blackwell》 | 第三方个人推荐（图文短帖） | 2026-12-16 07:00 | 注册 molab → 新建 notebook → 点 specs 挂 GPU；12h 会话、90min 闲置关停、存好 checkpoint、别挖矿搞穿透 | F-001–F-006 |
| molab Discover 页 `molab.marimo.io/notebooks` | 官方站点 | 2026-12-20 抓取 | 教程入口（Welcome / Markdown / Plotting / SQL / Interactive UI / Google Drive）、标签、Trending/Featured 社区 notebook | F-007–F-009 |

本束另外引用了 marimo 官方文档、2026-06-01 与 2026-08-26 两篇公告、Colab 对照页、存储政策页、NVIDIA 产品页与 `restrictions on use` 规则页，用于核验与补全（见 [source-ledger.md](../references/source-ledger.md)）。

## 2. molab 是什么

**molab 是 marimo 的免费云端 notebook 工作区**（F-010）。它把开源响应式 Python notebook **marimo** 跑在云端容器里，提供算力、分享与内置 AI：

| 能力面 | 要点 | 事实编号 |
|---|---|---|
| 默认算力 | 每个 notebook 4 CPU + 32 GB RAM | F-011 |
| GPU | 可挂 NVIDIA RTX Pro 6000 Blackwell（96 GB VRAM、125 TFLOPS，marimo 口径） | F-012–F-013 |
| 会话 | 最长 12 小时；闲置 > 90 分钟自动关停 | F-014 |
| 底座 | CoreWeave Cloud sandboxes（2026-06-01 公告） | F-015 |
| 价格 | 官方 FAQ：免费；2026-06-01 公告：public preview 期间免费，前提是 usage reasonable | F-016、F-059 |
| 编辑器 | marimo 编辑器（响应式、纯 `.py`、内置包管理与 AI） | F-022–F-028、F-031 |
| AI | 内置免费开源模型（无需 API key）+ marimo pair 接 coding agent | F-030–F-033 |
| 分享 | 默认 public 但不可发现；fork、GitHub 同步、WASM、slides/apps、iframe | F-035–F-044 |
| 存储 | 仅持久化源码/文件浏览器上传（<1GB）/`.env`/`mo.persistent_cache` | F-045–F-049 |

## 3. 微信短帖给出的最短路径

短帖正文只有一段话，动作链是（F-003–F-006）：

1. 在 `molab.marimo.io` 注册；
2. 新建 notebook；
3. 点 **specs** 挂上 GPU；
4. 记住预算：**单次 12 小时**、**闲置 90 分钟自动关**；
5. 自己**存好 checkpoint**；
6. 红线：**别挖矿、搞穿透**。

这六步与官方文档基本吻合（F-013、F-014、F-055、F-056），但短帖**没有展开**三件关键事：GPU 资格的限定（F-018）、存储持久化白名单与 1GB 上限（F-045–F-048）、地域限制名单（F-057）。这也是本束要单独写「合规边界」的原因。

## 4. 适用人群与边界

**适合**：

- 想快速试 marimo 响应式 notebook、SQL 单元格、UI 组件的读者；
- 本地没有大显存 GPU、想短期试用「云端 Blackwell + 预装 AI/ML 包」的读者（先确认自己是否在允许的地区与资格范围内）；
- 需要把 notebook 以链接、slides、app 或 iframe 分享出去的读者；
- 想让 coding agent（Claude Code / Codex / OpenCode）通过 marimo pair 协作编辑 notebook 的读者。

**不适合 / 禁止**：

- 把 molab 当通用计算沙箱、跑非交互批处理任务、SSH 远程控制、绕过 marimo 编辑器改用 ComfyUI 等（F-056、F-059）；
- 挖矿、代理/穿透暴露算力、文件托管、转售计算或 AI 端点等（F-055）；
- 位于官方地域限制名单内的用户（F-057）。

## 5. 下一步

- 想核实「免费 GPU」的真实口径 → [01-compute-and-gpu.md](01-compute-and-gpu.md)；
- 想了解 marimo 与 Jupyter 的差别 → [02-marimo-notebook-model.md](02-marimo-notebook-model.md)；
- 动手前先看红线 → [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md)。
