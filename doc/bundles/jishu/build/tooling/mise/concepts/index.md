# 概念文档

本目录包含 mise 的 15 个概念文档（含索引），按「认知 → 配置 → 任务 → 运行通道 → 安全 → 进阶 → 洞察」的学习路径排列。

## 第一段：认知与上手

* [00 简介与定位](00-introduction.md) — mise 是什么（读音/词源）、rtx→mise 历史、安装方式、一个 CLI 承担的四种职责。
* [01 五分钟快速上手](01-quickstart.md) — `exec` → `use` → `set` → `tasks add` → `run` → 激活的最短路径。
* [02 Dev Tools 工具管理](02-dev-tools.md) — `[tools]` 声明、版本请求语法、日常命令、自动更新与清理。

## 第二段：工具来源与配置

* [03 后端与 Registry](03-backends.md) — 后端家族（core/asdf/aqua/cargo/npm/…）、工具选项、别名、idiomatic 版本文件、asdf 迁移。
* [04 环境变量](04-environments.md) — `[env]` 设置/取消、`_.file/_.path/_.source` 指令、模板与展开、required/default、延迟求值、secrets。
* [05 配置系统](05-configuration.md) — 配置层级与文件命名、合并规则、`conf.d`、`[vars]/[settings]`、写操作落点。

## 第三段：任务系统

* [06 任务系统基础](06-tasks.md) — TOML 任务 vs 文件任务、`depends/wait_for/run`、任务参数、模板、`mise watch`。
* [07 任务进阶：并行、缓存与 Monorepo](07-task-advanced.md) — 并行模型、sources/outputs 缓存、monorepo 路径任务与 workspace graph、实验特性。

## 第四段：运行通道与安全

* [08 激活、垫片与 Shell 集成](08-activation-and-shims.md) — `activate`、`hook-env`、shims、`exec`、`shell` 的取舍与 IDE/CI 用法。
* [09 安全与信任模型](09-security-and-trust.md) — 配置信任、隐式信任、安全模式、paranoid 模式、下载校验、最小发布年龄、沙箱、secrets。
* [10 锁文件、可复现与升级](10-lockfile-and-upgrade.md) — `mise.lock`、`--locked`、升级策略、自动更新、升级 PR。

## 第五段：机器级扩展与 AI 协作

* [11 Bootstrap 与 Dotfiles](11-bootstrap-and-dotfiles.md) — `mise bootstrap` 的声明式机器配置、25 步运行顺序、幂等、dotfiles 与历史回滚。
* [12 AI Coding Agent 与 MCP](12-ai-agents-and-mcp.md) — Claude Code hook、Codex shims、`mise status`、内置 Skill、`mise mcp`、沙箱预配链。

## 第六段：对比与洞察

* [13 生态对比、架构与选型](13-ecosystem-and-comparison.md) — 与 asdf/proto/Homebrew/nvm/direnv/Make 的边界对比、核心对象与选型建议。
* [14 洞察与可迁移模式](14-insights-and-patterns.md) — 5 条洞察（I-01~I-05）与 5 个 L1 可迁移模式。

```{toctree}
:hidden:
:maxdepth: 7

00-introduction
01-quickstart
02-dev-tools
03-backends
04-environments
05-configuration
06-tasks
07-task-advanced
08-activation-and-shims
09-security-and-trust
10-lockfile-and-upgrade
11-bootstrap-and-dotfiles
12-ai-agents-and-mcp
13-ecosystem-and-comparison
14-insights-and-patterns
```