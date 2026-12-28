---
type: Reference
title: 上游文档与源码地图
description: github/github-mcp-server 上游快照 abadc77 的 README、docs/ 与 Go 包结构阅读入口
tags: [github-mcp-server, references, docs-map, source-code]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 上游文档与源码地图

以 `github/github-mcp-server` 上游快照 `abadc77`（2026-12-24）为口径，共 778 个文件。本页登记本包实际阅读的入口，便于回查原文。

## 顶层清单

| 文件 | 行数/规模 | 阅读重点 |
|---|---|---|
| `README.md` | 1931 行 | 双形态、安装与 OAuth、Tool Configuration、23 toolsets、18 skills、99 工具、只读与 Lockdown、i18n、构建与版本 |
| `server.json` | 61 行 | OCI 包、stdio 传输、远程 streamable-http 端点与预置参数 |
| `go.mod` | 46 行 | Go 1.27.4、MCP Go SDK、go-github v92、githubv4、chi、cobra/viper |
| `Dockerfile`、`LICENSE`、`SECURITY.md`、`CONTRIBUTING.md` | — | 镜像构建、MIT 许可、漏洞披露与贡献约定 |

## `docs/` 主题地图（29 个文件，3232 行）

| 类别 | 文件 | 对应本包章节 |
|---|---|---|
| 配置与产物 | `server-configuration.md`（467）、`toolsets-and-icons.md`（201）、`tool-renaming.md`（74）、`typed-tool-schemas.md`（72） | [03](../concepts/03-toolsets-and-tools.md) · [04](../concepts/04-configuration.md) · [08](../concepts/08-tool-schema-and-errors.md) |
| 特性与实验 | `feature-flags.md`（840）、`insiders-features.md`（140） | [07](../concepts/07-feature-flags.md) |
| 认证与传输 | `oauth-login.md`（271）、`github-app-auth.md`（73）、`scope-filtering.md`（112）、`remote-server.md`（149）、`streamable-http.md`（240）、`host-integration.md`（193） | [02](../concepts/02-authentication.md) · [05](../concepts/05-scope-and-security.md) · [06](../concepts/06-transports.md) |
| 安全与治理 | `policies-and-governance.md`（216）、`error-handling.md`（150） | [05](../concepts/05-scope-and-security.md) · [08](../concepts/08-tool-schema-and-errors.md) · [09](../concepts/09-governance.md) |
| 测试与宿主 | `testing.md`（34）、`installation-guides/`（14 份安装指南 + README） | [01](../concepts/01-quickstart.md) · [08](../concepts/08-tool-schema-and-errors.md) |

## Go 源码目录

| 目录 | 文件分布 | 职责 |
|---|---|---|
| `cmd/github-mcp-server/` | 8 个 `.go` | Cobra/Viper 入口、feature flag 文档生成、列表 scopes、版本解析 |
| `cmd/mcpcurl/` | 2 个 `.go` | 调试用 MCP curl 工具 |
| `internal/ghmcp/` | 5 个 `.go` | `StdioServerConfig`、`RunStdioServer`、三类 API 客户端与库存装配、OAuth |
| `internal/oauth/` | 10 个 `.go` | 本地 OAuth 回调、PKCE 流程、设备码、prompter 与模板 |
| `internal/githubapp/` | 2 个 `.go` | App JWT 与安装令牌 provider |
| `internal/requeststate/` | 2 个 `.go` | 多轮 elicitation 请求状态封装 |
| `pkg/github/` | 192 个 `.go` | 工具实现、`tools.go` 工具集元数据、`feature_flags.go`、弃用别名、字段过滤 |
| `pkg/inventory/` | 24 个 `.go` | 工具库存构建、schema 推断、特性规则、可用性过滤、typed output |
| `pkg/http/` | 39 个 `.go` | HTTP 路由、图标、中间件（body_limit、cors、pat_scope、scope_challenge、token）、OAuth 与 transport |
| `pkg/lockdown/` | 2 个 `.go` | `RepoAccessCache`、身份隔离与可信机器人判定 |
| `pkg/scopes/` | 6 个 `.go` | 作用域常量、映射与探测 |
| `pkg/skills/` | 22 个 `.go` | 技能目录、协议、发布器、digest 与 18 个内置 SKILL.md |
| `pkg/tooldiscovery/`、`pkg/toolvalidation/`、`pkg/sanitize/`、`pkg/raw/`、`pkg/observability/` | 各 1–6 个 `.go` | 工具发现、只读提示、HTML 净化、原始内容、可观测性 |

## 阅读建议

1. 先读 `README.md` 与 `server.json` 建立整体印象。
2. 按关注点选读 `docs/` 对应主题页（本包事实台账逐条标注了文件与章节）。
3. 需要确认实现细节时，再回查 `cmd/github-mcp-server/main.go` → `internal/ghmcp/server.go` → `pkg/inventory/` 与 `pkg/github/tools.go` 的调用链。
4. 上游仓库快照为只读本机副本；受跟踪文档只引用官方仓库 URL 与相对主题名，不引用本机路径。
