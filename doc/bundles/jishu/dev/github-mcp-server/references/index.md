---
okf_version: "0.2"
type: Reference
title: "GitHub MCP Server 信源与速查索引"
description: "S-01~S-05 上游信源登记、F-001~F-080 事实台账、官方文档地图与 CLI/HTTP 头速查表"
---

# 信源与速查

本目录登记上游快照信源、编号事实台账与配置速查表。

## 信源登记

| 编号 | 信源 | 形态 | 采集口径 |
|---|---|---|---|
| S-01 | `github/github-mcp-server` 仓库 README（1931 行） | 官方一手 | 上游快照 `abadc77`（`main`，2026-12-24） |
| S-02 | `docs/` 29 个文件（3232 行，含 14 份安装指南） | 官方一手 | 同上 |
| S-03 | `server.json`、`go.mod` | 官方一手清单 | 同上 |
| S-04 | `cmd/`、`internal/`、`pkg/` Go 源码（只读静态核对） | 官方一手实现 | 同上 |
| S-05 | `server.json` 引用的 MCP server schema 与协议规范入口 | 协议规范 | 2025-12-11 schema / 2026-07-28 协议版本 |

> 本包**未引用第三方二手文章**。`.chaos/libs/github-ecosystem/github-github-mcp-server` 仅为本机只读源码副本，受跟踪文档不引用其本机路径。

## 文档导航

| 文档 | 说明 |
|---|---|
| [事实台账与核验边界](facts-and-verification.md) | F-001~F-080 编号事实、来源定位、V 门对抗审查与勘误、未实机验证说明 |
| [上游文档与源码地图](official-docs-map.md) | README、`docs/` 与 Go 包结构的阅读入口 |
| [CLI 参数、环境变量与 HTTP 头速查](cli-and-headers-cheatsheet.md) | 本地 flag/环境变量与远程头/URL 路径逐项对照 |

```{toctree}
:hidden:
:maxdepth: 3

facts-and-verification
official-docs-map
cli-and-headers-cheatsheet
```
