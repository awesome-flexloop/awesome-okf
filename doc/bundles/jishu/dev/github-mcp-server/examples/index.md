---
okf_version: "0.2"
type: Example
title: "GitHub MCP Server 实战示例索引"
description: "4 个可照做的接入示例——最小权限只读接入、Docker OAuth 与企业版接入、自定义工具集工作流、自托管 HTTP 服务"
---

# 实战示例

本目录包含 4 个可照做的接入示例（含索引），每篇对应特定部署场景并回指概念文档。

| 示例 | 场景 | 对应概念 |
|---|---|---|
| [最小权限只读接入](read-only-ci-setup.md) | CI/代码审查场景，只读 + 精确排除 | [03 工具集](../concepts/03-toolsets-and-tools.md) · [04 配置](../concepts/04-configuration.md) |
| [Docker OAuth 与企业版接入](docker-oauth-and-enterprise.md) | 容器回调、GHES 与 ghe.com | [02 认证](../concepts/02-authentication.md) |
| [按角色裁剪工具集与工作流技能](custom-toolset-workflow.md) | 角色化工具面 + Skills + feature flags | [03 工具集](../concepts/03-toolsets-and-tools.md) · [07 特性标志](../concepts/07-feature-flags.md) |
| [自托管 Streamable HTTP](self-hosted-http.md) | 反向代理、OAuth 代理、图标缓存与 MRTR | [06 传输与 HTTP](../concepts/06-transports.md) |

```{toctree}
:hidden:
:maxdepth: 3

read-only-ci-setup
docker-oauth-and-enterprise
custom-toolset-workflow
self-hosted-http
```
