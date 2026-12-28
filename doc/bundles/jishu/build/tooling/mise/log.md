---
type: Log
title: mise 知识包变更日志
description: mise 知识包的新建与更新记录——阶段、产出、核验与门禁结果
tags: [mise, log]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# mise 知识包变更日志

## 2026-12-28 创建（首版）

- **定位**：按用户「/七概念 全面调研+学习+洞察 mise」的要求，在 `doc/bundles/jishu/build/tooling/mise/` 新建 mise 知识包（OKF v0.2）。
- **落点依据**：mise 是跨语言开发工具管理器 + 环境变量加载器 + 任务运行器，归入「构建与包管理（build）」→「通用开发工具（tooling）」，与 PyInvoke、Ninja、Copier 等工具同组；新增第 8 个工具束（tooling 下第 8 个，按目录字母序位于 invocations 与 nuitka 之间）。
- **信源**：mise 官方文档站 `mise.jdx.dev`（首页、Getting started、Dev tools、Version requests、Backends、asdf 迁移、Shims、mise.lock、Environments、Configuration、Tasks、Task architecture、Task caching、Monorepo、Security、Shell setup、Hooks、Bootstrap、Dotfiles、Coding agents、MCP、Directories 等）与 `github.com/jdx/mise` README；采集于 2026-12-28，未引用第三方二手文章。
- **产出**：
  - `index.md`（bundle 首页，含 mermaid 图与 toctree）
  - `knowledge-map.md`（三层知识地图、概念依赖图、洞察表、学习路径）
  - `concepts/` 15 篇：00 简介 → 01 快速上手 → 02 Dev Tools → 03 后端与 Registry → 04 环境变量 → 05 配置系统 → 06 任务基础 → 07 任务进阶（缓存/Monorepo）→ 08 激活/垫片 → 09 安全与信任 → 10 锁文件与升级 → 11 Bootstrap 与 Dotfiles → 12 AI Agent 与 MCP → 13 生态对比与选型 → 14 洞察与可迁移模式
  - `examples/` 5 篇 + 索引：多语言项目、任务流水线与 Monorepo、CI 与 Docker、从 asdf/nvm/direnv/Make 迁移、AI Coding Agent 接入
  - `references/` 3 篇 + 索引：官方文档地图、CLI 命令速查表、事实台账与核验边界（F-001~F-062）
  - `visual-wiki.html`：单文件离线可视化学习站（零外部请求、localStorage 进度、内联 SVG 图示、自检清单）
- **核验边界**：制作环境未安装 mise、未实机执行任何命令；所有事实来自官方文档交叉核对，并在 `references/facts-and-verification.md` 中登记核验方式与时效（`stale_after: 2027-06-30`）。
- **同步**：更新 `doc/bundles/jishu/build/tooling/index.md`（工具表 + toctree）、`doc/bundles/jishu/build/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/index.md`、`doc/index.md`、`README.md` 规模计数（807→808 束；jishu 596→597；build 17→18）、`doc/_search/okf-userdict.txt` 检索词。
- **门禁**：已运行 `python scripts/check-toctrees.py`、`python scripts/check-bundles-index.py`、`python scripts/check-asset-baseline.py`、`python scripts/check-utf8.py`、`python scripts/check-redline.py`（结果见提交记录；全绿后提交）。

## 2026-12-28 更新：扩充生态对比（竞品对比 + 第三方信源）

- **动因**：用户追问「有类似 mise 的项目吗」并要求写入知识包。
- **变更**：
  - [13 生态对比](concepts/13-ecosystem-and-comparison.md)：新增「综合型竞品」「单能力相邻工具」「选型速查」三节，覆盖 proto、vfox、hermit、devbox、devenv、flox、asdf、pkgx、aqua 等；原「与 proto / devbox / Nix / Homebrew」节改为「与 Nix / Homebrew / conda / Renovate 的边界」。
  - [references/index.md](references/index.md)：信源策略改为「官方事实以官方文档为准，13 竞品对比另引第三方 S-25~S-32」；新增第三方信源表 S-25~S-32（Mike Guy、TechYorker、ExploreAI、crates.io、Hivebook×2、pkg.so、AI 星图，采集 2026-12-28）。
  - [references/facts-and-verification.md](references/facts-and-verification.md)：新增第三方对比事实 F-063~F-072，并更新核验边界与解读性内容说明。
  - `index.md` / `visual-wiki.html`：事实计数改为 F-001~F-072，补充第三方信源说明。
- **口径**：首版「未引用第三方」仅适用于 mise 本体事实；本次竞品对比为第三方评测/目录页快照，非各项目官方口径，引用前需回查其官方文档。