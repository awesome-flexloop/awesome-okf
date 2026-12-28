---
type: Example
title: 自托管 Streamable HTTP
description: 自托管 HTTP 服务的反向代理、OAuth 元数据发现、图标缓存透传与 MRTR 请求状态密钥配置
tags: [github-mcp-server, example, http, reverse-proxy, oauth, mrtr]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 自托管 Streamable HTTP

## 场景

在容器内或集群中运行 `github-mcp-server http`，经反向代理对外提供 Streamable HTTP，并为 GHES 配置 OAuth 代理。

## 基础启动

```bash
export GITHUB_MCP_SERVER_MRTR_STATE_KEY="$(openssl rand -base64 32 | tr -d '\n')"
github-mcp-server http \
  --port 8082 \
  --scope-challenge \
  --lockdown-mode \
  --base-url https://mcp.example.com \
  --base-path /mcp \
  --log-level warn
```

- `--scope-challenge` 让权限不足请求返回 `403` + `WWW-Authenticate` 头；`--lockdown-mode` 作为服务端内容过滤上限，请求头无法关闭 [^F034] [^F047]。
- `GITHUB_MCP_SERVER_MRTR_STATE_KEY` 是 32 字节标准 Base64 密钥，用于多轮 elicitation 确认状态的客户端持有封装；缺省时 `delete_repository` 等变更工具不暴露，格式非法则启动失败，集群所有副本必须使用同一密钥 [^F071]。
- `--log-level warn` 抑制逐请求会话信息；如需工具级完成信号，另开 `--log-tool-calls`（仅工具名、耗时、结果）[^F072]。

## 反向代理与网关透传

`--base-url` 与 `--base-path` 决定 `/.well-known/oauth-protected-resource` 中宣告的 `resource` 与图标 URL；仅当上游代理完全可信时才可用 `--trust-proxy-headers` 尊重 `X-Forwarded-Host`/`X-Forwarded-Proto`，设置 `--base-url` 时该选项不生效 [^F068] [^F069]。

图标路由 `/icons/` 免鉴权：哈希 URL 带一年 `immutable` 与强 ETag，网关必须原样透传 `Cache-Control`、`ETag`、`Content-Type`，转发 `If-None-Match` 并返回源站 `304`，按 URL 路径缓存，不添加 `Authorization` 要求、不缩短哈希 URL 的缓存寿命 [^F067]。`X-MCP-Features` 参与响应 vary，以确保不同特性集不复用缓存响应 [^F026]。

## GHES 的 OAuth 代理

GHES 不原生支持 MCP OAuth 所需的 RFC 8414 元数据发现、RFC 7591 动态注册与 PKCE，需另部署实现 MCP OAuth 规范的代理，并在本服务声明其 URL [^F070]：

```bash
github-mcp-server http \
  --gh-host https://github.example.com \
  --base-url https://mcp.example.com \
  --authorization-server https://mcp.example.com/oauth-proxy
```

`--authorization-server` 只改变保护资源元数据中宣告的授权服务器，不改变令牌校验逻辑或 GitHub API 主机 [^F070]。

## 客户端接入与协议校验

```json
{
  "type": "http",
  "url": "https://mcp.example.com/mcp",
  "headers": {
    "Authorization": "Bearer <PAT_OR_OAUTH_TOKEN>",
    "X-MCP-Toolsets": "context,repos,issues",
    "X-MCP-Readonly": "true"
  }
}
```

若客户端使用 `2026-07-28` 及之后协议，还需按工具 schema 的 `x-mcp-header` 注解发送 `Mcp-Method`、`Mcp-Name` 与 `Mcp-Param-*` 头；缺失或与 body 不一致会在进入工具处理器前返回 `400` + JSON-RPC `-32020` [^F066]。

[^F026]: `docs/feature-flags.md`「Enabling a flag」缓存与头优先级段。
[^F034]: `docs/scope-filtering.md`「OAuth Scope Challenges (Remote Server)」。
[^F047]: `docs/server-configuration.md`「Lockdown Mode」上界说明。
[^F066]: `docs/streamable-http.md`「MCP parameter headers」。
[^F067]: `docs/streamable-http.md` 图标缓存与 CDN 透传段。
[^F068]: `docs/streamable-http.md`「Behind a Trusted Proxy (advanced)」。
[^F069]: `docs/streamable-http.md`「With OAuth Metadata Discovery」。
[^F070]: `docs/streamable-http.md`「With an OAuth Proxy (GHES / non-standard authorization server)」。
[^F071]: `docs/streamable-http.md`「Multi-round-trip mutations and request-state encryption」。
[^F072]: `docs/server-configuration.md`「Tool Call Logging」。
