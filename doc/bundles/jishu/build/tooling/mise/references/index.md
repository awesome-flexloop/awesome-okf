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

**信源策略**：mise 本体的事实（工具、配置、任务、安全、Bootstrap、MCP 等）以 `mise.jdx.dev` 官方文档与 `github.com/jdx/mise` 仓库 README 为唯一权威信源；采集日期 **2026-12-28**。**仅** [13 生态对比](../concepts/13-ecosystem-and-comparison.md) 中的竞品对比（proto/vfox/hermit/devbox/devenv/flox/pkgx/aqua/asdf 等）另外引用了第三方评测/目录页（S-25~S-32，采集于 2026-12-28，仅作选型参考，不代表各项目官方口径）。官方文档每个页面都有 Markdown 镜像（把 `.html` 换成 `.md`）与 `llms.txt` 索引，便于复核。

### 官方信源（S-01~S-24）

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

### 第三方生态对比信源（S-25~S-32，仅用于 13 生态对比）

| 编号 | 信源 | 位置 | 本包用途 |
|---|---|---|---|
| S-25 | Mike Guy, *Exploring Mise*（2026-10-23） | <https://mikeguy.co.uk/posts/exploring-mise/> | asdf/vfox/proto/aqua 定位对比；vfox Go+Lua+Windows；asdf 500+ 插件、shim 开销 |
| S-26 | TechYorker, *Best Development Environment Management Tools in 2026*（2026-10） | <https://techyorker.com/best/development-environment-management-tools/> | devbox/devenv/flox/guix 等 Nix 系环境管理器对比；mise 定位 |
| S-27 | ExploreAI Directory, *mise (2026)*（2026-10-21） | <https://www.exploreai.directory/terminal/mise> | mise vs asdf/nvm/pyenv/direnv/Nix 对比表；devbox 对 Nix 的依赖 |
| S-28 | crates.io `proto_cli`（v0.65.0） | <https://crates.io/crates/proto_cli> | proto：Rust、WASM 插件、多语言、moon 工具链 |
| S-29 | Hivebook, *proto — moonrepo's pluggable toolchain manager* | <https://www.hivebook.wiki/wiki/proto-moonrepo-s-pluggable-toolchain-manager> | proto：`.prototools`、800+ 工具、从生态文件推断版本、moon 集成 |
| S-30 | pkg.so, *hermit* + Cash App Hermit 文档 | <https://pkg.so/brew/hermit/> | hermit：Cash App、`hermit init`/`activate-hermit`、Linux/macOS、HCL 清单、Apache-2.0 |
| S-31 | Hivebook, *pkgx — cross-platform package runner* | <https://hivebook.wiki/wiki/pkgx-cross-platform-package-runner> | pkgx：原 tea、Max Howell、单二进制运行工具、Windows 实验性 |
| S-32 | AI 星图, *Best mise Alternatives* | <https://www.myaiexp.com/en/alternatives/dev-tools/mise> | mise 替代品速览（asdf/devbox/nvm 等） |

> 上述第三方页面为 2026-12-28 采集的快照；竞品能力变化快，引用时请回查各项目官方文档。对应事实已登记为 [事实台账](facts-and-verification.md) 的 F-063~F-072。

### 上游源码快照（S-33，仅用于静态复核）

| 编号 | 信源 | 位置 | 本包用途 |
|---|---|---|---|
| S-33 | `jdx/mise` 上游快照 `c65d662`（2026-12-27，Cargo 版本 `2026.12.20`） | <https://github.com/jdx/mise/tree/c65d662d22f2cca0a6d08d3b4457ccaa196d68d1> | 源码静态复核：`settings.toml` 默认值、`src/`/`crates/` 实现与注释、同快照 `docs/` 原文（见 [源码核验记录](source-verification.md)） |

> 源码快照只用于核对「代码与文档是否支持台账说法」，不作运行时结果证明；快照之后上游仍会变化。

详细页面地图见 [官方文档地图](official-docs-map.md)；命令速查见 [CLI 命令速查表](cli-cheatsheet.md)；核验边界见 [事实台账与核验边界](facts-and-verification.md)；源码静态复核见 [源码核验记录](source-verification.md)。

```{toctree}
:hidden:
:maxdepth: 2

official-docs-map
cli-cheatsheet
facts-and-verification
source-verification
```