---
type: Reference
title: 信源索引
description: mise 知识包的信源登记——官方文档站、GitHub 仓库、各主题页 URL 与采集日期
tags: [mise, references, sources]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 信源索引

**信源策略**：`mise.jdx.dev` 官方文档与 `github.com/jdx/mise` 仓库 README 为唯一权威信源；采集日期 **2026-12-28**。本包未引用第三方博客/教程/二手总结。官方文档每个页面都有 Markdown 镜像（把 `.html` 换成 `.md`）与 `llms.txt` 索引，便于复核。

| 编号 | 信源 | 位置 | 本包用途 |
|---|---|---|---|
| S-01 | mise 官方文档首页 | <https://mise.jdx.dev/> | 定位、能力总览、快速上手 |
| S-02 | jdx/mise GitHub 仓库 README | <https://github.com/jdx/mise> | 词源/读音、安装、Quickstart、项目数字 |
| S-03 | Getting started | <https://mise.jdx.dev/getting-started.html> | 六步上手、shell 激活 |
| S-04 | Dev tools | <https://mise.jdx.dev/dev-tools/> | 工具解析四步模型、命令面 |
| S-05 | Version requests | <https://mise.jdx.dev/dev-tools/versions.html> | 版本请求语法、idiomatic 文件 |
| S-06 | Backends | <https://mise.jdx.dev/dev-tools/backends/> | 后端家族、后端选择优先级 |
| S-07 | Migrating from asdf | <https://mise.jdx.dev/dev-tools/comparison-to-asdf.html> | 与 asdf 差异、迁移命令 |
| S-08 | Shims | <https://mise.jdx.dev/dev-tools/shims.html> | 垫片机制、`shims.untrusted_config` |
| S-09 | Lockfile (mise.lock) | <https://mise.jdx.dev/dev-tools/mise-lock.html> | 锁文件规则、命令矩阵 |
| S-10 | Environment variables | <https://mise.jdx.dev/environments/> | `[env]` 指令、模板、优先级 |
| S-11 | mise.toml reference | <https://mise.jdx.dev/configuration.html> | 配置层级、文件名、合并规则 |
| S-12 | Tasks | <https://mise.jdx.dev/tasks/> | 任务格式、属性、watch |
| S-13 | Task architecture（依赖与执行顺序） | <https://mise.jdx.dev/tasks/architecture.html> | depends/wait_for/depends_post/run steps |
| S-14 | Task caching | <https://mise.jdx.dev/tasks/caching.html> | 新鲜度、产物缓存、缓存键 |
| S-15 | Monorepo tasks | <https://mise.jdx.dev/tasks/monorepo.html> | 路径任务、config_roots、锁文件 |
| S-16 | Security overview | <https://mise.jdx.dev/security.html> | 信任模型、safe/paranoid 模式、校验、最小发布年龄、沙箱、secrets |
| S-17 | Shell setup | <https://mise.jdx.dev/shell-setup.html> | 各 shell 激活写法 |
| S-18 | Hooks | <https://mise.jdx.dev/hooks.html> | enter/leave/preinstall/postinstall、watch_files |
| S-19 | Bootstrap | <https://mise.jdx.dev/bootstrap.html> | 25 步运行顺序、配置项、重跑语义 |
| S-20 | Dotfiles | <https://mise.jdx.dev/dotfiles.html> | 跟踪、历史检查点与 `mise dot undo` |
| S-21 | Coding agents | <https://mise.jdx.dev/agents.html> | Claude Code hook、Codex shims、`mise status`、skill、预配链 |
| S-22 | AI assistants (MCP) | <https://mise.jdx.dev/mcp.html> | MCP resources/tools、安全约束 |
| S-23 | Directories | <https://mise.jdx.dev/directories.html> | 四类目录、Windows 短路径 |
| S-24 | Glossary / Templates / Settings 等 | <https://mise.jdx.dev/glossary.html> 等 | 术语与细节复核 |

详细页面地图见 [官方文档地图](official-docs-map.md)；命令速查见 [CLI 命令速查表](cli-cheatsheet.md)；核验边界见 [事实台账与核验边界](facts-and-verification.md)。

```{toctree}
:hidden:
:maxdepth: 2

official-docs-map
cli-cheatsheet
facts-and-verification
```