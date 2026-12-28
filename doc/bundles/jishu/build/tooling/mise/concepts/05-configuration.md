---
type: Concept
title: 配置系统
description: mise 的配置层级与文件命名、逐段合并规则、conf.d 拆分、[vars] 与 [settings]、.miserc.toml、以及写操作落到哪个文件的规则
tags: [mise, configuration, mise.toml, config-hierarchy, conf.d, settings, vars]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-config
    resource: https://mise.jdx.dev/configuration.html
    title: "mise.toml reference"
---

# 配置系统

mise 的全部行为最终都可回溯到「加载了哪些配置文件、哪一条覆盖了哪一条」。官方给出排查三问：**加载了哪些文件？哪个值赢了？我的修改会写到哪？** [^mise-config]

```sh
mise config          # 列出加载的配置（低优先级在前）
mise config ls       # 同上（列表视图）
mise ls --current    # 每个工具的请求与来源文件
mise use --dry-run node@24   # 预览修改会写到哪个文件
```

## 加载顺序（低 → 高优先级）

```mermaid
flowchart TB
    A["1. 系统配置 /etc/mise<br/>conf.d/*.toml · config.toml · config.&lt;env&gt;.toml"] --> B["2. 全局配置 ~/.config/mise<br/>config.override.toml ≥ conf.d &gt; config.toml &gt; config.local.toml"]
    B --> C["3. 从文件系统根到当前目录逐级<br/>每层：mise.local.toml &gt; mise.toml &gt; mise/… &gt; .mise/… &gt; .config/mise/… &gt; .tool-versions"]
    C --> D["4. 全局覆盖文件 config.override.toml<br/>压过一切，包括 mise.local.toml"]
```

要点：

1. **系统配置** `/etc/mise` 最低。
2. **全局配置** `~/.config/mise`（`MISE_CONFIG_DIR` 可改）次之。
3. **从文件系统根到当前目录**逐级叠加；若设置了 `ceiling_paths`，从最近的 ceiling 目录**之下**开始搜索（ceiling 目录本身不加载）。
4. **全局覆盖文件**（`config.override.toml` 等）优先级最高，连项目的 `mise.local.toml` 也压过——适合机器管理员或沙箱环境强制覆盖。
5. 选择配置环境（`MISE_ENV=dev`）时，各层会追加 `mise.<env>.toml` / `config.<env>.toml`；父目录的环境文件不会覆盖子目录的普通文件。

## 同一目录内的文件名（上 > 下）

| 文件 | 用途 |
|---|---|
| `mise.local.toml` | 个人覆盖，通常不入库 |
| `mise.toml` / `.mise.toml` | 共享项目配置（`.mise.toml` 覆盖 `mise.toml`） |
| `mise/config.toml` | 放在 `mise/` 目录里的项目配置 |
| `mise/conf.d/*/*.toml`、`mise/conf.d/*.toml` | 文件夹片段 / 单文件片段（按名字母序） |
| `.mise/config.toml`、`.mise/conf.d/…` | 隐藏目录 `.mise/` 里的配置与片段 |
| `.config/mise.toml`、`.config/mise/mise.toml`、`.config/mise/config.toml`、`.config/mise/conf.d/…` | 放在 `.config/` 下的项目配置 |
| `.tool-versions` | asdf 兼容格式 |

- 每个 `config.toml` 旁边可以有 `config.local.toml`；每个 `mise.toml` 旁边可以有 `mise.local.toml`。
- 环境文件：`mise.production.toml`、`mise.production.local.toml` 等。
- 可用 `override_config_filenames`、`override_tool_versions_filenames`、`default_config_filename` 自定义文件名。

## 各段合并规则

| 段 | 合并方式 |
|---|---|
| `[tools]` | **按工具名**：最近文件的条目**整体替换**该工具（含选项）；其他工具继承 |
| `[env]` | 按变量名，最近文件赢 |
| `[vars]` | 按变量名，最近文件赢 |
| `[settings]` | 按设置键，最近文件赢（但**未信任的项目配置里的 `[settings]` 被忽略**） |
| `[tasks]` | 按任务名：近目录任务替换父目录同名任务；同目录内无 `run/run_windows/file` 的块只补元数据 |
| `[tool_config]` | 不合并；只作用于同一 config root 里声明的工具 |
| `[completions]` | 按命令，最近文件赢 |
| `[secrets.*]` | 按字段；全局配置中被忽略 |
| `[daemons]` | 按 daemon，最近文件整体替换 |
| `[daemons_settings]` | 按键，子项目继承；全局/系统配置中被忽略 |

## conf.d：按主题拆分配置

```text
~/.config/mise/conf.d/
├── git.toml                  # 单文件片段
└── git-tools/                # 文件夹片段（自身就是一个 config root）
    ├── mise.toml             # 总是加载
    ├── mise.local.toml
    ├── mise.linux.toml       # 平台/环境激活时加载
    └── gitconfig             # 片段内相对路径以该文件夹为基准
```

- 加载顺序：单文件片段按字母序 → 文件夹片段按字母序 → 目录自己的 `config.toml`（所以 `config.toml` 覆盖片段）。
- 点号开头的文件跳过；片段名里的点号已弃用（用 `node-tools.toml` 而不是 `node.tools.toml`）。
- 文件夹片段可以是符号链接，方便从 dotfiles 仓库链接进来。

## `[vars]`：只给模板用的值

`[vars]` 定义不导出到子进程、只在 Tera 模板里可读的变量（与 `[env]` 区别明确）：

```toml
[vars]
service = "api"
tag = "{{ vars.service }}-v1"     # 模板里用 {{ vars.xxx }}
```

也支持在 `[vars]` 里写 `prompt`，在 `mise bootstrap --prompt-vars` 时交互询问。

## `[settings]` 与 `.miserc.toml`

- **`[settings]`**：调整 mise 自身行为（如 `auto_install`、`disable_backends`、`task.monorepo_depth`、`shims_dir`、`experimental`、`no_hooks` 等）。可用 `mise settings` / `mise settings set` 管理；未信任的项目配置里的 `[settings]` 会被忽略，防止仓库在你信任前改镜像、构建命令。
- **`.miserc.toml`**：只放「决定加载哪些配置文件」的早期设置（如 `env`、`ignored_config_paths`、覆盖文件名），**永远不需要信任**；mise 从当前目录向上查找。项目级 `.miserc.toml` 只能**追加**环境而不能删改全局/系统选定的环境，模板中也不能读环境变量（只允许 `if` 与少量函数）。

## 写操作的目标文件

`mise use`、`mise set`、`mise unset` 等写操作会：优先写入**最近的、已存在配置文件的目录**；同目录同时有 `mise.toml` 和 `mise.local.toml` 时写 `mise.toml`；用 `--global` 写全局配置、`--path` 指定文件、`-E <env>` 写环境文件。写操作**不会自动信任**其他需要信任的文件：写入只信任被写的那一个文件。

## `config root` 是什么

**config root** 是「拥有配置文件的那个目录」：

- 对 `projects/frontend/mise.toml` 和 `projects/frontend/.mise/config.toml`，config root 都是 `projects/frontend`；
- 相对路径（`_.file`、`_.path`、dotfiles 源）、`{{ config_root }}`、任务的默认工作目录都以它为准；
- `conf.d` 里的文件夹片段，其文件夹本身就是 config root。

## 相关概念

- [环境变量](04-environments.md)
- [安全与信任模型](09-security-and-trust.md)
- [任务进阶：并行、缓存与 Monorepo](07-task-advanced.md)
- [配置系统速查](../references/cli-cheatsheet.md)

[^mise-config]: mise.toml reference，<https://mise.jdx.dev/configuration.html>。