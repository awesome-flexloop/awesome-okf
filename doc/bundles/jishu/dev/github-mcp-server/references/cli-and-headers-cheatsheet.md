---
type: Reference
title: CLI 参数、环境变量与 HTTP 头速查
description: GitHub MCP Server 本地 flag/环境变量与远程 X-MCP-* 请求头、URL 路径的逐项对照
tags: [github-mcp-server, cheatsheet, cli, headers, environment]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# CLI 参数、环境变量与 HTTP 头速查

## 全局配置对照

| 维度 | 本地 flag | 本地环境变量 | 远程头 / URL |
|---|---|---|---|
| 工具集 | `--toolsets` | `GITHUB_TOOLSETS` | `X-MCP-Toolsets` / `/x/{toolset}` |
| 单个工具 | `--tools` | `GITHUB_TOOLS` | `X-MCP-Tools` |
| 排除工具 | `--exclude-tools` | `GITHUB_EXCLUDE_TOOLS` | `X-MCP-Exclude-Tools` |
| 只读模式 | `--read-only` | `GITHUB_READ_ONLY` | `X-MCP-Readonly` / `/readonly` |
| Lockdown | `--lockdown-mode` | `GITHUB_LOCKDOWN_MODE` | `X-MCP-Lockdown`（只能收紧） |
| Insiders | `--insiders` | `GITHUB_INSIDERS` | `X-MCP-Insiders` / `/insiders` |
| Feature flags | `--features` | `GITHUB_FEATURES` | `X-MCP-Features` / `?features=` |
| GitHub 主机 | `--gh-host` | `GITHUB_HOST` | 由托管端点决定 |
| 内容窗口 | `--content-window-size`（默认 5000） | `GITHUB_CONTENT_WINDOW_SIZE` | — |
| 权限缓存 TTL | `--repo-access-cache-ttl`（默认 5m） | `GITHUB_REPO_ACCESS_CACHE_TTL` | — |
| 工具调用日志 | `--log-tool-calls` | `GITHUB_LOG_TOOL_CALLS` | 服务端所有者配置 |
| 完整命令日志 | `--enable-command-logging` | `GITHUB_ENABLE_COMMAND_LOGGING` | — |
| 导出翻译 | `--export-translations` | `GITHUB_EXPORT_TRANSLATIONS` | — |

## stdio 专属认证参数

| flag | 环境变量 | 说明 |
|---|---|---|
| `--oauth-client-id` | `GITHUB_OAUTH_CLIENT_ID` | 启用本地 OAuth 登录；github.com 官方构建有内置值 |
| `--oauth-client-secret` | `GITHUB_OAUTH_CLIENT_SECRET` | 分布式客户端公开、非机密凭据 |
| `--oauth-scopes` | `GITHUB_OAUTH_SCOPES` | 逗号分隔 scope，同时过滤工具清单 |
| `--oauth-callback-port` | `GITHUB_OAUTH_CALLBACK_PORT` | 固定本地回调端口（Docker 用 8085） |
| `--app-id` | `GITHUB_APP_ID` | GitHub App ID 或 client ID |
| `--app-installation-id` | `GITHUB_APP_INSTALLATION_ID` | 安装 ID |
| `--app-private-key-path` | `GITHUB_APP_PRIVATE_KEY_PATH` | 私钥 PEM 路径（推荐） |
| _(无 flag)_ | `GITHUB_APP_PRIVATE_KEY` | 内联 PEM，支持字面 `\n` 转义 |

静态令牌环境变量为 `GITHUB_PERSONAL_ACCESS_TOKEN`，优先级高于 OAuth，且与 GitHub App 认证互斥。

## http 专属参数

| flag | 环境变量 | 说明 |
|---|---|---|
| `--port`（默认 8082） | `GITHUB_PORT` | HTTP 监听端口 |
| `--listen-host` | `GITHUB_LISTEN_HOST` | 绑定主机，空为所有接口 |
| `--base-url` | `GITHUB_BASE_URL` | 公开访问 URL，用于 OAuth 元数据与图标 |
| `--base-path` | `GITHUB_BASE_PATH` | 反向代理暴露的路径前缀 |
| `--authorization-server` | `GITHUB_AUTHORIZATION_SERVER` | 覆盖 OAuth 授权服务器元数据 URL |
| `--scope-challenge` | `GITHUB_SCOPE_CHALLENGE` | 启用 OAuth scope 挑战 |
| `--trust-proxy-headers` | `GITHUB_TRUST_PROXY_HEADERS` | 信任 `X-Forwarded-Host`/`Proto` |
| `--log-level` | `GITHUB_LOG_LEVEL` | `debug`/`info`/`warn`/`error` |
| _(无 flag)_ | `GITHUB_MCP_SERVER_MRTR_STATE_KEY` | 32 字节 Base64 多轮确认状态密钥 |

## 名称与描述覆写

在二进制同目录放 `github-mcp-server-config.json`，或设置 `GITHUB_MCP_` 前缀环境变量：

| JSON Key | 环境变量 | 默认值 |
|---|---|---|
| `SERVER_NAME` | `GITHUB_MCP_SERVER_NAME` | `github-mcp-server` |
| `SERVER_TITLE` | `GITHUB_MCP_SERVER_TITLE` | `GitHub MCP Server` |
| `TOOL_*_DESCRIPTION` | `GITHUB_MCP_TOOL_*_DESCRIPTION` | 上游工具描述 |

`--export-translations` 导出当前翻译表并保留已有覆写，同时补齐二进制新增的键。

## 优先级速记

`read-only` > `exclude-tools` > `toolsets` + `tools` 并集；HTTP `lockdown` 是只能收紧的上界；`X-MCP-Features` 头存在时与 `?features=` 不合并；CLI 参数优先于环境变量；静态 PAT 优先于 OAuth；PAT/OAuth/App 三者互斥。

## 相关

- [04 配置系统与优先级](../concepts/04-configuration.md)
- [06 传输协议与 HTTP 部署](../concepts/06-transports.md)
- [事实台账与核验边界](facts-and-verification.md)
