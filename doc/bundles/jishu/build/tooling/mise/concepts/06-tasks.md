---
type: Concept
title: 任务系统基础
description: mise 的任务运行器——TOML 任务与文件任务、depends/wait_for/depends_post/run steps 的差异、任务参数（usage spec）、模板、任务发现与 mise watch
tags: [mise, tasks, task-runner, toml-tasks, file-tasks, watch]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-tasks
    resource: https://mise.jdx.dev/tasks/
    title: "Tasks"
  - id: mise-task-arch
    resource: https://mise.jdx.dev/tasks/architecture.html
    title: "Dependencies and execution order"
---

# 任务系统基础

**任务（task）** 是一个「带着项目工具链与环境变量运行」的命名命令或脚本。mise 的任务运行器面向 build、test、lint、dev server 和团队/CI 需要一致执行的命令 [^mise-tasks]。

## 第一个任务

```toml
[tools]
node = "24"

[env]
APP_ENV = "development"

[tasks.check-env]
description = "Print the active Node version and APP_ENV"
run = 'node -e "console.log(process.version, process.env.APP_ENV)"'
```

```sh
mise run check-env
# [check-env] $ node -e "console.log(process.version, process.env.APP_ENV)"
# v24.x.x development
```

**不需要先激活 shell**：`mise run` 自己读配置、注入 `[tools]` 和 `[env]`；工具缺失时默认先安装（`task.run_auto_install` 可关）。常用辅助命令：

```sh
mise tasks ls                # 列出任务
mise tasks info check-env    # 看任务定义在哪、依赖是什么
mise tasks add hello -- node -e "..."   # 快捷创建
mise run --help              # 运行器选项：并行度、输出样式等
```

## 两种任务格式

| 格式 | 适用 | 位置 |
|---|---|---|
| **TOML 任务** | 一两行命令，或主要用来串联其他任务 | `mise.toml` 的 `[tasks.<name>]` |
| **文件任务** | 脚本较长，需要编辑器高亮与 lint | `mise-tasks/` 或其他任务目录下的可执行脚本 |

文件任务示例：

```bash
#!/usr/bin/env bash
#MISE description="Print the active Node version and APP_ENV"
set -euo pipefail
printf 'node %s (APP_ENV=%s)\n' "$(node --version)" "$APP_ENV"
```

> 同一个 `check-env` 只能定义在文件**或** TOML 里，不要重复。Linux/macOS 上记得 `chmod +x`；Windows 如何识别文件任务见官方 File tasks 页。

```mermaid
flowchart LR
    A["mise run check"] --> B["depends: lint ∥ test<br/>并行，不分先后"]
    B --> C["run steps<br/>按顺序执行"]
    C --> D["depends_post<br/>主任务完成后"]
```

## 依赖与执行顺序：四个关键字

| 关键字 | 语义 | 是否并行 | 何时运行 |
|---|---|---|---|
| `depends` | 前置依赖 | 可并行 | 主任务**之前** |
| `wait_for` | 等待另一个任务（不强制它为自己运行） | — | 主任务之前 |
| `depends_post` | 后置依赖 | 可并行 | 主任务**之后** |
| 多个 `run` 步骤（run steps） | 有序步骤 | 串行 | 按书写顺序 |

官方特别提醒：**`depends` 中的先后顺序不定义执行顺序**，它们可以并行跑；确实需要「一步完成再跑下一步」时，用 run steps 或把命令合进同一个任务 [^mise-task-arch]。

```toml
[tasks.check]
description = "Run linting and tests"
depends = ["lint", "test"]

[tasks.lint]
run = "npx eslint ."

[tasks.test]
env = { NODE_ENV = "test" }
run = "node --test"
```

## 常用任务属性

| 属性 | 作用 |
|---|---|
| `run` | 命令字符串；也可写为多步数组/表格（run steps） |
| `description` | 说明文字（`mise tasks ls` 显示） |
| `depends` / `wait_for` / `depends_post` | 依赖关系（可写 `{ task = "...", optional = true }`） |
| `env` | 任务级环境变量（语法同 `[env]`，支持 `_.file` 等） |
| `tools` | 任务专属工具（与项目 `[tools]` 合并，此任务运行时覆盖） |
| `dir` | 任务工作目录（默认 config root） |
| `sources` / `outputs` | 输入与产物路径，用于缓存/新鲜度判断（见 [任务进阶](07-task-advanced.md)） |
| `alias`、`hide`、`shell`、`raw`、`quiet`、`silent`、`timeout` | 别名、隐藏、指定 shell、原始输出、安静模式、超时等 |

完整清单见 [Task configuration reference](https://mise.jdx.dev/tasks/task-configuration.html)。

## 任务参数（usage spec）

任务可以带一个小型 CLI：校验、`--help`、补全。典型做法是在任务上声明 `usage` 规范或用 `{{arg()}}` / `{{flag()}}` 模板：

```toml
[tasks.greet]
description = "Greet someone"
usage = '''
arg "<name>"
flag "--loud" help="Uppercase the greeting"
'''
run = 'echo "Hello, {{arg(name=...)}}!"'
```

细节与完整语法见官方 [Task arguments](https://mise.jdx.dev/tasks/task-arguments.html) 与 [Usage 规范](https://usage.jdx.dev/)。未信任的项目配置下，参数补全不会执行 usage 规范里声明的命令。

## 任务发现与优先级

mise 从当前目录向上找任务，默认任务目录包括 `mise-tasks/`、`.mise/tasks/` 等（可用 `[task_config] includes` 扩展）。同名任务时：

- 高优先级配置文件里的定义胜出；
- 仅存在于默认任务目录（如 `.mise/tasks`）的任务，输给配置文件里定义的同名任务；
- 完整规则见 [Task discovery and precedence](https://mise.jdx.dev/tasks/task-discovery.html)。

## 任务模板（共享默认值）

多个任务（或 monorepo 多个项目）需要相同的 tools/env/args 时，用 `extends` 引用任务模板：

```toml
[task_config.templates.base]
tools = { node = "24" }

[tasks.build]
extends = "base"
run = "npm run build"
```

详见 [Task templates](https://mise.jdx.dev/tasks/templates.html)。

## 文件监听：`mise watch`

```sh
mise watch test        # 文件变化时重跑任务
```

配合任务的 `sources`（或 `[[watch_files]]` 钩子）可以做到「改哪个跑哪个」。`[[watch_files]]` 是激活 shell 在提示符时检查的钩子，不是后台守护进程（见 [hooks](https://mise.jdx.dev/hooks.html)）。

## 一个稍完整的例子

```toml
[tools]
node = "24"

[tasks.build]
description = "Build the app"
sources = ["src/**/*.ts", "package.json"]
outputs = ["dist"]
run = "npm run build"

[tasks.test]
description = "Run tests"
depends = ["build"]
run = "node --test"

[tasks.ci]
description = "CI 入口"
depends = ["lint", "test", "build"]
```

```sh
mise run ci            # lint/test/build 按依赖图并行调度
mise run build         # 第二次运行若 sources 未变可跳过（需缓存配置）
```

## 相关概念

- [任务进阶：并行、缓存与 Monorepo](07-task-advanced.md)
- [环境变量](04-environments.md)
- [任务流水线与 Monorepo 示例](../examples/task-pipeline-and-monorepo.md)
- [对比：PyInvoke 任务自动化引擎](../pyinvoke/index.md)

[^mise-tasks]: Tasks，<https://mise.jdx.dev/tasks/>。
[^mise-task-arch]: Dependencies and execution order，<https://mise.jdx.dev/tasks/architecture.html>。