---
okf_version: "0.2"
type: Reference
title: "信源台账：10 个信源与 F-001–F-063 编号事实"
description: "逐条登记 molab/marimo 信源与事实：微信短帖 S1、molab Discover S2、官方公告/文档/政策/规则页 S3–S8/S10、NVIDIA 产品页 S9"
tags: [molab, marimo, source-ledger, facts]
---

# 信源台账：10 个信源与 F-001–F-063 编号事实

> 类型口径：`third-party` = 第三方个人推荐；`vendor` = marimo/NVIDIA 官方页面（单厂商口径）；`derived` = 本束基于多源对照的推算/裁决。**采集日期均为 2026-12-20**（除各源自身 `last_modified`）。

## 1. 信源表（S1–S10）

| 编号 | 信源 | 类型 | 时点 | URL |
|---|---|---|---|---|
| S1 | 微信公众号「小cho的ai日记」短帖《免费 96GB 显存的 Blackwell》 | third-party | 发布 2026-12-16 07:00 | https://mp.weixin.qq.com/s/VBZ0duX1T1sWeLt4IGzGdw |
| S2 | molab Discover 页 | vendor | 采集 2026-12-20 | https://molab.marimo.io/notebooks |
| S3 | marimo 公告《molab, now with GPUs! (Reintroducing molab)》 | vendor | 2026-06-01 | https://marimo.io/blog/reintroducing-molab |
| S4 | marimo docs《Run in the cloud with molab》 | vendor | 页面更新 2026-12-19，采集 2026-12-20 | https://docs.marimo.io/guides/molab/ |
| S5 | marimo 对照页《marimo as a Colab alternative》 | vendor | 采集 2026-12-20 | https://marimo.io/features/vs-colab-alternative |
| S6 | molab 存储政策页《Storage on molab》 | vendor | 2026-08-26 | https://marimo.io/pages/molab/storage |
| S7 | marimo 公告《Seamless storage in molab》 | vendor | 2026-08-26 | https://marimo.io/blog/seamless-storage-in-molab |
| S8 | marimo docs 首页《marimo: The Reactive Python Notebook》 | vendor | 采集 2026-12-20 | https://docs.marimo.io/ |
| S9 | NVIDIA 产品页《RTX PRO 6000 Blackwell Workstation Edition》 | vendor | 采集 2026-12-20 | https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/ |
| S10 | molab 规则页《molab restrictions on use》 | vendor | 2026-12-04 | https://molab.marimo.io/pages/molab/restrictions |

## 2. 编号事实（F-001–F-063）

### 2.1 两处信源身份（F-001–F-009）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-001 | 微信短帖标题为《免费 96GB 显存的 Blackwell》，发布账号「小cho的ai日记」，发布时间 2026-12-16 07:00 | S1 | third-party |
| F-002 | 短帖正文为一段话并附链接 `https://molab.marimo.io` 与话题 `#AI` | S1 | third-party |
| F-003 | 短帖称 molab 直接给 RTX Pro 6000 | S1 | third-party |
| F-004 | 短帖称「本地跑不动的大模型微调、生图放上来跑」 | S1 | third-party |
| F-005 | 短帖给出步骤：molab.marimo.io 注册，新建 notebook，点 specs 挂上 GPU | S1 | third-party |
| F-006 | 短帖称单次 12 小时、闲置 90 分钟自动关、存好 checkpoint、别挖矿搞穿透 | S1 | third-party |
| F-007 | molab Discover 页位于 `https://molab.marimo.io/notebooks`，提供教程、Trending、Featured 与社区 notebook | S2 | vendor |
| F-008 | Discover 页列出 6 个入门教程：Welcome、Markdown、Plotting、SQL、Interactive UI、Google Drive | S2 | vendor |
| F-009 | Discover 页用标签分类（algorithm、analysis、cad、community、dashboard、finance、geo、jam、llm、math、matplotlib、ml、research、sql、stem、widget 等） | S2 | vendor |

### 2.2 算力与 GPU（F-010–F-021）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-010 | molab 是 marimo 的免费云端 notebook 工作区 | S4、S5 | vendor |
| F-011 | 默认每个 notebook 运行 4 CPUs 与 32 GB RAM | S3、S5 | vendor |
| F-012 | 可挂载 NVIDIA RTX Pro 6000 Blackwell GPU，96 GB VRAM、125 TFLOPS（marimo 口径） | S3、S5 | vendor |
| F-013 | 通过 app header 的 notebook specs 按钮切换 GPU | S3、S4 | vendor |
| F-014 | 会话最长 12 小时；闲置超过 90 分钟自动关停 | S3、S4、S1 | vendor |
| F-015 | 2026-06-01 公告称 molab 运行在 CoreWeave Cloud sandboxes 上 | S3 | vendor |
| F-016 | 2026-06-01 公告称 public preview 期间免费提供 molab（含 GPU），前提是 usage is reasonable | S3 | vendor |
| F-017 | 2026-06-01 公告称可将 GPU 挂到 any notebook | S3 | vendor |
| F-018 | 2026-12-19 抓取的官方 docs 称 Select users can attach a GPU；GPU 授予 verified academic users，其他人 case-by-case | S4 | vendor |
| F-019 | 官方 docs 称 molab notebook 是运行 marimo 的容器，预装 AI/ML/计算科学常用包，启动只需几秒 | S4 | vendor |
| F-020 | NVIDIA 产品页：RTX PRO 6000 Blackwell Workstation Edition 为 Blackwell 架构、96 GB GDDR7 with ECC、1792 GB/sec 带宽、最大功耗 600 W | S9 | vendor |
| F-021 | marimo 对照页称 molab sessions 最长 12 小时、预装 AI/ML/计算科学常用包 | S5 | vendor |

### 2.3 marimo notebook 模型与命令（F-022–F-029）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-022 | marimo 是开源响应式 Python notebook；运行单元格或交互 UI 时自动运行依赖单元格（或按配置标记 stale） | S8 | vendor |
| F-023 | 每个 marimo notebook 存为纯 Python（Git-friendly），可作为脚本执行、作为 app 部署，并原生支持 SQL | S8 | vendor |
| F-024 | marimo 强调 no hidden state、deterministic execution 与内置包管理 | S8 | vendor |
| F-025 | 安装命令为 `pip install marimo`；`marimo[recommended]` 解锁 SQL cells、AI completion 等；`marimo tutorial --help` 列出教程 | S8 | vendor |
| F-026 | `marimo edit` 交互式创建/编辑；`marimo run your_notebook.py` 作为 web app 运行；`python your_notebook.py` 作为脚本执行 | S8 | vendor |
| F-027 | `marimo convert your_notebook.ipynb > your_notebook.py` 可从 Jupyter 转换 | S8 | vendor |
| F-028 | marimo notebook 可运行 pytest，可跨 notebook 导入函数和类 | S8 | vendor |
| F-029 | 本地运行 molab notebook 可用 `marimo edit https://molab.marimo.io/notebooks/nb_...`；本地运行会执行任意 Python 代码，只运行信任的 notebook | S4 | vendor |

### 2.4 AI 协作（F-030–F-034）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-030 | marimo pair 可把 Claude Code、Codex、OpenCode 等 coding agent 连接到运行中的 notebook；需本地安装 skill 并复制「Pair with an agent」菜单给出的 prompt | S3、S4 | vendor |
| F-031 | marimo 编辑器内置 AI 功能（重构/生成单元格等）；molab 免费开放快速开源模型，无需自带 API key | S4、S5 | vendor |
| F-032 | 2026-06-01 公告称内置 AI 由 Weights and Biases Inference 提供，含 Kimi-K2.6 | S3 | vendor |
| F-033 | Colab 对照页称内置 AI 由 CoreWeave Serverless Inference on CoreWeave Forge 提供，无需 API key | S5 | vendor |
| F-034 | 规则页禁止转售、代理或再暴露 molab 的 AI 端点 | S10 | vendor |

### 2.5 分享与 GitHub 同步（F-035–F-044）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-035 | molab notebook 默认 public 但不可被搜索发现（类似 GitHub Gists） | S3、S5 | vendor |
| F-036 | 分享 notebook 只需分享链接；查看者看到静态预览，并可 fork 到自己的工作区 | S4 | vendor |
| F-037 | 可从 GitHub 镜像 notebook（synced notebook），GitHub 作为 source of truth；在 molab UI 的新建 notebook 下拉粘贴 GitHub URL 创建 | S4 | vendor |
| F-038 | GitHub notebook 默认显示静态预览，静态预览页可一键启动临时服务器或 fork；要让静态预览含输出，需提交 session JSON 到 `__marimo__/session/` 目录（编辑器运行自动生成，或 `marimo export session notebook.py` 生成） | S4 | vendor |
| F-039 | WebAssembly 预览可在 GitHub notebook 预览 URL 后加 `/wasm` 或在 Preview 下拉切换；经 Pyodide 运行，不是所有 notebook 都兼容，且无需查看者登录、可嵌入 | S4 | vendor |
| F-040 | 可分享 Open in molab badge：markdown 片段引用 `https://marimo.io/molab-shield.svg`，链接指向 `molab.marimo.io/github/<owner>/<repo>/blob/...` | S4 | vendor |
| F-041 | 每个 notebook 可分享为 data app（Run as app）或 interactive slides（先切换 app preview，再在视图下拉选 slides） | S4 | vendor |
| F-042 | 可用 iframe 嵌入 WASM 预览；查询参数含 `embed`、`mode`、`include-code`、`show-code`，默认值分别为 `false`、`read`、`true`、`true` | S4 | vendor |
| F-043 | 可用 lz-string 压缩源码构造 `https://molab.marimo.io/new/wasm/?embed=true#code/{compressed}` 嵌入；小于 14 KB 可用 URI 编码的 `code` 查询参数替代；查询参数须在 hash 之前 | S4 | vendor |
| F-044 | molab 落地页含 Discover tab 展示社区 notebook；可在社交平台分享并 @ 官方争取收录 | S3、S4 | vendor |

### 2.6 存储、密钥与持久化（F-045–F-054）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-045 | 2026-08-26 起，新 notebook 只持久化源码文件与通过文件浏览器上传/创建且小于 1 GB 的文件 | S6、S7 | vendor |
| F-046 | 所有大于 1 GB 的文件在 teardown 时不保存（仍可在会话中使用，如 HuggingFace 模型/数据集） | S6 | vendor |
| F-047 | 持久化项：代码（`notebook.py` 与任意深度源文件）、文件浏览器上传的文件（精确路径恢复）、`.env`、`mo.persistent_cache` 缓存（受 molab 裁量限额） | S6 | vendor |
| F-048 | 工作区其他内容视为 scratch，在 notebook 关闭时清除 | S6 | vendor |
| F-049 | `.env` 在会话间持久化，通过 sidebar 的 Secrets panel 写入并自动加载；`.env` 不随 fork 复制；文件名必须精确为 `.env`（`secrets.env` 视为普通数据并随 fork 复制） | S6 | vendor |
| F-050 | 2026-08-26 之前创建的 notebook 保留原有数据行为 | S6 | vendor |
| F-051 | 超出限额或需跨 notebook 复用数据时，推荐连接自有远程存储（Google Drive、Hugging Face、S3 兼容） | S6 | vendor |
| F-052 | molab 默认带 fsspec；gdrive-fsspec 随镜像提供；可用 polars 的 `hf://datasets/...` 直接读取 HuggingFace 数据（只拉取查询涉及的行列） | S7 | vendor |
| F-053 | `mo.persistent_cache` 装饰器按函数体与参数缓存计算结果；可缓存紧凑表示而非大体积中间产物，缓存受限额约束 | S7 | vendor |
| F-054 | fork 的 notebook 仍携带数据，保证可分享与可复现 | S7 | vendor |

### 2.7 限制、滥用与地域（F-055–F-062）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-055 | 规则页（2026-12-04 更新）列 abuse 行为：挖矿、连接远程代理或暴露 molab 计算到外部流量、文件托管/媒体服务、DoS、密码破解、深度伪造、主观问题媒体内容、BT/P2P、转售计算、转售/代理/再暴露 AI 端点、规避滥用执法 | S10 | vendor |
| F-056 | 规则页列可能导致 notebook 无警告终止的行为：SSH 等远程控制、绕过 marimo 编辑器改用 ComfyUI 等替代 UI、把 notebook 用于非交互任务 | S10 | vendor |
| F-057 | 规则页地域限制：来自某些国家和地区的账户不被允许，名单包含 China、Hong Kong、Macau（以及 Afghanistan、Belarus、Burma、Cambodia、Central African Republic、Congo (DR)、Cuba、Haiti、Iran、Iraq、Lebanon、Libya、Nicaragua、North Korea、Russia、Somalia、Sudan、Syria、Ukraine 部分区域、Venezuela、Zimbabwe） | S10 | vendor |
| F-058 | 规则页：被封禁后 14 个日历日内可提交申诉；逾期账号与关联数据永久删除 | S10 | vendor |
| F-059 | docs FAQ：molab 免费；不得作为 generic computational sandbox，否则可能终止账户 | S4 | vendor |
| F-060 | docs FAQ：molab 是 marimo 开源 notebook 的托管服务；WASM playground 经 Pyodide 在浏览器运行、计算与包支持有限，molab 用服务器提供完整 Python 能力 | S4 | vendor |
| F-061 | docs：内置包管理器会在 import 时安装缺失包，可在 sidebar 指定版本 | S4 | vendor |
| F-062 | docs：可通过下载按钮下载 notebook 目录，或把 notebook URL 传给 `marimo edit` 本地运行 | S4 | vendor |

### 2.8 本束推算（F-063）

| ID | 事实 | 来源 | 类型 |
|---|---|---|---|
| F-063 | 三处公开口径对 GPU 资格的表述不一致：2026-06-01 公告称 any notebook 且 preview 期间免费；2026-12-19 docs 称 select users / verified academic / case-by-case；2026-12-16 微信短帖称「直接给」——本束裁决以登录后 specs 面板与最新 docs 为准 | S3、S4、S1 对照 | derived |

## 3. 冲突与裁决记录

| 冲突点 | 各方口径 | 裁决 |
|---|---|---|
| GPU 资格 | S3「any notebook」 vs S4「select users」 vs S1「直接给」 | 记录为 F-063；以最新 docs + 实际界面为准，不把旧公告当承诺 |
| 内置 AI 提供方 | S3「Weights and Biases Inference（Kimi-K2.6）」 vs S5「CoreWeave Serverless Inference」 | 两处均为官方页面但时点不同；标注为口径漂移，以编辑器实际显示为准（F-032、F-033） |
| 125 TFLOPS | S3/S5 称 125 TFLOPS；S9 未直接列出该数字 | 保留为 marimo 口径，不升级为 NVIDIA 规格（F-012、F-020） |
| 免费范围 | S3「public preview 期间免费，usage reasonable」 vs S4「free for our community」 | 均标为官方口径，不承诺长期免费（F-016、F-059） |
