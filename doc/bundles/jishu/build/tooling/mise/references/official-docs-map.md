---
type: Reference
title: mise 官方文档地图
description: mise.jdx.dev 文档站的主题页地图——每个页面的路径、对应概念文档、Markdown 镜像与 llms.txt 入口
tags: [mise, references, docs-map, official-docs]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# mise 官方文档地图

> 采集日期 2026-12-28。**每个页面把 `.html` 换成 `.md` 即得 Markdown 镜像**（如 <https://mise.jdx.dev/configuration.md>）；<https://mise.jdx.dev/llms.txt> 列出全部页面与一句话说明，`llms-full.txt` 是合集（约 4 MB）。

## 入门与总览

| 官方页面 | 内容 | 本包对应 |
|---|---|---|
| [首页](https://mise.jdx.dev/) | 定位、能力总览 | [00 简介](../concepts/00-introduction.md) |
| [Getting started](https://mise.jdx.dev/getting-started.html) | Quickstart 六步 | [01 快速上手](../concepts/01-quickstart.md) |
| [Installing mise](https://mise.jdx.dev/installing-mise.html) | 各平台安装方式 | [00 简介](../concepts/00-introduction.md) |
| [Shell setup](https://mise.jdx.dev/shell-setup.html) | bash/zsh/fish/pwsh/nu 激活 | [08 激活与垫片](../concepts/08-activation-and-shims.md) |
| [Migrating from asdf](https://mise.jdx.dev/dev-tools/comparison-to-asdf.html) | asdf 兼容与差异 | [03 后端](../concepts/03-backends.md) · [迁移示例](../examples/migrate-from-asdf-nvm-direnv.md) |
| [Glossary](https://mise.jdx.dev/glossary.html) | 术语表 | 全篇 |

## Dev tools

| 官方页面 | 内容 | 本包对应 |
|---|---|---|
| [Dev tools](https://mise.jdx.dev/dev-tools/) | 工具模型、命令 | [02 Dev Tools](../concepts/02-dev-tools.md) |
| [Core tools](https://mise.jdx.dev/core-tools.html) | 内置工具清单 | [03 后端](../concepts/03-backends.md) |
| [Version requests](https://mise.jdx.dev/dev-tools/versions.html) | 版本语法、idiomatic 文件 | [02 Dev Tools](../concepts/02-dev-tools.md) |
| [Backends](https://mise.jdx.dev/dev-tools/backends/) | 后端家族、选择优先级 | [03 后端](../concepts/03-backends.md) |
| [Tool options](https://mise.jdx.dev/dev-tools/tool-options.html) | 工具选项表 | [02 Dev Tools](../concepts/02-dev-tools.md) |
| [Aliases](https://mise.jdx.dev/aliases.html) | 版本别名与 `[tool_alias]` | [03 后端](../concepts/03-backends.md) |
| [Shims](https://mise.jdx.dev/dev-tools/shims.html) | 垫片机制 | [08 激活与垫片](../concepts/08-activation-and-shims.md) |
| [Lockfile (mise.lock)](https://mise.jdx.dev/dev-tools/mise-lock.html) | 锁文件规则 | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) |
| [Registry](https://mise.jdx.dev/registry.html) | 工具短名索引 | [03 后端](../concepts/03-backends.md) |
| [Update PRs](https://mise.jdx.dev/dev-tools/upgrade-prs.html) | 自动更新 PR（实验） | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) |
| [Review lockfile](https://mise.jdx.dev/dev-tools/review-lock.html) | 演练 lockfile 变更 | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) |

### 后端单页（节选）

`packslip.md` · `aqua.md` · `github.md` · `gitlab.md` · `forgejo.md` · `http.md` · `s3.md` · `cargo.md` · `go.md` · `npm.md` · `pypi.md` · `gem.md` · `dotnet.md` · `spm.md` · `conda.md` · `nix.md` · `spinel.md` · `vfox.md` · `asdf.md` · `ubi.md`（迁移指南）——位于 `https://mise.jdx.dev/dev-tools/backends/<name>.md` 或 `https://mise.jdx.dev/<name>.md`（以 `llms.txt` 为准）。

## Environments 与配置

| 官方页面 | 内容 | 本包对应 |
|---|---|---|
| [Environment variables](https://mise.jdx.dev/environments/) | `[env]`、指令、模板、secrets | [04 环境变量](../concepts/04-environments.md) |
| [mise.toml reference](https://mise.jdx.dev/configuration.html) | 配置层级、文件名、合并规则 | [05 配置系统](../concepts/05-configuration.md) |
| [Settings](https://mise.jdx.dev/configuration/settings.html) | 全部设置项 | [05 配置系统](../concepts/05-configuration.md) |
| [Config environments](https://mise.jdx.dev/configuration/environments.html) | `MISE_ENV` / `-E` / `mise.<env>.toml` | [04 环境变量](../concepts/04-environments.md) |
| [Templates](https://mise.jdx.dev/templates.html) | Tera 模板与 `exec()` | [04 环境变量](../concepts/04-environments.md) |

## Tasks

| 官方页面 | 内容 | 本包对应 |
|---|---|---|
| [Tasks](https://mise.jdx.dev/tasks/) | 任务基础 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Task configuration](https://mise.jdx.dev/tasks/task-configuration.html) | 任务字段全表 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Task arguments](https://mise.jdx.dev/tasks/task-arguments.html) | usage 参数规范 | [06 任务系统基础](../concepts/06-tasks.md) |
| [File tasks](https://mise.jdx.dev/tasks/file-tasks.html) | 文件任务与 `#MISE` 注释 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Task discovery](https://mise.jdx.dev/tasks/task-discovery.html) | 任务发现与优先级 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Task templates](https://mise.jdx.dev/tasks/templates.html) | `extends` 模板 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Dependencies & execution order](https://mise.jdx.dev/tasks/architecture.html) | 依赖与执行顺序 | [06 任务系统基础](../concepts/06-tasks.md) |
| [Task caching](https://mise.jdx.dev/tasks/caching.html) | 新鲜度与产物缓存 | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Monorepo tasks](https://mise.jdx.dev/tasks/monorepo.html) | `//path:task`、路径别名 | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Workspace project graph](https://mise.jdx.dev/tasks/workspace-graph.html) | 项目图、`--affected` | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Matrix](https://mise.jdx.dev/tasks/matrix.html) | 矩阵运行（实验） | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Builtin shell](https://mise.jdx.dev/tasks/builtin-shell.html) | `shell = "mise"`（实验） | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Remote cache](https://mise.jdx.dev/tasks/remote-cache.html) | 远端产物缓存（实验） | [07 任务进阶](../concepts/07-task-advanced.md) |
| [Remote execution](https://mise.jdx.dev/tasks/remote-execution.html) | `--on` SSH 执行（实验） | [07 任务进阶](../concepts/07-task-advanced.md) |

## 安全、机器配置与 Agent

| 官方页面 | 内容 | 本包对应 |
|---|---|---|
| [Security overview](https://mise.jdx.dev/security.html) | 信任、safe/paranoid、校验、沙箱 | [09 安全与信任](../concepts/09-security-and-trust.md) |
| [mise trust](https://mise.jdx.dev/cli/trust.html) | 信任命令细节 | [09 安全与信任](../concepts/09-security-and-trust.md) |
| [Hooks](https://mise.jdx.dev/hooks.html) | shell/install 钩子 | [09 安全与信任](../concepts/09-security-and-trust.md) |
| [Bootstrap](https://mise.jdx.dev/bootstrap.html) | 机器声明式配置 | [11 Bootstrap 与 Dotfiles](../concepts/11-bootstrap-and-dotfiles.md) |
| [Dotfiles](https://mise.jdx.dev/dotfiles.html) | dotfiles 管理 | [11 Bootstrap 与 Dotfiles](../concepts/11-bootstrap-and-dotfiles.md) |
| [Coding agents](https://mise.jdx.dev/agents.html) | Claude Code / Codex 等 | [12 AI Agent 与 MCP](../concepts/12-ai-agents-and-mcp.md) |
| [AI assistants (MCP)](https://mise.jdx.dev/mcp.html) | MCP 服务器 | [12 AI Agent 与 MCP](../concepts/12-ai-agents-and-mcp.md) |
| [mise status](https://mise.jdx.dev/cli/status.html) | `mise status --json` | [12 AI Agent 与 MCP](../concepts/12-ai-agents-and-mcp.md) |
| [Directories](https://mise.jdx.dev/directories.html) | 目录布局 | [02 Dev Tools](../concepts/02-dev-tools.md) |

## CLI 参考

官方 CLI 参考按子命令组织：`https://mise.jdx.dev/cli/<command>.md`（如 [`cli/run`](https://mise.jdx.dev/cli/run.html)、[`cli/lock`](https://mise.jdx.dev/cli/lock.html)、[`cli/upgrade`](https://mise.jdx.dev/cli/upgrade.html)、[`cli/doctor`](https://mise.jdx.dev/cli/doctor.html)）——本包高频命令整理在 [CLI 命令速查表](cli-cheatsheet.md)。

## 快照 `docs/` 目录增补（上游快照 c65d662，2026-12-27）

上表是主条目索引；上游快照 `c65d662` 的 `docs/` 目录实际更全：`dev-tools/` 25 页、`tasks/` 25 页、`bootstrap/` 27 页、`dotfiles/` 11 页、`learn/` 15 页、`security/` 3 页、`configuration/` 7 页、`agents/` 3 页、`concepts/` 3 页等（页面路径与线上 `mise.jdx.dev` 对应，如 `docs/dev-tools/deps.md` ↔ `/dev-tools/deps.html`）。上表未列出、但快照内已有正式文档页的主题：

- `dev-tools/deps`（项目依赖 `[deps]`/`mise deps`，实验）、`dev-tools/mise-oci`（OCI 镜像，实验）、`dev-tools/install-layout`（identity install layout，实验）、`dev-tools/tool-stubs`（工具占位文件）、`dev-tools/update-groups`（更新分组）、`dev-tools/verify-tools`（校验已装工具）、`dev-tools/self-updating-tools`、`dev-tools/github-tokens`、`dev-tools/packslip-resources`、`dev-tools/packslip-verification`、`dev-tools/lock-ci`、`dev-tools/system-installs`；
- `tasks/revisions`（`--at REV`）、`tasks/resource-locks`（任务资源锁）、`tasks/opentelemetry`、`tasks/incremental-builds`、`tasks/web-api`、`tasks/dependency-order`、`tasks/running-tasks`、`tasks/toml-tasks`、`tasks/remote-cache-protocol`；
- 顶层 `lsp`（`mise lsp` 语言服务器）、`demo`、`cache-behavior`、`diagnose`、`direnv`、`ide-integration`、`paranoid`；`configuration/` 下的 `environments`、`environment-variables`、`vars`、`playground`、`project-diagnostics`、`reference/`；`bootstrap/` 与 `dotfiles/` 的专题子页（accounts、firewall、launchd、systemd、remote、secrets、sync、history 等）。

逐条说明与「本包未覆盖」的候选补写清单见 [源码核验记录](source-verification.md)。

## 相关文档

- [信源索引](index.md)
- [事实台账与核验边界](facts-and-verification.md)
- [源码核验记录](source-verification.md)