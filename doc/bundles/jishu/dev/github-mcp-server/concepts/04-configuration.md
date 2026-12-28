---
type: Concept
title: 配置系统与优先级
description: 本地 CLI/环境变量与远程 HTTP 头/URL 路径的逐项对照，以及 read-only、exclude-tools 与 lockdown 的偏序规则
tags: [github-mcp-server, configuration, priority, headers, flags]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 04 配置系统与优先级

## 本地与远程配置面对照

所有配置维度都可组合，但两端入口不同；本地以 Cobra flag + `GITHUB_*` 环境变量为主，远程以 `X-MCP-*` 请求头 + URL 路径为主 [^F017] [^F024] [^F025]。

| 维度 | 本地 Server | 远程 Server |
|---|---|---|
| Toolsets | `--toolsets` / `GITHUB_TOOLSETS` | `X-MCP-Toolsets` 或 `/x/{toolset}` |
| 单个工具 | `--tools` / `GITHUB_TOOLS` | `X-MCP-Tools` |
| 排除工具 | `--exclude-tools` / `GITHUB_EXCLUDE_TOOLS` | `X-MCP-Exclude-Tools` |
| 只读 | `--read-only` / `GITHUB_READ_ONLY` | `X-MCP-Readonly` 或 `/readonly` |
| Lockdown | `--lockdown-mode` / `GITHUB_LOCKDOWN_MODE` | `X-MCP-Lockdown` |
| Insiders | `--insiders` / `GITHUB_INSIDERS` | `X-MCP-Insiders` 或 `/insiders` |
| Feature flags | `--features` / `GITHUB_FEATURES` | `X-MCP-Features` 或 `?features=` |
| 名称/标题 | `GITHUB_MCP_SERVER_NAME` / `GITHUB_MCP_SERVER_TITLE` | 不可用 |

`--toolsets` 与 `--tools` 均通过 `viper.IsSet` 判断是否使用默认值，避免 `GetStringSlice` 对逗号分隔环境变量的解析问题；CLI 参数优先于同名环境变量 [^F017]。`--tools` 与 toolsets 可叠加使用，工具名须精确匹配（如 `get_file_contents` 而非 `getFileContents`），未知名会导致本地服务启动失败 [^F018]。

## 优先级偏序（不是并集）

配置组合遵循三条硬规则，从"最强约束"向"最弱约束"收窄：

1. **只读优先**：`--read-only` / `X-MCP-Readonly` 压制所有写工具，即使 `--tools` 显式点名也不放行 [^F016] [^F020]。
2. **排除优先**：`--exclude-tools` / `X-MCP-Exclude-Tools` 压制 toolsets 与 `--tools` 的所有 inclusion [^F019]。
3. **Lockdown 上界**：HTTP 模式下服务端开启 `--lockdown-mode` 后，`X-MCP-Lockdown` 只能为单次请求**开启**或重复开启，不能把服务端已设定的 lockdown 放松；服务端未开启时，请求头可自行收紧 [^F047]。

布尔头（`X-MCP-Readonly`、`X-MCP-Lockdown`、`X-MCP-Insiders`）的空值、`false`、`f`、`no`、`n`、`0`、`off`（忽略大小写与空白）判为假，其余值判为真 [^F025]。`X-MCP-Features` 与 `?features=` 从不合并：只要请求头存在即以头为准，即使其值为空或全为未知标志 [^F026]。

## 常用配置配方

**最小只读代码审查面**（本地）：

```bash
github-mcp-server stdio \
  --toolsets=context,repos,pull_requests \
  --read-only \
  --exclude-tools=get_file_contents
```

**在默认工具集上追加单个工具**（远程）：

```json
{
  "type": "http",
  "url": "https://api.githubcopilot.com/mcp/",
  "headers": {
    "X-MCP-Toolsets": "repos,issues",
    "X-MCP-Tools": "get_gist",
    "X-MCP-Readonly": "true"
  }
}
```

## 缓存与日志相关开关

`--repo-access-cache-ttl` 默认 5 分钟，控制 lockdown 的仓库权限缓存 TTL；`0s` 可禁用过期 [^F048]。开启 `--lockdown-mode` 时才会构造 `RepoAccessCache` [^F049]。`--log-tool-calls` / `GITHUB_LOG_TOOL_CALLS` 默认关闭，仅记录工具名、耗时与结果，不记录参数、结果、token 或错误消息 [^F072]。工具名覆写可通过二进制同目录的 `github-mcp-server-config.json` 或 `GITHUB_MCP_*` 环境变量完成，并可用 `--export-translations` 导出当前翻译表 [^F007]。

更多组合见 [示例·最小权限只读接入](../examples/read-only-ci-setup.md) 与 [CLI 参数、环境变量与 HTTP 头速查](../references/cli-and-headers-cheatsheet.md)。

[^F007]: `cmd/github-mcp-server/main.go` 与 `README.md`「i18n / Overriding Descriptions」。
[^F016]: `README.md`「Read-Only Mode」「default toolset」；`docs/server-configuration.md`。
[^F017]: `README.md`「Tool Configuration」；`docs/server-configuration.md`「How Configuration Works」。
[^F018]: `README.md`「Specifying Individual Tools」与「Important Notes」工具名精确匹配说明。
[^F019]: `docs/server-configuration.md`「How Configuration Works」排除工具优先级说明。
[^F020]: `README.md`「Important Notes」read-only 优先说明；`docs/server-configuration.md`「How Configuration Works」。
[^F024]: `docs/remote-server.md`「URL Path Parameters」。
[^F025]: `docs/remote-server.md`「Optional Headers」。
[^F026]: `docs/feature-flags.md`「Enabling a flag」。
[^F047]: `README.md`「Lockdown Mode」；`docs/server-configuration.md`「Lockdown Mode」。
[^F048]: `cmd/github-mcp-server/main.go` `--repo-access-cache-ttl` 默认值 5 分钟；`pkg/lockdown/lockdown.go` `WithTTL`。
[^F049]: `internal/ghmcp/server.go` `if cfg.LockdownMode` 构造 `RepoAccessCache`。
[^F072]: `docs/server-configuration.md`「Tool Call Logging」；`docs/streamable-http.md` `--log-tool-calls`。
