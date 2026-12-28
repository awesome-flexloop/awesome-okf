---
type: Example
title: 最小权限只读接入
description: 用默认或精简工具集叠加 read-only 与 exclude-tools，构建适合 CI 与代码审查的只读 MCP 配置
tags: [github-mcp-server, example, read-only, ci, least-privilege]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 最小权限只读接入

## 目标

给 CI 里的代码审查 Agent 一个**能读不能写**的 GitHub 工具面，同时避免把大文件内容大量塞进上下文。

## 本地 stdio 配置

```json
{
  "servers": {
    "github": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "GITHUB_PERSONAL_ACCESS_TOKEN",
        "-e", "GITHUB_TOOLSETS=context,repos,pull_requests",
        "-e", "GITHUB_READ_ONLY=1",
        "-e", "GITHUB_EXCLUDE_TOOLS=get_file_contents",
        "ghcr.io/github/github-mcp-server"
      ],
      "env": { "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github_token}" }
    }
  }
}
```

**生效顺序**：`GITHUB_TOOLSETS` 决定候选工具集；`GITHUB_READ_ONLY=1` 压制所有写工具，即使随后通过 `--tools` 显式点名也不放行 [^F016]；`GITHUB_EXCLUDE_TOOLS` 再移除 `get_file_contents`，优先级高于工具集与显式工具 [^F017]。

## 远程 HTTP 等价配置

```json
{
  "type": "http",
  "url": "https://api.githubcopilot.com/mcp/x/pull_requests/readonly",
  "headers": {
    "X-MCP-Toolsets": "context,repos,pull_requests",
    "X-MCP-Exclude-Tools": "get_file_contents"
  }
}
```

`/x/pull_requests/readonly` 直接把只读约束编码进 URL 路径 [^F024]；`X-MCP-Readonly` 的假值集合为空字符串、`false`、`f`、`no`、`n`、`0`、`off`，其余值一律判真 [^F025]。

## 配套令牌与验证

- 令牌优先使用细粒度 PAT 或 GitHub App 安装令牌，只授予目标仓库的只读权限；经典 PAT 若仅含 `repo` 与 `read:org`，启动时会自动隐藏依赖 `admin:org`、`project`、`notifications` 的工具 [^F029]。
- 只读仓库工具始终可见，匿名读取公开仓库无需 scope；范围探测失败会 fail-open 并打 WARN，需查看日志确认 [^F031] [^F033]。
- 验证方式：向宿主请求 `tools/list`，确认没有 `create_issue`、`create_pull_request`、`create_or_update_file` 等写工具；再调用 `pull_request_read` 检查响应。
- 若还需降低不可信公开仓库内容进入上下文的风险，可追加 `--lockdown-mode`，但须清楚它只是内容过滤而非授权边界 [^F043]。

[^F016]: `README.md`「Read-Only Mode」与 `docs/server-configuration.md`「Read-Only Mode」。
[^F017]: `README.md`「Tool Configuration」与 `docs/server-configuration.md`「Excluding Specific Tools」。
[^F024]: `docs/remote-server.md`「URL Path Parameters」。
[^F025]: `docs/remote-server.md`「Optional Headers」布尔头解析。
[^F029]: `docs/scope-filtering.md`「How It Works」「Example」。
[^F031]: `docs/scope-filtering.md`「Public Repository Access」。
[^F033]: `docs/scope-filtering.md`「Graceful Degradation」。
[^F043]: `README.md`「Lockdown Mode」。
