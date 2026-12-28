---
type: Concept
title: 五分钟快速上手 mise
description: 从安装到第一个 mise.toml——exec 试用、use 记录工具、set 设环境变量、tasks add 加任务、run 执行、activate 激活 shell 的最短路径
tags: [mise, quickstart, getting-started, mise.toml, activation]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-docs
    resource: https://mise.jdx.dev/getting-started.html
    title: "Getting started"
  - id: mise-readme
    resource: https://github.com/jdx/mise
    title: "jdx/mise README Quickstart"
---

# 五分钟快速上手 mise

官方 Quickstart 的六步，可以浓缩为一条「**先试 → 再记 → 再加 → 最后激活**」的路径 [^mise-docs][^mise-readme]。

```mermaid
flowchart LR
    S1["① 安装<br/>curl mise.run | sh"] --> S2["② 试运行<br/>mise exec node@24 -- node -v"]
    S2 --> S3["③ 写进项目<br/>mise use node@24"]
    S3 --> S4["④ 加环境变量<br/>mise set NODE_ENV=development"]
    S4 --> S5["⑤ 加任务<br/>mise tasks add hello -- ..."]
    S5 --> S6["⑥ 运行<br/>mise run hello"]
    S6 --> S7["⑦ 可选：激活 shell<br/>eval \"$(mise activate bash)\""]
```

## ① 安装

```sh
# macOS / Linux
curl -fsSL https://mise.run | sh
~/.local/bin/mise --version

# Windows PowerShell
irm https://mise.run/powershell | iex
```

如果 `~/.local/bin` 还不在 `PATH` 中，先用完整路径 `~/.local/bin/mise` 调用，直到第 ⑦ 步激活完成。

## ② 不改 shell，先跑一个工具

```sh
mise exec node@24 -- node --version
# v24.x.x
```

`mise exec` 会按需下载 Node.js 24，把它的 `PATH` 只注入这一条命令——**不改任何配置、不污染 shell**。这是评估 mise 最低风险的方式。

## ③ 写进项目配置

```sh
mkdir my-project && cd my-project
mise use node@24
```

`mise use` 会安装匹配版本，并把请求写进当前项目 `mise.toml`：

```toml
[tools]
node = "24"
```

> `"24"` 表示「Node.js 24 系列的最新版」，不是精确版本。需要锁死时用 `mise use --pin node@24`（写解析后的精确版本），或 `mise lock` 生成锁文件（见 [锁文件与升级](10-lockfile-and-upgrade.md)）。个人默认工具用 `mise use --global node@24`，写入 `~/.config/mise/config.toml`。

## ④ 加环境变量与任务

```sh
mise set NODE_ENV=development
mise tasks add hello -- node -e "console.log(process.version, process.env.NODE_ENV)"
```

此时 `mise.toml` 变成：

```toml
[tools]
node = "24"

[env]
NODE_ENV = "development"

[tasks.hello]
run = "node -e 'console.log(process.version, process.env.NODE_ENV)'"
```

## ⑤ 运行任务

```sh
mise run hello
# [hello] $ node -e 'console.log(process.version, process.env.NODE_ENV)'
# v24.x.x development
```

`mise run` 不需要先激活 shell：它自己读取配置、注入 `[tools]` 与 `[env]`；若工具缺失会先安装（除非 `task.run_auto_install` 关闭）。

## ⑥ 可选：激活 shell

交互式 shell 里想直接敲 `node` 而不带 `mise exec --`，就激活 mise：

```sh
# bash
echo 'eval "$(~/.local/bin/mise activate bash)"' >> ~/.bashrc

# zsh
echo 'eval "$(~/.local/bin/mise activate zsh)"' >> "${ZDOTDIR:-$HOME}/.zshrc"

# fish
mkdir -p ~/.config/fish
echo '~/.local/bin/mise activate fish | source' >> ~/.config/fish/config.fish
```

激活后，每次提示符前 mise 用 `hook-env` 刷新 `PATH` 与 `[env]`；切换目录即切换版本。PowerShell、Nushell、Elvish、Xonsh 见 [Shell setup](https://mise.jdx.dev/shell-setup.html) 与 [激活、垫片与 Shell 集成](08-activation-and-shims.md)。

## 日常命令速记

| 目标 | 命令 |
|---|---|
| 给项目加/改工具版本 | `mise use node@24` |
| 设个人默认版本 | `mise use --global node@24` |
| 安装项目声明的全部工具 | `mise install`（含任务工具：`--include-task-tools`） |
| 临时用某版本跑一次 | `mise exec node@24 -- node --version` |
| 看当前目录生效的工具 | `mise ls --current` |
| 看某工具可安装版本 | `mise ls-remote node` |
| 看命令实际指向哪个可执行文件 | `mise which node` |
| 看可升级项 / 升级 | `mise outdated` / `mise upgrade` |
| 记录精确版本与校验和 | `mise lock` |
| 看加载了哪些配置文件 | `mise config ls` |
| 体检安装、激活与配置 | `mise doctor` |
| 看当前项目的工具/任务/环境概览 | `mise status` |

## 团队协作：把 `mise.toml` 提交进 Git

提交 `mise.toml`（以及可选的 `mise.lock`）后，队友和 CI 只需要：

```sh
mise install          # 安装声明的工具
mise run <task>       # 用同一套工具与环境跑任务
```

## 常见第一步的坑

- **`node --version` 和 `mise exec` 结果不一致**：说明激活或 `PATH` 顺序有问题，跑 `mise doctor` 与 `mise which node`。
- **项目配置没生效**：含 `[env]`、模板或 hooks 的配置需要 `mise trust`（见 [安全与信任模型](09-security-and-trust.md)）。
- **`mise use` 改了 shell 里的版本吗**：不会。`use` 只写配置；下一次提示符（激活场景）或下一条 `mise exec`/`mise run` 才生效。

## 相关概念

- [Dev Tools 工具管理](02-dev-tools.md)
- [环境变量](04-environments.md)
- [任务系统基础](06-tasks.md)
- [激活、垫片与 Shell 集成](08-activation-and-shims.md)

[^mise-docs]: Getting started，<https://mise.jdx.dev/getting-started.html>。
[^mise-readme]: jdx/mise README Quickstart，<https://github.com/jdx/mise>。