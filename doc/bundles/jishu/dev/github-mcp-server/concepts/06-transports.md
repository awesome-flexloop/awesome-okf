---
type: Concept
title: 传输协议与 HTTP 部署
description: stdio 与 Streamable HTTP 传输、Mcp-Param 参数头校验、图标内容哈希缓存、OAuth 元数据发现与 MRTR 请求状态密钥
tags: [github-mcp-server, streamable-http, stdio, oauth, reverse-proxy]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 06 传输协议与 HTTP 部署

## 两种传输

`stdio` 子命令通过标准输入输出交换 JSON-RPC，适合 IDE 与本机 Agent；`http` 子命令启动 Streamable HTTP 服务（默认 8082），适合容器化、反向代理与分布式部署 [^F009] [^F065]。HTTP 路由由 `pkg/http/server.go` 的 `newHTTPRouter` 分组注册 MCP 路由与公开路由（OAuth 处理器、图标路由）[^F065]。

## `Mcp-Param-*` 参数头校验

协议版本 `2026-07-28` 及之后，SDK 在 Streamable HTTP 边界校验 `Mcp-Method`、`Mcp-Name` 与带 schema 注解的 `Mcp-Param-*` 头。工具 schema 将 `owner` 与 `repo` 标注为 `x-mcp-header`：当参数存在且非 null 时，同名头必须存在且与 body 值一致；参数缺席或为 null 时头也必须缺席。头名大小写不敏感，字符串值与 JSON 属性名大小写敏感 [^F066]。

不匹配在进入 MCP 接收中间件与工具处理器之前即可返回 HTTP `400` 与 JSON-RPC 错误码 `-32020`，对 typed 与 untyped 工具同样生效，且不改变对外声明的 schema；旧协议版本不要求也不校验这些头 [^F066]。

## 图标缓存与反向代理

HTTP 模式在免鉴权的 `/icons/` 提供内置 Octicons PNG：内容哈希 URL（如 `/icons/repo-light.<hash>.png`）带 `Cache-Control: public, max-age=31536000, immutable` 与强 `ETag`，支持 `If-None-Match` → `304`；无哈希版本返回 `no-cache`，旧哈希 URL 仍返回当前图片但标 `no-cache`，不会变成长期错误缓存 [^F067]。前置 CDN/API 网关应原样透传 `Cache-Control`、`ETag`、`Content-Type`，转发 `If-None-Match` 并按 URL 路径缓存，不得为哈希 URL 加 `Authorization` 要求 [^F067]。

`--base-url` 与 `--base-path` 用于反向代理场景构造公开的 OAuth 资源元数据与图标 URL；`--trust-proxy-headers` 仅在完全可信的上游代理下开启以尊重 `X-Forwarded-Host`/`X-Forwarded-Proto`，设置 `--base-url` 时后者不生效 [^F068]。

## OAuth 受保护资源元数据与 GHES 代理

HTTP 服务是 OAuth **受保护资源**而非授权服务器：提供 `/.well-known/oauth-protected-resource`，其中 `resource`、`authorization_servers` 与 `scopes_supported` 可由 `--base-url`、`--base-path`、`--authorization-server` 影响；默认 `delete_repo` 等高风险 scope 不在默认集合，仅在按工具挑战时申请 [^F069]。

GHES 不原生支持 MCP OAuth 所需的 RFC 8414 元数据发现、RFC 7591 动态客户端注册与 PKCE，需另部署 OAuth 代理，并用 `--authorization-server` 声明代理 URL；该参数只改变元数据中宣告的授权服务器，不改变令牌校验或 GitHub API 主机 [^F070]。

## 多轮确认与请求状态密钥

`delete_repository` 与仓库自动化变更工具通过多轮 elicitation 携带客户端持有的请求状态。HTTP 模式要暴露这些工具，必须配置稳定且保密的 32 字节标准 Base64 `GITHUB_MCP_SERVER_MRTR_STATE_KEY`：缺省则不暴露这些变更工具，格式非法则拒绝启动；集群中所有可能承接重试的副本必须使用同一密钥，轮换会使在途确认失效 [^F071]。也可通过导出接口 `github.RequestStateSealer` 与 `github.RequestStateSealerProvider` 注入自定义封装器 [^F071]。

完整部署步骤见 [示例·自托管 Streamable HTTP](../examples/self-hosted-http.md)。

[^F009]: `cmd/github-mcp-server/main.go` `http` 子命令与 `--port` 默认值。
[^F065]: `docs/streamable-http.md`；`pkg/http/server.go` `newHTTPRouter`。
[^F066]: `docs/streamable-http.md`「MCP parameter headers」。
[^F067]: `docs/streamable-http.md` 图标 URL、ETag、CDN 透传段。
[^F068]: `docs/streamable-http.md`「Behind a Trusted Proxy (advanced)」与 `--base-url` 段。
[^F069]: `docs/streamable-http.md`「With OAuth Metadata Discovery」。
[^F070]: `docs/streamable-http.md`「With an OAuth Proxy (GHES / non-standard authorization server)」。
[^F071]: `docs/streamable-http.md`「Multi-round-trip mutations and request-state encryption」。
