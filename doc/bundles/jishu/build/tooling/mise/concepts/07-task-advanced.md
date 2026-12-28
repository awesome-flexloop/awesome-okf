---
type: Concept
title: 任务进阶：并行、缓存与 Monorepo
description: mise 任务的并行调度模型、sources/outputs 新鲜度检查与实验性产物缓存、monorepo 路径任务（//path:task）、workspace project graph 与其它实验特性
tags: [mise, tasks, caching, monorepo, parallel, workspace-graph, experimental]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-caching
    resource: https://mise.jdx.dev/tasks/caching.html
    title: "Task caching"
  - id: mise-monorepo
    resource: https://mise.jdx.dev/tasks/monorepo.html
    title: "Monorepo tasks"
---

# 任务进阶：并行、缓存与 Monorepo

## 并行调度模型

`mise run <task>` 会构建任务依赖图并按并行调度执行 [^mise-caching]：

- `depends` 中的多个依赖**可以并行**，书写顺序不定义先后；
- 需要串行时用 **run steps**（一个任务里多个有序 `run` 步骤），或把命令合进同一个任务；
- 输出以任务名加前缀展示（如 `[build] $ ...`），`--raw` / `--quiet` / `silent` 改变呈现方式；
- `mise run --force <task>` 强制重跑（连同其依赖）；`mise run --dry-run` 只预览。

```mermaid
flowchart LR
    A["mise run ci"] --> B["lint"]
    A --> C["test"]
    A --> D["build"]
    C -. depends .-> D
    D --> E["dist/"]
```

## 任务缓存：两种机制

| 机制 | 比较对象 | 没变化时 | 状态 |
|---|---|---|---|
| **新鲜度检查（freshness）** | sources 与 outputs 的修改时间/文件清单 | 跳过任务，保留已有 outputs | 稳定 |
| **产物缓存（artifact cache）** | sources 内容与其它缓存键输入（BLAKE3） | 恢复 outputs 并重放任务日志；文件被删也能恢复 | 实验（`experimental = true`） |

### 新鲜度检查（稳定特性）

```toml
[tasks.build]
run = "cargo build"
sources = ["Cargo.toml", "src/**/*.rs"]
outputs = ["target/debug/mycli"]
```

第一次运行后，只要所有声明输出都存在、最新 source 早于最新 output、source 文件清单与大小/修改时间都与上次成功运行记录一致、没有零修改时间的 source，且没有带 `sources` 的依赖刚跑过——就会打印 `[build] sources up-to-date, skipping`。

细节：

- mise 会自动把「定义该任务的配置文件」与脚本文件加入 sources：改配置（哪怕改的是别的任务）也会让任务变 stale。
- 只继承 `[env]` 的父配置**不会**自动加入；monorepo 中若任务依赖根 `mise.toml` 的 env，请把 `"../../mise.toml"` 手动写进 `sources`。
- 有 `sources` 没 `outputs` 时，mise 使用 `outputs = { auto = true }`（成功后在 state 目录 touch 一个标记文件）；`outputs = []` 表示「不写文件」，此时新鲜度检查**永不跳过**。
- 带 `sources` 的依赖一旦运行或从缓存恢复，所有依赖它的任务也会运行（除非任务把依赖的输出列入自己的 sources 并开启内容哈希设置）。
- 相关设置：`task.source_freshness_hash_contents`（按 BLAKE3 内容哈希而非 mtime 判断）、`task.source_freshness_equal_mtime_is_fresh`（粗粒度时间戳文件系统）。
- `mise watch` 复用同一份 `sources` 决定监听哪些文件。

### 产物缓存（实验）

```toml
[settings]
experimental = true

[tasks.build]
run = "npm run build"
sources = ["package.json", "src/**"]
outputs = ["dist"]
cache = { enabled = true, env = ["NODE_ENV"] }
```

| 情况 | 行为 |
|---|---|
| 首次运行 | `cache miss: no matching cache entry` → 运行并保存 outputs 与日志 |
| 再次运行且无变化 | `sources up-to-date, skipping`，重放日志 |
| `dist` 被删 | `restored outputs from cache <key>`，恢复文件并重放日志 |
| 改了源码再改回来 | 命中早先输入对应的缓存条目并恢复 |
| 换了 `NODE_ENV` | 新输入 → 重新运行并存第二条 |

要求：`experimental = true`、至少一个 `sources`、显式 `outputs` 或 `outputs = []`；输出路径必须都在任务目录内且不包含任何 source。`outputs = []` 的 lint/test 类任务只缓存结果与日志。带 `secrets` 的任务**永不缓存**；`raw`/`interactive` 任务不保存日志。`mise run --task-cache off`（或 `MISE_TASK_CACHE=off`）只在当次关闭产物缓存。

缓存键包含：source 路径与内容、定义任务的配置文件、任务定义本身（名字、run、参数、shell、输出模式、目录）、任务 `env`、`cache.env` / `task_config.global_env` 指定的变量、可见的 `vars`、`cache.command_inputs` 的输出、解析后的工具版本与选项摘要等。相关扩展：`task_config.cache`（给作用域内所有合格任务默认缓存）、`task_config.global_inputs`（给每个任务加公共输入，比如 lockfile）。远端缓存见实验性的 [Remote task cache](https://mise.jdx.dev/tasks/remote-cache.html)。

## Monorepo 路径任务

当一个仓库里有多个各自需要工具/环境/任务的项目时，把根配置标为 monorepo 根并列出项目目录 [^mise-monorepo]：

```toml
# 仓库根 mise.toml
monorepo_root = true

[monorepo]
config_roots = ["projects/frontend", "projects/backend", "services/*"]

[tools]
node = "24"        # 所有子项目继承

[env]
LOG_LEVEL = "info"
```

子项目各自有 `mise.toml`。其任务获得**路径化的任务名**：

```sh
mise //projects/frontend:build        # 从 monorepo 根开始的绝对路径名
mise run //projects/frontend:build
mise :build                           # 当前所在项目（最近的 config root）的任务
mise //...:test                       # 所有项目的 test
mise '//projects/.../api:build'       # 任意层级下名为 api 的项目
mise '//...:**'                       # 所有项目的所有任务
mise tasks --all                      # 列出 monorepo 全部任务
mise install --monorepo               # 安装所有 config_roots 的工具并集
```

要点：

- **config root** 是拥有 mise 配置文件的目录；`config_roots` 只接受相对路径或**单层 glob**（`services/*`），不支持 `**`、绝对路径、`..`。不写 `config_roots` 时走已弃用的自动发现。
- **路径别名**：`[monorepo.path_aliases]` 给深路径起短名（`"123" = "foo/bar/baz/abc/123"`），`//123:build` 等价于完整路径。
- **跨项目依赖**：`depends = ["//libs/shared:build", ":lint"]`——依赖任务用它自己项目的工具与环境运行；`./...:tests:*` 这种以 `./` 开头的依赖相对声明它的项目解析。
- **分层**：任务拿到「根及以上的工具/env」+「本 config root 的配置」+「任务自身 `tools`/`env`」，后者胜出；任务里还有 `MISE_MONOREPO_ROOT` 与 `MISE_PROJECT_ROOT` 两个环境变量。
- **通配符**：目录部分用 `...`（Bazel/Buck2 约定，匹配零或多级目录），任务名部分 `*` 匹配一个 `:` 分组内、`**` 跨分组。shell 风格 `//projects/*:build` 在目录部分不支持。
- **锁文件**：`[monorepo] lockfile = true` 把整套锁文件提到 monorepo 根（`mise.lock` 等），`false` 则每个项目各放一份；切换为 `true` 时会把项目锁文件合并到根并删除原文件（根条目冲突时胜出）。
- **信任**：普通模式下信任根即信任其下所有配置；**paranoid 模式下不继承**，每个都要单独信任。
- **嵌套根**：多层 `monorepo_root = true` 时最近者生效（如主检出里的 git worktree）；外层 monorepo 的任务不会加载，但外层配置仍作为祖先提供工具/env。

```mermaid
flowchart TB
    R["根 mise.toml<br/>monorepo_root = true<br/>config_roots = projects/frontend, projects/backend"] --> F["projects/frontend/mise.toml<br/>tools.node = 22 · tasks: build, test"]
    R --> B["projects/backend/mise.toml<br/>tasks: build, serve"]
    F --> F1["//projects/frontend:build"]
    F --> F2["//projects/frontend:test"]
    B --> B1["//projects/backend:build"]
    B --> B2["//projects/backend:serve"]
```

### Workspace 项目图（实验性但已入主线文档）

配合 Cargo、uv、Go、Gradle、Node.js 等 workspace 的项目图，mise 可以推断项目及其依赖，用于 `--affected` 只跑受影响任务、导入 package scripts 等。见 [Workspace project graph](https://mise.jdx.dev/tasks/workspace-graph.html)。

## 其它任务相关实验特性

| 特性 | 说明 |
|---|---|
| [矩阵运行](https://mise.jdx.dev/tasks/matrix.md) | 按工具版本组合多次运行任务（本地或 CI 一 job 一格） |
| [内置 shell](https://mise.jdx.dev/tasks/builtin-shell.md) | `shell = "mise"`，跨 Linux/macOS/Windows 的可移植内联命令 |
| [远端任务缓存](https://mise.jdx.dev/tasks/remote-cache.md) | 在 CI 与开发机之间共享产物缓存 |
| [远端任务执行](https://mise.jdx.dev/tasks/remote-execution.md) | `mise run --on <host>`：经 SSH 在另一台机器跑任务并同步声明的 outputs |
| [OpenTelemetry](https://mise.jdx.dev/tasks/opentelemetry.md) | 导出每次运行的 trace，定位慢任务/失败任务 |

## 什么时候别用 mise 任务

- 需要**基于文件时间戳的增量编译**（C/C++ 目标级依赖图）：交给 Ninja / CMake / Bazel；让一个 mise 任务去调用它们，而不是用 `depends` 重复声明同一组边。
- 更复杂的 DAG 与缓存语义：大仓可用 Turborepo / Nx / Bazel 调度，再用一个 mise 任务封装入口。

## 相关概念

- [任务系统基础](06-tasks.md)
- [配置系统](05-configuration.md)
- [任务流水线与 Monorepo 示例](../examples/task-pipeline-and-monorepo.md)
- [CI 与 Docker 落地](../examples/ci-and-docker.md)

[^mise-caching]: Task caching，<https://mise.jdx.dev/tasks/caching.html>。
[^mise-monorepo]: Monorepo tasks，<https://mise.jdx.dev/tasks/monorepo.html>。