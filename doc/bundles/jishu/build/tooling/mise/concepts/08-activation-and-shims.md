---
type: Concept
title: 激活、垫片与 Shell 集成
description: mise 注入工具与环境的三种通道——activate + hook-env、shims、exec/run/shell，各自的取舍、常用配置与 IDE/CI 用法
tags: [mise, activate, shims, hook-env, shell, PATH, IDE, CI]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-shell
    resource: https://mise.jdx.dev/shell-setup.html
    title: "Shell setup"
  - id: mise-shims
    resource: https://mise.jdx.dev/dev-tools/shims.html
    title: "Shims"
---

# 激活、垫片与 Shell 集成

mise 管理的是「某个目录下应该用哪个版本的 node/python」——这句话要在**每次调用命令时**成立，就得有把选择题变成 `PATH`/可执行文件的一层机制。mise 提供三条通道，各有适用场景 [^mise-shims]。

```mermaid
flowchart TB
    Q["在目录 A 运行 node"] --> C{"走哪条通道？"}
    C -->|交互 shell + activate| A1["提示符前 hook-env 改写 PATH<br/>直接执行 installs/node/24.x/bin/node"]
    C -->|shim 在 PATH 上| S1["shims/node 转发器<br/>按当前目录解析版本再 exec"]
    C -->|显式命令| E1["mise exec -- node …<br/>mise run 内执行"]
    C -->|无 shim 无 activate| X["系统 node（版本不受控）"]
```

## 通道一：`mise activate`（交互式 shell 首选）

```sh
# bash
eval "$(~/.local/bin/mise activate bash)"
# zsh
eval "$(~/.local/bin/mise activate zsh)"
# fish
~/.local/bin/mise activate fish | source
# PowerShell（详见 Shell setup 页）
```

激活后：

- **不需要 shims**：每次提示符出现前 mise 执行 `mise hook-env`，把当前目录对应工具的 bin 目录放到 `PATH` 最前，并注入 `[env]`；
- 切换目录 / 修改 `mise.toml` 后，下一次提示符自动刷新；`node --version` 直接命中所选版本；
- `mise env` 打印同一套解析结果（`--json`、`--dotenv` 可换格式）；
- Windows 原生命令行没有 Unix 式 prompt hook，官方为 PowerShell / VS Code 等提供相应方案，见 [Shell setup](https://mise.jdx.dev/shell-setup.html)。

优点：**最快**（命令直接执行，不经过中间转发）；缺点：只对交互 shell 生效——脚本、编辑器子进程、CI、AI Agent 的非交互 shell 不会自动获得。

## 通道二：Shims（垫片）

shim 是 mise 生成的一批轻量转发可执行文件，放在 `~/.local/share/mise/shims/`（可改 `shims_dir`，该设置只允许写在全局配置里）：

```sh
mise reshim           # 重建 shims
```

把它加到 `PATH`（编辑器、IDE、非交互 shell、Codex 的登录 shell 等）：

```sh
export PATH="$HOME/.local/share/mise/shims:$PATH"
```

工作方式：**每次调用** shim 时，它按当前工作目录读取配置、解析该工具的版本，再把调用转发给真正安装的可执行文件。

| 优点 | 代价 |
|---|---|
| 对任何程序都有效（编辑器、IDE、脚本、非交互 shell） | 每次调用多一次解析开销 |
| 可执行文件路径稳定（`mise which node` 显示真实路径） | 只给「被调用的工具及其子进程」注入 `[env]`；shell 里 `echo $FOO` 看不到 |
| 对未安装/未选中的工具会报错提示 | 当前目录配置没选该工具时报 `No version is set for shim` |
| 支持「懒工具」`lazy = true`：首次使用时才安装 | 目录的 `PATH` 顺序不直观，排错要 `mise doctor` |

> **不要把 asdf 与 mise 的 shim 目录/数据目录混用**。mise 可以 `mise reshim` 发布 shim 到共享目录（如 `~/.local/bin`），但它只替换/删除自己识别的条目。

### 未信任配置下的 shim

shim 无法弹出信任提示：默认**失败**（提示去 `mise trust`）；若设置 `shims.untrusted_config = "skip"`，则发出警告、跳过未信任配置并继续运行该工具。激活路径则会跳过未信任配置并警告，普通模式仍是「cmd 无终端时失败」。

## 通道三：显式命令（脚本/CI/任务）

```sh
mise exec node@24 -- node --version   # 临时用指定版本
mise exec -- npm test                 # 用当前目录配置跑命令
mise en                               # 新开一个带当前环境变量的 shell（不随 cd 更新）
mise run <task>                       # 任务自带工具与环境
mise x -- <cmd>                       # exec 的短别名
```

- 脚本与 CI 推荐方式：**不依赖 shell 激活**，用 `mise exec --` 或 `mise run`；
- `mise x -- node --version` 与 `mise exec -- node --version` 等价；
- CI 里可以用 `jdx/mise-action` 安装并激活（见 [引导与示例](../examples/ci-and-docker.md)）。

## 怎么选：决策表

| 场景 | 推荐通道 | 理由 |
|---|---|---|
| 开发者日常交互终端 | `activate` | 最快、`[env]` 完整生效、随 `cd` 刷新 |
| 编辑器/IDE 里跑 linter、语言服务器 | **shims** 或 [编辑器集成](https://mise.jdx.dev/ide-integration.html) | IDE 不跑你的 `.zshrc` |
| 脚本、CI、cron | `mise exec --` / `mise run` | 显式、可预测、不依赖 shell 状态 |
| AI Coding Agent 的 Bash 工具 | `hook-env` 写入环境文件，或 shims | Agent 的命令通常是非交互 shell（见 [AI Agent 接入](12-ai-agents-and-mcp.md)） |
| 只想试一次不改 shell | `mise exec node@24 -- node -v` | 零侵入 |

> 官方 shims 文档与 agents 文档都点明：**激活与 shims 不必二选一**——交互 shell 用激活，IDE/Agent 用 shims 或 `hook-env`，是常见组合。但若同时启用，注意 `PATH` 顺序：激活的 shell 会把工具 bin 放最前，shims 目录应在靠后位置。

## `mise hook-env`：激活的底层机制

`mise activate` 写入 shell 的是一段在每次提示符前调用 `mise hook-env` 的代码；`hook-env` 只在「目录/配置自上次以来有变化」时输出变更的 `PATH`/环境指令，没变化时输出为空，开销是毫秒级。这使它能直接用于**没有提示符的 AI Agent 命令循环**：

```sh
eval "$(mise hook-env -s bash)"
```

（在 Claude Code 中通过 `$CLAUDE_ENV_FILE` 注入，见 [12 AI Coding Agent](12-ai-agents-and-mcp.md)。）

## 诊断常用命令

```sh
mise doctor              # 体检：安装、激活、PATH、配置、shims
mise which node          # 命令实际指向的可执行文件
mise ls --current        # 当前目录选中的工具及来源配置文件
mise config ls           # 已加载的配置文件（低 → 高优先级）
mise status              # 当前项目声明了什么（工具/任务/环境名/锁文件）
mise reshim              # 重建 shims
```

## 相关概念

- [AI Coding Agent 与 MCP](12-ai-agents-and-mcp.md)
- [配置系统](05-configuration.md)
- [CI 与 Docker 落地](../examples/ci-and-docker.md)

[^mise-shims]: Shims，<https://mise.jdx.dev/dev-tools/shims.html>；Shell setup，<https://mise.jdx.dev/shell-setup.html>。