---
type: Concept
title: AI Coding Agent 与 MCP
description: 让 AI Coding Agent（Claude Code、Codex 等）正确获得 mise 的工具与环境——hook-env 注入、shims、mise status、内置 Skill、mise mcp 的 resources/tools 与安全约束、沙箱预配链
tags: [mise, ai-agent, claude-code, codex, mcp, skills, agent]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-agents
    resource: https://mise.jdx.dev/agents.html
    title: "Coding agents"
  - id: mise-mcp
    resource: https://mise.jdx.dev/mcp.html
    title: "AI assistants (MCP)"
  - id: mise-status
    resource: https://mise.jdx.dev/cli/status.html
    title: "mise status"
---

# AI Coding Agent 与 MCP

AI Coding Agent（Claude Code、Codex 等）通常在**非交互 shell** 中执行命令——`.zshrc`/`.bashrc` 里的 `mise activate` 不会运行。结果是：Agent 拿不到项目的工具版本和 `[env]`，于是「自己再装一个版本管理器」「手写 `.envrc`」「加一个 Makefile 目标」。mise 官方文档给出的答案是：**不需要专门的 Agent 激活机制，现有零件够用** [^mise-agents]。

> 官方对 Agent 的提示词只有一句：
> `This project uses mise for its tools, environment variables and tasks. Run mise status before adding a version manager, an .envrc, or a Makefile target.`

## 三条接入路径

```mermaid
flowchart TB
    A["AI Agent 执行命令"] --> B{"Agent 类型"}
    B -->|Claude Code| C["SessionStart hook 写 $CLAUDE_ENV_FILE<br/>每条 Bash 命令前 eval \"$(mise hook-env -s bash)\""]
    B -->|Codex 等走登录 shell| D["登录 profile 加 shims 到 PATH"]
    B -->|支持 MCP 的客户端| E["mise --cd <project> mcp<br/>读 resources / 调 run_task、install_tool"]
    B -->|其他 Agent| F["每次命令前 source hook-env 输出<br/>或退化为 shims"]
```

### 1) Claude Code：`hook-env` 注入（推荐）

Claude Code 在每条 Bash 命令前会 source `$CLAUDE_ENV_FILE`；只有 `SessionStart`、`Setup`、`CwdChanged`、`FileChanged` 钩子能写它。在 `~/.claude/settings.json` 或项目 `.claude/settings.json` 加：

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "[ -n \"$CLAUDE_ENV_FILE\" ] && echo 'eval \"$(mise hook-env -s bash)\"' >> \"$CLAUDE_ENV_FILE\"; true"
          }
        ]
      }
    ]
  }
}
```

原理：一行 `eval "$(mise hook-env -s bash)"` 在**每条命令前**运行，跟随 Agent 当前所在目录——Agent `cd subproject` 后下一条命令就有了该项目的工具和环境，离开则移除。注意：

- 同一条命令里 `cd subproject && node --version` 仍用父项目的 node（刷新只在命令开始时发生一次）；
- 没有变化时 `hook-env` 不输出，开销是毫秒级；
- 如果 Agent 的 shell 找不到 `mise`（如 `~/.local/bin` 不在其 `PATH`），在 hook 里写绝对路径：`eval "$(~/.local/bin/mise hook-env -s bash)"`；
- 想要「整个会话固定环境」，可在会话开始时写入一次 `mise env -s bash >> "$CLAUDE_ENV_FILE"`（不跟随 `cd`）。

### 2) Codex 等：shims 放登录 profile

Codex 默认通过登录 shell 跑命令，所以把 shims 目录加进登录 profile，并在项目里 `mise install`：

```sh
export PATH="$HOME/.local/share/mise/shims:$PATH"
```

文档明确说明 shims 方案**弱于** Claude Code hook：它只给被调用的工具及其子进程注入 `[env]`，shell 里 `echo "$FOO"` 看不到；当前目录没选某工具时报 `No version is set for shim`。文档也注明 Codex 路径「未像 Claude Code hook 那样经过同等测试」。

### 3) 其它 Agent

- 能在每条命令前 source 一个文件的 Agent：复用 Claude Code 的「写一行到环境文件」模式；
- 只在会话开始跑一次的：只能给会话起始目录的固定环境，`cd` 不跟随；
- 都不支持：退化为登录 profile + shims。

## `mise status`：给 Agent 的安全入口

```sh
mise status
mise status --json
```

它展示当前项目声明了什么：活跃配置（低→高优先级）、工具（哪个版本、是否缺失、有多少来自全局配置）、任务名与描述、环境变量**名**（绝不打码前值）、加载的 `.env` 文件、锁文件、下一步建议。关键特性：

- **从不打印环境变量值**；
- **未信任配置只列出、不加载、不询问**——可以安全地在没审过的 checkout 里运行；
- 版本只从已安装与缓存解析，不联网。

## 内置 Skill 与 Markdown 文档

mise 二进制里编译了一份针对**当前版本**的 Agent Skill `mise`，以及整套官方文档的 Markdown 副本：

```sh
mise skills ls                    # 查看内置 skill
mise skills sync --global         # 链接到 ~/.agents/skills（或 ~/.claude/skills）
mise skills sync --dir .agents/skills   # 只装进某个项目
mise skills sync --agents-md      # 在 AGENTS.md / CLAUDE.md 末尾加一句「用 mise status」提示
```

在线镜像：每个页面把 `.html` 换成 `.md` 即可（如 `https://mise.jdx.dev/configuration.md`）；`https://mise.jdx.dev/llms.txt` 列出全部页面与一句话说明；`llms-full.txt` 是全部页面合集（约 4 MB）。

## `mise mcp`：Model Context Protocol 服务器

```sh
mise mcp                     # 以当前目录为项目
mise --cd /abs/path mcp      # 指定项目目录
```

客户端配置示例（如 Claude Code：`claude mcp add mise -- mise --cd /abs/path/to/project mcp`）：

```json
{
  "mcpServers": {
    "mise": {
      "command": "/absolute/path/to/mise",
      "args": ["--cd", "/absolute/path/to/project", "mcp"]
    }
  }
}
```

它通过 stdio 通信，**不监听端口**。

### Resources（JSON 文本）

| URI | 内容 |
|---|---|
| `mise://tools` | 活跃工具版本、请求版本、安装路径、是否已装、来自哪个配置文件 |
| `mise://tools?include_inactive=true` | 再加上其它已安装版本 |
| `mise://tasks` | 任务定义（含 monorepo 子项目任务）：命令、描述、依赖、源文件、选项；`env` 字段是未求值的原始指令 |
| `mise://env` | 解析后的环境变量名与**值**（可能含 secret，需谨慎） |
| `mise://config` | 活跃配置文件路径与项目根（不含 settings） |

### Tools

| 工具 | 参数 | 作用 |
|---|---|---|
| `list_commands` | `include_hidden`（默认 false） | 列出 mise 命令与帮助、声明的副作用（`read`/`write`/`destructive`）；不执行任何东西 |
| `run_task` | `task`、`args[]` | 带依赖与环境运行任务，返回完整输出（不流式、无 stdin；`task.timeout` 限制时长） |
| `install_tool` | `tool`、`version` | 安装工具（如 `mise install`）；不接受带选项的 `tool[option=value]` |

### 安全约束（务必知道）

- 读取 `mise://env` 会求值项目环境配置并返回值，**可能包含 secret**；资源读取可触发模板与 env 指令，所以**读也不是沙箱**。
- 资源读取遵守信任规则，但**服务器无法展示信任提示**：未信任项目的读取会失败（`Failed to load config`），直到你先 `mise trust`。
- `run_task` / `install_tool` **不会替你信任项目**（与终端里的 `mise run`/`mise install` 不同）：未信任就拒绝并列出要执行的 `mise trust` 命令；它启动的 `mise` 自身也不信任任何配置。
- 想让助手检查未信任项目：在服务器配置里加 `"env": { "MISE_SAFE": "1" }`——安全模式下 `mise://env` 不返回项目值、`run_task` 失败，但其它资源仍能列工具/任务/配置。
- 服务器加载项目配置一次并缓存到退出；改了 `mise.toml` 要重启服务器（`run_task` 每次新起 `mise run`，总用最新文件）。

## 沙箱预配链

给 Agent 的隔离环境准备依赖时，官方建议对**已审阅的 checkout + 覆盖该平台的锁文件**依次运行（链式，前一步失败后续不会掩盖失败）：

```sh
# 普通项目
mise install --locked --include-lazy &&
mise doctor --json &&
mise doctor project --json

# 配置了 monorepo 的项目（从 monorepo 根）
mise install --locked --include-lazy &&
mise install --locked --include-lazy --monorepo &&
mise doctor --json &&
mise doctor project --json
```

- `--locked` 校验的是下载，不是安装目录里已存在文件；需要更严可加 `--include-task-tools`（但任务专属工具可能没有锁条目）。
- `mise doctor --json` 报告 mise 诊断（含缺失安装）；`mise doctor project --json` 运行项目自己声明的检查（这些检查跑项目代码，不受 mise 沙箱保护）。
- 优先用干净的沙箱或全新的私有安装目录，而不是 `mise install --force`；别用自动 `mise prune` 修复共享 store（`mise ls --prunable --json` 基于已跟踪配置与运行进程判断）。

## 工作树（git worktree）

Agent 常在 `.claude/worktrees/<name>` 这样的 worktree 里工作：

- `hook-env` 一行无需按 worktree 改动——它读命令所在目录的配置；
- shims 更容易踩坑：worktree 有自己的配置，目录没选某工具就会 `No version is set for shim`；
- 已安装工具在 mise 的 data 目录，不在 worktree 里，新建 worktree 不需要重装。

## 相关概念

- [安全与信任模型](09-security-and-trust.md)
- [激活、垫片与 Shell 集成](08-activation-and-shims.md)
- [AI Coding Agent 接入示例](../examples/coding-agent-setup.md)

[^mise-agents]: Coding agents，<https://mise.jdx.dev/agents.html>。
[^mise-mcp]: AI assistants (MCP)，<https://mise.jdx.dev/mcp.html>。