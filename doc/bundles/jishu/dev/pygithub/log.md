---
type: Log
title: PyGithub 知识包变更日志
description: PyGithub 知识包的新建记录——阶段、信源、对抗审查与门禁结果
tags: [pygithub, pygithub-asyncio, log]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# PyGithub 知识包变更日志

## 2026-12-28 创建（首版）

- **定位**：按用户「全面学习 + 洞察 PyGithub，生成 OKF Wiki 可视化教程」的要求，在 `doc/bundles/jishu/dev/pygithub/` 新建知识包（OKF v0.2），对齐同组 `github-mcp-server/` 的源码精读范式。
- **落点依据**：项目是 GitHub REST/GraphQL API 的 Python 面向对象客户端，归入「技术 → 开发与协作（dev）」，与 GitHub 平台组、GitHub CLI、GitHub MCP Server 同域；作为独立锚点束计入 `jishu/dev` 分组（10→11 束）。
- **信源**：`.chaos/libs/github-ecosystem/PyGithub` 上游快照 `c46b502`（`main`，2026-12-09，标题 `Add async package PyGithub-asyncio (#3655)`，浅克隆 `--depth 1`，1552 文件、32 MB）的 `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`pyproject.toml`、`doc/`、`github/`、`async/`、`tests/` 与 `.github/workflows/`，采集于 2026-12-28，未引用二手文章。
- **方法链路**：七概念场景 4 知识沉淀 R→I→E→V→C（`.chaos` 源码只读，产物入受治理子模块；V 门四视角对抗审查 6 条攻击点，采纳 6 条修正，含 F-080 三处文档口径漂移登记）。
- **产出**：
  - `index.md`（bundle 首页，含四张心智模型要点与 mermaid 架构图、toctree）
  - `knowledge-map.md`（三层知识地图、概念依赖图、洞察表、学习路径）
  - `concepts/` 11 篇：00 定位 → 01 快速上手 → 02 对象模型 → 03 懒加载 → 04 HTTP 层 → 05 认证策略 → 06 分页抽象 → 07 异常与重试 → 08 GraphQL 与 OpenAPI → 09 异步生成 → 10 洞察与可迁移模式
  - `examples/` 4 篇 + 索引：首个仓库与 Issue、GitHub App 安装令牌、懒加载与分页组合、从 OpenAPI 路径推导方法
  - `references/` 3 篇 + 索引：事实台账（F-001~F-080）、上游文档与源码地图、常量/认证/异常速查
  - `visual-wiki.html`：单文件离线可视化学习站（零外部请求、内联 SVG 架构与生成流水线图、懒加载请求模拟器、NotSet/None 构造器、HTTP 响应策略分支、认证决策器、分页与 OpenAPI 4 步预测器、localStorage 自检清单）
- **核验边界**：只读静态核对，**未安装 PyGithub 或 PyGithub-asyncio、未运行 pytest、未发起任何 GitHub 远程请求**；运行期行为与示例输出以官方文档为准，`stale_after: 2027-06-30`。
- **同步**：更新 `doc/bundles/jishu/dev/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/index.md`、`doc/index.md`、`README.md` 规模计数（809→810 束；jishu 598→599；dev 10→11）、`doc/_search/okf-userdict.txt` 检索词。
- **门禁（2026-12-28 实测，Python 3.14.0）**：
  - `scripts/check-utf8.py`：14663 个文件通过（EXIT=0）
  - `scripts/check-toctrees.py`：全部 index.md 引用有效、所有内容文档可达（EXIT=0）
  - `scripts/check-bundles-index.py`：9 域 / 65 组 / 810 束五面一致（EXIT=0）
  - `scripts/check-asset-baseline.py`：规模数字无矛盾、行尾归一残差 +0、`.spec/` 泄漏守卫通过（EXIT=0）
  - `scripts/check-section-anchors.py`：存量红（其余 1490 处），全量输出中本束 0 命中，未新增锚点问题
  - `pytest tests/unit/test_no_future_annotations.py`：14 passed
  - 自建对账：24 篇 md 全 LF、均有 frontmatter `type`；F-001~F-080 连续 80 条且全部在正文被引用；内联链接与 toctree 0 断链（修正事实台账尾部 3 处跨束相对链接少一层 `../`）；`visual-wiki.html` 零外部请求、内联 JS `node --check` 通过
- **环境说明**：宿主 `invoke` 无法加载 tasks，故逐项运行 `gates.all` 等价检查；`check-section-anchors.py` 存量红只登记「未新增」，不作为本束阻断。Sphinx 域级构建因本子仓无 `uv.lock` 且 `uv sync --extra doc` 触发 safe-delete 批量确认阻断，改用最小依赖集（`sphinx`/`myst-parser`/`sphinx-book-theme`）跑 `OKF_BUILD_DOMAIN=jishu`：约 37 分钟已产出 6243 页、本束 8 条 `Unknown directive type: 'mermaid'` 告警属最小依赖集缺 `sphinxcontrib-mermaid` 所致（无其他本束专属告警），因按字母序尚未推进到 `jishu/dev` 而在完成后手动终止；本束页面级渲染未作终验，链接/toctree/LF 已由自建与 `check-toctrees.py` 覆盖。
