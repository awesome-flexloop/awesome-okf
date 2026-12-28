---
type: Example
title: 任务流水线与 Monorepo 示例
description: 一个前端+后端 monorepo 的 mise 任务模板——depends 并行、run steps、参数、sources/outputs 新鲜度与实验性产物缓存、//path:task 路径任务与跨项目依赖
tags: [mise, example, tasks, monorepo, caching, depends]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 任务流水线与 Monorepo 示例

覆盖概念：[任务系统基础](../concepts/06-tasks.md) · [任务进阶：并行、缓存与 Monorepo](../concepts/07-task-advanced.md) · [配置系统](../concepts/05-configuration.md)

## 场景

```text
acme/
├── mise.toml                     # monorepo_root = true
├── projects/
│   ├── frontend/                 # React + Vite
│   │   ├── mise.toml
│   │   └── package.json
│   └── backend/                  # Python FastAPI
│       ├── mise.toml
│       └── pyproject.toml
```

## 根 `mise.toml`

```toml
monorepo_root = true

[monorepo]
config_roots = ["projects/frontend", "projects/backend"]
lockfile = true                    # 所有子项目共用根 mise.lock（新版 mise 默认）

[tools]
node = "24"                        # 子项目继承；子项目可覆盖

[env]
LOG_LEVEL = "info"

[tasks.ci]
description = "Run every project's checks in parallel from the repo root"
depends = ["//projects/frontend:check", "//projects/backend:check"]

[tasks.dev]
description = "Start dev servers in parallel"
depends = ["//projects/frontend:dev", "//projects/backend:dev"]
```

## `projects/frontend/mise.toml`

```toml
[tools]
node = "24"

[tasks.install]
description = "Install npm dependencies"
sources = ["package.json", "package-lock.json"]
outputs = ["node_modules/.package-lock.json"]   # 装完包后才出现
run = "npm ci"

[tasks.build]
description = "Build production bundle"
depends = ["install"]
sources = ["src/**/*.ts", "src/**/*.tsx", "index.html", "vite.config.ts", "package.json"]
outputs = ["dist"]
run = "npm run build"

[tasks.typecheck]
description = "TypeScript typecheck"
sources = ["src/**/*.ts", "src/**/*.tsx", "tsconfig.json", "package.json"]
outputs = []                                    # 不写文件 → 新鲜度检查不跳过
run = "npx tsc --noEmit"

[tasks.test]
description = "Run unit tests"
depends = ["install"]
sources = ["src/**", "tests/**", "vite.config.ts"]
outputs = []
run = "npm test -- --run"

[tasks.check]
description = "All frontend checks"
depends = ["typecheck", "test", "build"]

[tasks.dev]
description = "Start Vite dev server"
tools = { node = "24" }
run = "npm run dev"
```

## `projects/backend/mise.toml`

```toml
[tools]
python = "3.13"

[env]
_.python.venv = { path = ".venv" }

[tasks.install]
description = "Install Python deps with uv"
sources = ["pyproject.toml", "uv.lock"]
outputs = [".venv/.installed"]
run = ["uv sync --frozen", "touch .venv/.installed"]

[tasks.test]
description = "Run pytest"
depends = ["install"]
sources = ["app/**/*.py", "tests/**/*.py", "pyproject.toml"]
outputs = []
run = "pytest -q"

[tasks.check]
description = "Backend checks"
depends = ["test"]

[tasks.dev]
description = "Run FastAPI dev server"
run = "uv run fastapi dev app/main.py"
```

## 运行

```sh
# 在仓库根：并行跑所有项目的检查
mise run ci

# 显式路径任务名
mise run //projects/frontend:build
mise run //projects/backend:test

# 当前所在项目（最近的 config root）的任务
cd projects/frontend
mise run :build

# 所有项目的 test
mise '//...:test'

# 列出 monorepo 全部任务
mise tasks --all

# 只跑某个任务、含依赖的强制重跑
mise run --force //projects/frontend:build
```

```mermaid
flowchart LR
    CI["mise run ci"] --> FC["//projects/frontend:check"]
    CI --> BC["//projects/backend:check"]
    FC --> FT["typecheck"]
    FC --> FTe["test"]
    FC --> FB["build"]
    FTe --> FI["install (npm ci)"]
    FB --> FI
    FB --> FOut["dist/"]
    BC --> BT["test (pytest)"]
    BT --> BI["install (uv sync)"]
```

## 新鲜度与产物缓存

- 第二次 `mise run //projects/frontend:build` 且源码未变时，会打印 `[build] sources up-to-date, skipping`；改了 `src/` 再跑就会重建——`install` 因 `package-lock.json` 未变也会跳过。
- 任务定义所在配置文件**自动加入 sources**：改了 `projects/frontend/mise.toml`（哪怕改的是别的任务）也会让它变 stale。
- 若任务依赖 monorepo 根的 `[env]`（如 `LOG_LEVEL`），把 `"../../mise.toml"` 加进 `sources`，否则根配置的修改不会触发它。
- 想要「删了 `dist/` 也能从缓存恢复、切分支回来秒重建」：开启实验性产物缓存：

```toml
[settings]
experimental = true

[tasks.build]
# 其余字段同上
cache = { enabled = true, env = ["NODE_ENV"] }
```

也可以给整个作用域默认缓存：

```toml
[settings]
experimental = true

[task_config.cache]
enabled = true
env = ["NODE_ENV"]
```

## 跨项目依赖与路径别名

```toml
# 根 mise.toml
[monorepo.path_aliases]
frontend = "projects/frontend"
backend = "projects/backend"

# 或者让某个项目依赖另一个项目
[tasks.smoke]
depends = ["//frontend:build", "//backend:test"]
run = "curl -fsS http://localhost:3000/health"
```

> 依赖任务用**它自己项目**的工具与环境运行；`depends` 中的顺序不代表先后（可并行），要严格串行就用一个任务里的多个 `run` 步骤。

## 迁移自 Makefile 的对照

| Makefile | mise.toml |
|---|---|
| `.PHONY: build test` | 不需要 `.PHONY` |
| `build: deps` | `depends = ["deps"]` |
| `npm ci`（期望你在 shell 里装好 node） | 任务自动带 `[tools]` 版本 |
| `export FOO=1` | 任务 `env = { FOO = "1" }` |
| `make -j4` | 依赖图自动并行 |

## 相关示例

- [多语言项目一键环境](polyglot-project.md)
- [CI 与 Docker 落地](ci-and-docker.md)
- [从 asdf / nvm / direnv / Make 迁移](migrate-from-asdf-nvm-direnv.md)