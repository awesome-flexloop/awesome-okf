---
type: Log
title: GitHub MCP Server 知识包变更日志
description: GitHub MCP Server 知识包的新建记录——阶段、信源、对抗审查与门禁结果
tags: [github-mcp-server, log]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# GitHub MCP Server 知识包变更日志

## 2026-12-28 创建（首版）

- **定位**：按用户「全面学习 + 洞察 `github-github-mcp-server`，生成 OKF wiki 可视化教程」的要求，在 `doc/bundles/jishu/dev/github-mcp-server/` 新建知识包（OKF v0.2），对齐同库 `jishu/build/tooling/mise/` 的源码精读范式。
- **落点依据**：项目是 GitHub 官方 MCP 接入服务，归入「技术 → 开发与协作（dev）」，与 GitHub 平台组、GitHub CLI 同域；作为独立锚点束计入 `jishu/dev` 分组（9→10 束）。
- **信源**：`.chaos/libs/github-ecosystem/github-github-mcp-server` 上游快照 `abadc77`（`main`，2026-12-24，778 文件、约 12 MB、浅克隆 `--depth 1`）的 `README.md`（1931 行）、`docs/`（29 个文件、3232 行）、`server.json`、`go.mod`、`cmd/github-mcp-server/`、`internal/ghmcp/`、`pkg/lockdown/`、`pkg/github/feature_flags.go`、`pkg/scopes/`、`pkg/skills/`；采集于 2026-12-28，未引用二手文章。
- **方法链路**：七概念场景 4 最小闭环 R→I→E→V→C（`.chaos` 源码只读，产物入受治理子模块；V 门四视角对抗审查 6 条攻击点，采纳 6 条修正，含 F-078 文档口径冲突登记）。
- **产出**：
  - `index.md`（bundle 首页，含四张心智模型图与 toctree）
  - `knowledge-map.md`（三层知识地图、概念依赖图、洞察表、学习路径）
  - `concepts/` 11 篇：00 定位 → 01 快速上手 → 02 认证 → 03 工具集与技能 → 04 配置 → 05 Scope 与 Lockdown → 06 传输与 HTTP → 07 特性标志 → 08 Schema 与错误 → 09 企业治理 → 10 洞察与模式
  - `examples/` 4 篇 + 索引：最小权限只读接入、Docker OAuth 与企业版、按角色裁剪工具集与技能、自托管 Streamable HTTP
  - `references/` 3 篇 + 索引：事实台账（F-001~F-080）、上游文档与源码地图、CLI/环境变量/HTTP 头速查
  - `visual-wiki.html`：单文件离线可视化学习站（零外部请求、内联 SVG、工具面收敛模拟器、鉴权决策树、配置偏序模拟器、localStorage 自检清单）
- **核验边界**：只读静态核对，**未编译、未运行** `github-mcp-server`，未调用 GitHub 远程 API；运行期行为与示例输出以官方文档为准，`stale_after: 2027-06-30`。
- **同步**：更新 `doc/bundles/jishu/dev/index.md`、`doc/bundles/index.md`、`doc/index.md`、`README.md` 规模计数（808→809 束；jishu 597→598；dev 9→10）、`doc/_search/okf-userdict.txt` 检索词。
- **门禁（2026-12-28 实测）**：`check-utf8.py`（14639 文件通过）、`check-toctrees.py`（无断链/无孤儿页）、`check-bundles-index.py`（9 域 / 65 组 / 809 束五面一致）、`check-asset-baseline.py`（三处规模数字一致、行尾归一残差 +0）、`pytest tests/unit/test_no_future_annotations.py`（14 passed）；`OKF_BUILD_DOMAIN=jishu sphinx-build -b html` 构建成功，本束 24 篇 md 全部生成 HTML，构建告警均来自存量文档。自建对账：24 篇 md 均有 frontmatter `type`、F-001~F-080 连续 80 条且全部在正文引用、内联链接与 toctree 0 断链、文件全 LF。
- **环境说明**：宿主 `invoke` 因 Python 3.13 环境中 `invocations` 包元数据缺失无法加载 tasks，故逐项运行 `gates.all` 等价的 9 步检查（四份脚本 + 各自 `--self-test` + pytest），结论等价。
