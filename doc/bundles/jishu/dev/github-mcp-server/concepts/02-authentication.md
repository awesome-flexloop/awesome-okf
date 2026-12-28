---
type: Concept
title: 认证体系
description: PAT、本地 OAuth PKCE、设备码与 GitHub App 三种本地认证方式的互斥关系、优先级，以及 GHES/ghe.com 差异
tags: [github-mcp-server, authentication, oauth, pat, github-app, gh-es]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 02 认证体系

## 三选一的互斥矩阵

`cmd/github-mcp-server/main.go` 在 `stdio` 启动时强制校验：**PAT、GitHub App 认证、OAuth 登录三者必须且只能选其一** [^F027]。PAT 的优先级最高：设置 `GITHUB_PERSONAL_ACCESS_TOKEN` 即跳过 OAuth [^F028]；同时启用 GitHub App 与 PAT，或同时启用 GitHub App 与 `--oauth-client-id`，都会直接报错 [^F027]。

| 方式 | 适用命令 | 凭据形态 | 适用场景 |
|---|---|---|---|
| Classic / 细粒度 PAT | `stdio`、`http`、远程 | `GITHUB_PERSONAL_ACCESS_TOKEN` 或 `Authorization: Bearer` | 非交互 CI、已有令牌策略 |
| OAuth PKCE 登录 | 仅 `stdio`（本地/容器） | 内置或自带 OAuth 应用；token 仅存内存 | 开发者本机、免管理长期令牌 |
| GitHub App 安装令牌 | 仅 `stdio` | App ID + 安装 ID + RSA PEM 私钥 | 非交互服务、细粒度按仓授权 |

## PAT 与作用域

PAT 分两类：Classic（`ghp_` 前缀）通过 OAuth scopes 授权，细粒度（`github_pat_` 前缀）按仓库与权限授权 [^F029] [^F032]。前者能触发工具集的 scope 过滤，后者不做工具筛选而由 GitHub API 在调用时强制权限 [^F029] [^F032]。令牌安全实践包括最小 scope、按项目分令牌、定期轮换、不提交进版本库、限制配置文件权限 [^F007]。

## 本地 OAuth：授权码 + PKCE

官方发布的二进制与 `ghcr.io` 镜像内嵌注册在 github.com 的 OAuth 应用，因此本机直连 github.com 无需任何 client ID；令牌与轮换后的 refresh token **只保留在内存**，重启需要重新授权 [^F035]。

PKCE 是真正的安全锚点：分布式客户端内嵌的 client secret 并非机密，但 PKCE 把授权码绑定到本次登录尝试，截获 loopback 回调的授权码也无法兑换 [^F035]。授权 URL 按通道优先级呈现：自动打开浏览器 → URL elicitation（链接不进入模型上下文，需客户端支持，如 VS Code 1.101+）→ 首个工具响应附带链接与安全提示 [^F036]。

**Docker 固定端口的两条安全性质**：回调端口需固定为 `8085` 并只发布到 `127.0.0.1:8085:8085`；容器内回调必然监听所有接口，若用 `-p 8085:8085` 会把授权码暴露到网络。若端口被占用，服务器**直接报错退出而非降级到设备码流程**——未拿到的端口可能属于能截获重定向的其他进程 [^F037]。无浏览器与可用回调时，才降级为 GitHub device-code 流程，轮询用户完成授权 [^F038]。

## GitHub App 认证

App 认证用 RSA PEM 私钥签发短期 JWT，换取安装访问令牌并在过期前自动刷新；私钥可用 `--app-private-key-path`（或 `GITHUB_APP_PRIVATE_KEY_PATH`）挂载只读文件，也支持 `GITHUB_APP_PRIVATE_KEY` 环境变量 [^F041]。**没有内联私钥的 CLI flag**，因为命令行参数对其他进程可见 [^F042]。该模式仅支持 `stdio`，`http` 命令的客户端需自带 `Authorization` 令牌 [^F042]。私钥可以为安装授予的所有仓库与权限签发令牌，应严格限制文件权限与安装范围 [^F041]。

## 企业版与数据驻留

`--gh-host` / `GITHUB_HOST` 指向 GitHub Enterprise Server（需带 `https://` 前缀）或 Enterprise Cloud with data residency（`https://<sub>.ghe.com`）；非 HTTPS 主机被拒绝，避免明文发送凭据，仅 loopback 供本地开发例外 [^F040]。内置 OAuth 应用只注册在 github.com，GHES 与 `ghe.com` **必须自带 `--oauth-client-id`** 注册于对应主机，并按需配置回调 URL（`http://localhost/callback` 或 Docker 固定端口 `http://localhost:8085/callback`）[^F039]。自建源码需通过 `-ldflags` 注入 `internal/buildinfo.OAuthClientID` 与 `OAuthClientSecret` 才能内嵌凭据 [^F039]。

具体操作步骤见 [示例·Docker OAuth 与企业版接入](../examples/docker-oauth-and-enterprise.md)。

[^F007]: `README.md`「Token Security Best Practices」。
[^F027]: `cmd/github-mcp-server/main.go` `stdioCmd.RunE` 认证互斥校验；`docs/github-app-auth.md`。
[^F028]: `docs/oauth-login.md`「Configuration reference」；`README.md`「Prerequisites」。
[^F029]: `docs/scope-filtering.md`「How It Works」「Classic vs Fine-Grained PATs」。
[^F032]: `docs/scope-filtering.md`「PAT vs OAuth Authentication」「Fine-grained PATs」「GitHub App and Server-to-Server Tokens」。
[^F035]: `docs/oauth-login.md`「How it works」。
[^F036]: `docs/oauth-login.md` 授权 URL 三通道优先级。
[^F037]: `docs/oauth-login.md`「Running in Docker」两条安全性质。
[^F038]: `docs/oauth-login.md`「Headless and device-code fallback」。
[^F039]: `docs/oauth-login.md`「Bring your own app」「GitHub Enterprise Server and ghe.com」「Building from source with baked-in credentials」。
[^F040]: `README.md`「GitHub Enterprise Server and Enterprise Cloud with data residency」。
[^F041]: `docs/github-app-auth.md`「Configuration」「Usage」与警告块。
[^F042]: `docs/github-app-auth.md` 开头与私钥说明。
