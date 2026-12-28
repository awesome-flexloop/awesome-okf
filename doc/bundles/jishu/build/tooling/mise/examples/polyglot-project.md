---
type: Example
title: 多语言项目一键环境（mise.toml 完整示例）
description: Node 24 + Python 3.13 venv + Rust + ripgrep 的完整 mise.toml：工具、环境变量、.env、venv、PATH、锁文件，以及队友与 CI 的上手命令
tags: [mise, example, mise.toml, polyglot, python-venv, dotenv, lockfile]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 多语言项目一键环境

覆盖概念：[Dev Tools](../concepts/02-dev-tools.md) · [后端与 Registry](../concepts/03-backends.md) · [环境变量](../concepts/04-environments.md) · [配置系统](../concepts/05-configuration.md) · [锁文件](../concepts/10-lockfile-and-upgrade.md)

## 项目结构

```text
my-app/
├── mise.toml
├── mise.lock              # mise lock 生成，提交
├── .env                   # 本机变量，不提交（.gitignore）
├── .gitignore             # .env · .venv/ · mise.local.toml · mise.local.lock
├── package.json
├── pyproject.toml
└── Cargo.toml
```

## 完整 `mise.toml`

```toml
[tools]
node = "24"                                          # 核心后端，自动选择
python = "3.13"
rust = "stable"
"github:BurntSushi/ripgrep" = "15"                   # GitHub release 后端别名 → rg

[env]
PYTHONUNBUFFERED = "1"
NODE_ENV = { default = "development" }               # 已有值（如 shell 里）则保留
APP_HOME = "{{ config_root }}"                       # 模板变量

# 指令：加载 .env（不存在就跳过）、把本地 bin 加入 PATH、创建/激活 venv
_.file = ".env"
_.path = ["bin", "node_modules/.bin"]
_.python.venv = { path = ".venv" }

[settings]
lockfile = true                                       # 安装/升级时自动维护 mise.lock
```

> Windows 或需要显式选项时，工具可写成表：`node = { version = "24" }`。
> `_.python.venv = { path = ".venv" }` 会在需要时创建 venv，并在激活/exec/run 时把它放到 `PATH`。

## 首次上手（在项目根）

```sh
mise trust              # 含 [env] / 模板，需要信任一次
mise install            # 安装 node 24 / python 3.13 / rust / ripgrep
mise ls --current       # 确认当前选中的版本与来源
mise lock               # 生成 mise.lock（若已存在则更新）
mise exec -- node --version
mise exec -- rg --version
```

## 队友（或 CI）上手

```sh
mise install --locked   # 严格按 mise.lock 安装
mise exec -- npm ci     # 用项目工具跑应用依赖安装
mise exec -- uv sync    # Python 依赖（若用 uv；pip 亦可）
```

## 在 shell 里日常使用

```sh
eval "$(~/.local/bin/mise activate bash)"     # 一次性生效；或写入 ~/.bashrc

node --version        # → v24.x
python --version      # → Python 3.13.x（.venv 已加入 PATH）
rg --version          # → ripgrep 15.x
echo "$APP_HOME"      # → 项目根目录
```

不激活 shell 的脚本/编辑器/Agent 使用 `mise exec -- <cmd>` 或 shims（见 [08 激活与垫片](../concepts/08-activation-and-shims.md)）。

## 拆解：这份配置做了什么

```mermaid
flowchart LR
    A["mise.toml"] --> B["[tools]<br/>node 24 · python 3.13<br/>rust stable · rg 15"]
    A --> C["[env]<br/>PYTHONUNBUFFERED · NODE_ENV<br/>APP_HOME={{config_root}}"]
    A --> D["指令<br/>_.file=.env · _.path · _.python.venv"]
    B --> E["mise install"]
    C --> F["mise exec / run / activate"]
    D --> F
    E --> G["node · python · cargo · rg"]
    F --> G
```

| 部分 | 关键点 |
|---|---|
| `node = "24"` | 前缀请求：装 24 系列最新版；「锁死」靠 `mise lock`，不改 `mise.toml` |
| `"github:BurntSushi/ripgrep" = "15"` | 显式后端标识符；registry 若无该短名也能安装 |
| `NODE_ENV = { default = "development" }` | 只有未设置/为空时才给默认值；`required` 用于必填项 |
| `APP_HOME = "{{ config_root }}"` | Tera 模板，路径相对项目根，配置搬家不失效 |
| `_.file = ".env"` | 文件不存在不报错；支持 `.json/.yaml/.toml` 与 dotenv |
| `_.path = ["bin", "node_modules/.bin"]` | 不要写 `PATH = ...`（会被忽略） |
| `_.python.venv` | 总是最后求值，让 `python`/`pip` 走 venv |
| `lockfile = true` | 自动创建/更新 `mise.lock`，CI 用 `--locked` |

## 常见变体

**按平台设不同工具条目**（如 Linux 用 `path:` 指向系统已有目录）：

```toml
[tools]
"path:/opt/custom-tool" = { os = ["linux"], arch = ["x86_64"] }
```

**本地覆盖**（不入库，优先级高于 `mise.toml`）：

```toml
# mise.local.toml
[env]
NODE_ENV = "local"
[tools]
node = "24.11.0"
```

**多环境文件**（`MISE_ENV=staging mise run ...` 时额外加载 `mise.staging.toml`）：

```toml
# mise.staging.toml
[env]
API_BASE = "https://staging.example.com"
```

## 排错

```sh
mise doctor                     # PATH / 激活 / 配置 / shims 体检
mise config ls                  # 到底加载了哪些配置
mise ls --current               # 每个工具选了哪个版本、来自哪份配置
mise which node                 # 命令实际命中的可执行文件
mise env | grep APP_HOME        # 看环境变量解析结果
```

| 现象 | 先查 |
|---|---|
| `Config files in ... are not trusted` | 先 `mise trust`（见 [09 安全](../concepts/09-security-and-trust.md)） |
| 工具版本不是期望的 | `mise ls --current` 看来源；子目录 `mise.toml`、`mise.local.toml` 优先级更高 |
| `node` 命令不是 mise 的 | `mise doctor` 看 `PATH` 顺序；激活是否生效 |
| `.env` 没加载 | 文件名/相对路径是否正确；`_.file` 不存在会静默跳过 |

## 相关示例

- [任务流水线与 Monorepo](task-pipeline-and-monorepo.md)
- [CI 与 Docker 落地](ci-and-docker.md)