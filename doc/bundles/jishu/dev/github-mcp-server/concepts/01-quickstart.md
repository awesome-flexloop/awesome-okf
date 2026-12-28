---
type: Concept
title: 快速上手
description: 远程 HTTP、Docker OAuth、PAT 与源码构建四条最短接入路径，以及默认工具集与第一条请求
tags: [github-mcp-server, quickstart, install, docker]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 01 快速上手

## 先选一条路径

| 场景 | 推荐方式 | 凭据 |
|---|---|---|
| 只想最快连上 GitHub.com | 远程 HTTP `https://api.githubcopilot.com/mcp/` | 宿主已有 GitHub 登录或 OAuth |
| 本地隔离、免创建 PAT | Docker + 内置 OAuth 应用 | 首次浏览器授权，token 仅存内存 |
| 非交互 CI / 已有细粒度令牌 | 本地 stdio/container + PAT | `GITHUB_PERSONAL_ACCESS_TOKEN` |
| 自托管或二次开发 | `go build` 后运行 `stdio`/`http` | PAT、OAuth 或 GitHub App |

## 路径 A：远程 HTTP（零本地安装）

在 MCP 宿主配置中写入远程端点即可；只读模式可直接使用 `/readonly` 路径：

```json
{
  "type": "http",
  "url": "https://api.githubcopilot.com/mcp/x/issues/readonly"
}
```

URL 路径形态包括 `/`（默认工具集）、`/readonly`、`/insiders`、`/x/{toolset}`、`/x/all` 及它们的 `/readonly`、`/insiders` 组合 [^F024]。也可用请求头 `X-MCP-Toolsets`、`X-MCP-Tools`、`X-MCP-Readonly`、`X-MCP-Lockdown`、`X-MCP-Insiders` 控制 [^F025]。

## 路径 B：Docker + 本地 OAuth

官方镜像内置 github.com 的 OAuth 应用凭据，首次使用在浏览器授权，令牌只保存在内存，不落盘 [^F007]。容器必须固定回调端口并只发布到 loopback：

```json
{
  "servers": {
    "github": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-p", "127.0.0.1:8085:8085", "-e", "GITHUB_OAUTH_CALLBACK_PORT", "ghcr.io/github/github-mcp-server"],
      "env": { "GITHUB_OAUTH_CALLBACK_PORT": "8085" }
    }
  }
}
```

原生二进制使用随机 loopback 端口，无需固定端口；无浏览器时自动降级到设备码流程 [^F009]。静态 PAT 一旦设置即优先于 OAuth，跳过整个浏览器流程 [^F028]。

## 路径 C：PAT 直连

PAT 通过环境变量传入，不要写进共享配置文件；最小权限仅授予用例需要的 scope [^F007]：

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="<YOUR_TOKEN>"
docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server
```

若使用经典 PAT，服务器启动时会按 token scopes 自动隐藏无权限工具 [^F016]。

## 路径 D：从源码构建

执行 `go build -o github-mcp-server ./cmd/github-mcp-server` 后以 `{"command": "/path/to/github-mcp-server", "args": ["stdio"]}` 形式接入；无 VCS 元数据时需通过 `-ldflags '-X main.version=<release>'` 或 `-X main.commit=<sha>` 提供真实版本，否则退回 `dev` 并输出警告 [^F010]。源码构建不含内置 OAuth 凭据，需传 `--oauth-client-id` 或使用 PAT [^F011]。

## 默认工具集与第一条请求

不指定任何 `--toolsets` 时，默认启用 5 个工具集：`context`、`issues`、`pull_requests`、`repos`、`users` [^F016]。`--toolsets` 与 `--tools` 均支持环境变量与 CLI 两种方式，CLI 优先；`--tools` 与工具集可叠加，且工具名必须精确匹配，未知名会导致本地启动失败 [^F017]。

推荐第一条调用是 `get_me`（确认认证身份）或 `search_repositories`（确认上下文可见），再逐步按 [04 配置系统与优先级](04-configuration.md) 收窄工具面。完整的宿主安装示例见 [上游文档与源码地图](../references/official-docs-map.md)。

[^F007]: `cmd/github-mcp-server/main.go` 配置装配与 `initConfig()`。
[^F009]: `README.md`「Install in Other MCP Hosts」「Build from source」与 `docs/oauth-login.md`。
[^F010]: `README.md`「Build from source」版本元数据段。
[^F011]: `docs/oauth-login.md`「Building from source with baked-in credentials」。
[^F016]: `README.md`「default toolset」；`docs/server-configuration.md`「Quick Reference」。
[^F017]: `README.md`「Specifying Toolsets」「Specifying Individual Tools」与 `docs/server-configuration.md`。
[^F024]: `docs/remote-server.md`「URL Path Parameters」。
[^F025]: `docs/remote-server.md`「Optional Headers」。
[^F028]: `docs/oauth-login.md`「Configuration reference」静态 token 优先说明。
