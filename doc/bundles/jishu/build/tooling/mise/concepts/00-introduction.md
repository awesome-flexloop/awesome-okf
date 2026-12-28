---
type: Concept
title: mise 简介与定位
description: mise（读音 meez，mise-en-place 缩写）是什么——一个 Rust 写的多语言开发工具管理器、环境变量加载器与任务运行器；历史、安装方式与设计哲学
tags: [mise, introduction, dev-tools, version-manager, task-runner, rust]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-docs
    resource: https://mise.jdx.dev/
    title: "mise 官方文档"
  - id: mise-github
    resource: https://github.com/jdx/mise
    title: "jdx/mise GitHub README"
---

# mise 简介与定位

## 什么是 mise

**mise**（读作 "meez"，是法语 **mise-en-place**「备料到位」的缩写）是一个用 Rust 编写的命令行工具，官方一句话定位是 **"dev tools, env vars, and tasks in one CLI"**——把开发工具版本、环境变量、任务运行器收进一个 CLI 与一份 `mise.toml`，在 shell、编辑器、CI 和 AI Coding Agent 中获得一致体验 [^mise-github][^mise-docs]。

它最初叫 **rtx**，从 `v2024.1.0`（2024 年 1 月）起正式更名为 mise。作者是 Jeff Dickey（GitHub: [@jdx](https://github.com/jdx)），项目采用 MIT 协议。截至 2026-12-28，GitHub 仓库 [jdx/mise](https://github.com/jdx/mise) 约 37.5k stars、1.6k forks、约 1.19 万次提交。

## 三种身份的合一

mise 的 README 用三句话概括其能力（它们**彼此独立**，可以只用其中任意一块）：

1. **像 asdf / nvm / pyenv**——管理 Node、Python、Go、Rust、Terraform 等开发工具的版本，每个项目可以有独立版本；内置 registry 覆盖 **1,000+ 工具**，也可以直接从 GitHub Release、Aqua、Cargo、npm、PyPI 等 **backend** 安装。
2. **像 direnv**——进入目录时自动加载 `[env]` 环境变量、`.env` 文件、`PATH` 条目、Python venv 与 secrets。
3. **像 make**——运行 `mise.toml` 或 `mise-tasks/` 中定义的任务，自带依赖、并行执行、文件监听，并自动注入项目工具与环境。
4. 在此之上还长出了 **`mise bootstrap`**——声明式地配置整台机器（系统包、dotfiles、Git 仓库、服务、macOS 默认值等）。

```mermaid
flowchart TB
    subgraph OLD["过去：四个工具各管一段"]
      A1["nvm / pyenv / asdf<br/>工具版本"]
      A2["direnv + .envrc<br/>环境变量"]
      A3["Makefile / justfile<br/>任务"]
      A4["shell 脚本 / dotfiles 工具<br/>机器初始化"]
    end
    subgraph NEW["现在：一份 mise.toml"]
      B1["[tools]"]
      B2["[env]"]
      B3["[tasks]"]
      B4["[bootstrap] / [dotfiles]"]
    end
    A1 --> B1
    A2 --> B2
    A3 --> B3
    A4 --> B4
```

> 需要区分的是：**包管理器**（npm、uv、cargo、pip 等）仍负责安装项目依赖；mise **提供运行这些包管理器所需的工具**（Node、Python、Rust 版本等）。

## 设计哲学（从文档结构反推）

| 原则 | 体现 |
|---|---|
| **配置即契约** | 一切都从 `mise.toml` 声明：工具、环境变量、任务都在同一份可提交的 TOML 里 |
| **速度优先** | Rust 实现、单二进制；不依赖每次命令都走 shim（可用 `activate` 直接更新 `PATH`） |
| **渐进采用** | 三块能力互相独立；项目已有的 `.nvmrc`、`.python-version`、`.tool-versions` 都能直接读取 |
| **兼容并包** | 兼容 asdf 插件与 `.tool-versions`，又能用 aqua/cargo/go/npm/pipx/ubi/vfox/http/git 等后端扩展 |
| **安全默认** | 项目配置能执行代码，因此默认需要 `mise trust`；下载尽量校验；24h 最小发布年龄 |
| **面向 Agent** | 内置文档 Markdown 镜像、Skill、`mise mcp`、`mise doctor --json` 可被 AI Agent 直接消费 |

## 安装方式

官方推荐的安装入口（详见 [安装文档](https://mise.jdx.dev/installing-mise.html)）：

| 平台 | 方式 |
|---|---|
| macOS / Linux | `curl -fsSL https://mise.run \| sh`，二进制落在 `~/.local/bin/mise` |
| Windows（PowerShell） | `irm https://mise.run/powershell \| iex` |
| Windows（包管理器） | `winget install jdx.mise` |
| Homebrew / apt / dnf / Scoop / cargo 等 | 见官方 Installing mise 页 |

安装后可以先在不改 shell 的前提下试运行：

```sh
mise exec node@24 -- node --version
```

## 与相邻知识包的关系

- [PyInvoke 任务自动化引擎](../pyinvoke/index.md)：Python 世界的任务运行器；mise 的 `[tasks]` 面向多语言、TOML 声明式。
- [Ninja 极速构建系统](../ninja/index.md)：mise 不做「按文件时间戳增量编译」，那是 Ninja/CMake 的领域；mise 的任务缓存是基于 sources/outputs 的跳过/恢复。
- [Copier 项目模板](../copier/index.md)：脚手架负责生成项目；mise 负责项目生成后的环境与任务一致性。

## 相关概念

- [五分钟快速上手](01-quickstart.md)
- [Dev Tools 工具管理](02-dev-tools.md)
- [后端与 Registry](03-backends.md)
- [生态对比、架构与选型](13-ecosystem-and-comparison.md)
- [事实台账与核验边界](../references/facts-and-verification.md)

[^mise-github]: jdx/mise README，<https://github.com/jdx/mise>。
[^mise-docs]: mise 官方文档，<https://mise.jdx.dev/>。