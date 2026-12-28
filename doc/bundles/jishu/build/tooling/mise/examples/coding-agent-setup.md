---
type: Example
title: AI Coding Agent 接入示例
description: 让 Claude Code、Codex 与 MCP 客户端正确使用项目 mise 环境的落地配置——SessionStart hook、shims、mise mcp、MISE_SAFE、AGENTS.md 约束与沙箱预配链
tags: [mise, example, ai-agent, claude-code, codex, mcp, hooks, sandbox]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# AI Coding Agent 接入示例

覆盖概念：[AI Coding Agent 与 MCP](../concepts/12-ai-agents-and-mcp.md) · [安全与信任模型](../concepts/09-security-and-trust.md) · [激活、垫片与 Shell 集成](../concepts/08-activation-and-shims.md)

## 目标

Agent 在项目里执行 `npm test`、`pytest`、`cargo build` 时，拿到的是 `mise.toml` 声明的工具版本与 `[env]`——而不是它自己找到的系统版本，也不需要它额外装 nvm/poetry/`.envrc`。

```mermaid
flowchart TB
    U["用户：帮我跑测试"] --> A["Agent Bash 工具<br/>非交互 shell"]
    A --> H["每条命令前：eval \"$(mise hook-env -s bash)\"<br/>(Claude Code: SessionStart 写入 CLAUDE_ENV_FILE)"]
    H --> R["读当前目录的 mise.toml<br/>注入 PATH + [env]"]
    R --> C["npm test → node 24.x"]
    A --> M["或 MCP：mise --cd proj mcp<br/>run_task / install_tool / resources"]
```

## 1) 项目的 `AGENTS.md` / `CLAUDE.md` 加一句

```markdown
This project uses mise for its tools, environment variables and tasks.
Run `mise status` before adding a version manager, an .envrc, or a Makefile target.
```

或者用内置 Skill 自动写入：

```sh
mise skills sync --global        # 把 mise 内置 skill 链接到 ~/.agents/skills 或 ~/.claude/skills
mise skills sync --agents-md     # 在 AGENTS.md / CLAUDE.md 末尾追加上述提示
```

## 2) Claude Code：SessionStart hook（推荐）

`.claude/settings.json`（项目级）或 `~/.claude/settings.json`（用户级）：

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

- 每条 Bash 命令开始前 `hook-env` 刷新一次；Agent `cd` 到子项目后下一条命令即生效。
- 若 Agent 的 shell 里找不到 `mise`，把 hook 命令改为绝对路径：`eval "$(~/.local/bin/mise hook-env -s bash)"`。
- 同一命令内 `cd sub && node -v` 用父目录的 node（刷新只在命令开头发生）。

## 3) Codex 及其他走登录 shell 的 Agent：shims

```sh
# ~/.bashrc / ~/.zshrc（登录 profile）
export PATH="$HOME/.local/share/mise/shims:$PATH"
```

```sh
# 项目里先装好工具
mise install
```

限制（官方文档明确说明）：shim 只给**被调用的工具及其子进程**注入 `[env]`，shell 里 `echo $FOO` 看不到；当前目录没选某工具时报 `No version is set for shim`。文档也说明 Codex 路径「未像 Claude Code hook 那样经过同等测试」。

## 4) MCP：`mise mcp`

给支持 MCP 的客户端（Claude Code、Cursor 等）添加：

```json
{
  "mcpServers": {
    "mise": {
      "command": "/absolute/path/to/mise",
      "args": ["--cd", "/absolute/path/to/project", "mcp"],
      "env": { "MISE_SAFE": "1" }
    }
  }
}
```

或在 Claude Code CLI 里：

```sh
claude mcp add mise -- mise --cd /abs/path/to/project mcp
```

能力与安全要点：

| 能力 | 说明 |
|---|---|
| Resources：`mise://tools`、`mise://tasks`、`mise://env`、`mise://config` | 只读 JSON；`mise://env` 可能含 secret，别对未审项目开放 |
| Tool：`list_commands` | 列出 mise 命令与帮助、副作用，不执行任何东西 |
| Tool：`run_task` | 带依赖与环境跑任务，返回完整输出（不流式、无 stdin） |
| Tool：`install_tool` | 安装工具；不接受 `tool[option=value]` 写法 |

- **未信任项目**：资源读取失败、`run_task`/`install_tool` 拒绝执行（它们不会替你 `mise trust`）→ 先人工审阅再 `mise trust`；
- **`MISE_SAFE=1`**：让 MCP 能安全地列出未信任项目的工具/任务/配置，而 `mise://env` 不返回项目值、`run_task` 失败；
- 服务器启动时读一次配置并缓存，改 `mise.toml` 后需重启；`run_task` 每次新起 `mise run`，总是最新文件。

## 5) 防止 Agent 改写配置后仍被自动信任

默认信任绑定**路径**而非内容：Agent 在工作区改 `mise.toml` 后，下次 `cd` 进这个项目仍会被信任并执行新 hooks/env。建议在运行 Agent 的项目（或全局）开启：

```toml
# mise.toml 或 ~/.config/mise/config.toml
[settings]
paranoid = ["config"]     # 配置内容变化后需重新批准（.miserc.toml 除外）
```

## 6) 沙箱/容器预配链

给 Agent 的隔离环境准备依赖（已审阅的 checkout + 覆盖该平台的 `mise.lock`）：

```sh
mise install --locked --include-lazy &&
mise doctor --json &&
mise doctor project --json
```

monorepo 从根执行：

```sh
mise install --locked --include-lazy &&
mise install --locked --include-lazy --monorepo &&
mise doctor --json &&
mise doctor project --json
```

- 链式执行：前一步失败会中止，不会被后面的成功掩盖；
- 优先干净沙箱或全新安装目录，而不是 `mise install --force`；
- 不要用自动 `mise prune` 修共享 store；先 `mise ls --prunable --json` 看清单。

## 7) 给 Agent 的最小 `mise.toml` 检查清单

- [ ] `[tools]` 声明了运行与测试所需的全部工具（含任务专属 `tools`）
- [ ] 任务的 `run` 不依赖交互式 shell 才有的状态
- [ ] `[env]` 中不含明文 secret（用 `.env` + `_.file` 或 secrets 机制）
- [ ] `mise.lock` 已提交，CI 用 `--locked`
- [ ] 开了 `paranoid = ["config"]`（若 Agent 有写权限）
- [ ] Agent 的 `AGENTS.md` 不再建议装 nvm/poetry 或写 `.envrc`

## 相关示例

- [多语言项目一键环境](polyglot-project.md)
- [CI 与 Docker 落地](ci-and-docker.md)