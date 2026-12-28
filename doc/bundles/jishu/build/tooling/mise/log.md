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

## 2026-12-28 更新：上游源码快照静态核验（c65d662）

- **动因**：用户把 `jdx/mise` 克隆到本地源码区后，用真实源码快照对既有知识包做静态复核，而不是只停留在文档二手阅读。
- **核验对象**：上游仓库 `jdx/mise` 快照 `c65d662`（`main`，2026-12-27，`Cargo.toml` 版本 `2026.12.20`）的 `src/`、`crates/`、`settings.toml` 与 `docs/`；只读静态核对，**未编译、未运行**（环境无 Rust 工具链与 mise）。
- **结果**：抽样 31 条机制类事实——27 条一致、3 条细化、1 条台账摘要修正、0 条推翻。
  - 细化：F-013（默认安装布局不变，另有实验性 identity install layout 与 Windows `%LOCALAPPDATA%\mise\i` 安装存储）；F-044（安全模式也可经全局 `[settings] safe = true` 开启，拒绝/忽略范围比原文更长）；F-046（沙箱在 Linux/macOS 强制，Windows 仅过滤环境变量并告警后照常运行）。
  - 修正：F-052 台账摘要的 25 步 bootstrap 顺序改为与 `docs/bootstrap.md` 一致的完整顺序（`settings → accounts → plugins → files → packages → …`）。
- **产出**：
  - 新增 [references/source-verification.md](references/source-verification.md)：逐条核验表（含 `仓库相对路径:行` 证据）、三处口径细化、25 步准确顺序、快照内已文档化但本包未覆盖的主题清单（`[deps]`、`mise oci`、`mise lsp`、`lockfile_mode`、tool stubs 等）。
  - [concepts/09-security-and-trust.md](concepts/09-security-and-trust.md)：重写「安全模式」一节，补充沙箱平台差异。
  - [references/facts-and-verification.md](references/facts-and-verification.md)：更新核验方式与 F-013/F-044/F-046/F-052 描述，新增源码静态复核说明。
  - [references/index.md](references/index.md)：登记源码快照信源 S-33 并入 toctree；[references/official-docs-map.md](references/official-docs-map.md)：新增快照 `docs/` 目录增补节。
  - [index.md](index.md) / [knowledge-map.md](knowledge-map.md) / `visual-wiki.html`：同步参考篇数、边界说明与徽章。
- **口径**：源码核验只回答「代码与文档是否支持该说法」；运行期输出、时序仍以官方文档示例为准。

## 2026-12-28 修复：Mermaid 图兼容性规范化

- **问题**：仓库 Mermaid 检查器在 mise 知识包的 18 个文件中报出 84 项问题：`<br/>` HTML 标签（VS Code 预览不支持）、标签内 `\"` 反斜杠转义双引号（Mermaid 词法器不支持）、中文边标签未加双引号、带圈数字 ①②…（VS Code 解析中断）、Unicode 箭头 `→`（兼容性告警）。
- **修复**：用 `lib/checks/mermaid` 的自动修复处理 16 个文件（移除 `<br/>` 改单行、边标签补双引号、带圈数字改阿拉伯数字、`→` 改 `-`），并手工把 3 处 `\"…\"` 改为中文弯引号 `“…”`（`concepts/01-quickstart.md`、`concepts/12-ai-agents-and-mcp.md`、`examples/coding-agent-setup.md`）；同时把 Python 写入造成的 CRLF 归一为 LF。
- **验证**：mise 知识包 Mermaid 检查 `remaining issues: 0`，`check-mermaid-quotes.py` 30 个文件全部通过；toctrees / bundles-index / asset-baseline / utf8 门禁通过。
- **范围**：只改 Mermaid 代码块内的文本，不改图意与正文事实。