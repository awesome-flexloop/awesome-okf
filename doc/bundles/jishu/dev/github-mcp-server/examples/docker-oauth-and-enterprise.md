---
type: Example
title: Docker OAuth 与企业版接入
description: Docker 固定 8085 回调端口的安全约束，以及 GHES/ghe.com 自带 OAuth 应用与 HTTPS 主机配置
tags: [github-mcp-server, example, docker, oauth, ghes, ghe-com]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# Docker OAuth 与企业版接入

## 场景一：Docker 内免创建 PAT 登录 github.com

官方镜像内嵌注册在 github.com 的 OAuth 应用；因容器无法打开宿主浏览器，授权 URL 通过 URL elicitation 或首个工具响应呈现，浏览器完成后回调进容器 [^F035] [^F037]。

```bash
docker run -i --rm \
  -p 127.0.0.1:8085:8085 \
  -e GITHUB_OAUTH_CALLBACK_PORT=8085 \
  ghcr.io/github/github-mcp-server
```

**两条不可违反的约束**：
1. 只发布到 `127.0.0.1:8085:8085`，不要用 `-p 8085:8085`——容器内回调必须监听所有接口，全网卡发布会把授权码暴露给局域网 [^F037]。
2. 端口被占用会直接报错退出而非回退设备码流程；被占端口可能属于能截获重定向的其他进程，应释放端口或改设 `--oauth-callback-port` 并同步注册自建应用的回调 URL [^F037]。

令牌与轮换 refresh token 只保存在内存，重启 stdio 服务需重新授权；若设置了 `GITHUB_PERSONAL_ACCESS_TOKEN`，则直接跳过 OAuth [^F035] [^F028]。

## 场景二：GitHub Enterprise Server / ghe.com

内置 OAuth 应用只在 github.com 注册，自定义主机必须自带已注册的应用并传 `--oauth-client-id` [^F039]。主机以 `https://` 开头（GHES）或 `https://YOURSUBDOMAIN.ghe.com`（数据驻留），非 HTTPS 主机被拒绝，仅 loopback 例外 [^F040]。

```bash
github-mcp-server stdio \
  --gh-host https://github.example.com \
  --oauth-client-id <YOUR_CLIENT_ID>
```

自建 OAuth App 的回调 URL：原生随机端口注册 `http://localhost/callback` 即可（GitHub 对 loopback 不要求端口匹配）；Docker 固定端口则须精确匹配 `http://localhost:8085/callback` [^F039]。自建 GitHub App 若需无浏览器回退，应在应用设置中启用 Device Flow [^F039]。

## 场景三：非交互 CI 的 GitHub App 认证

```bash
docker run -i --rm \
  -v /secrets/github-app.pem:/secrets/github-app.pem:ro \
  -e GITHUB_APP_ID=123456 \
  -e GITHUB_APP_INSTALLATION_ID=7891011 \
  -e GITHUB_APP_PRIVATE_KEY_PATH=/secrets/github-app.pem \
  -e GITHUB_HOST=https://github.example.com \
  ghcr.io/github/github-mcp-server
```

App 认证以 RSA PEM 签短期 JWT 换安装令牌并自动刷新；私钥不支持命令行内联 flag（避免 argv 暴露），仅适用于 `stdio`，且与 PAT、OAuth 三者互斥 [^F041] [^F042] [^F027]。

[^F027]: `cmd/github-mcp-server/main.go` 互斥校验；`docs/github-app-auth.md`。
[^F028]: `docs/oauth-login.md`「Configuration reference」。
[^F035]: `docs/oauth-login.md`「How it works」。
[^F037]: `docs/oauth-login.md`「Running in Docker」。
[^F039]: `docs/oauth-login.md`「Bring your own app」「GitHub Enterprise Server and ghe.com」「Building from source with baked-in credentials」。
[^F040]: `README.md`「GitHub Enterprise Server and Enterprise Cloud with data residency」。
[^F041]: `docs/github-app-auth.md`「Configuration」「Usage」。
[^F042]: `docs/github-app-auth.md` 开头与私钥说明。
