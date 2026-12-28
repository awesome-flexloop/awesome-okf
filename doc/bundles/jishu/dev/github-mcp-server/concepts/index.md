---
okf_version: "0.2"
type: Concept
title: "GitHub MCP Server 概念层索引"
description: "11 篇概念文档导航——定位与架构、快速上手、认证、工具集与技能、配置偏序、Scope 与 Lockdown、传输协议、特性标志、类型化 Schema 与错误、企业治理、洞察与可迁移模式"
---

# 概念文档

本目录包含 GitHub MCP Server 的 11 个概念文档（含索引），按「认知 → 认证 → 工具面 → 配置 → 安全 → 部署 → 洞察」的学习路径排列。

## 第一段：认知与上手

* [00 定位与架构总览](00-introduction.md) — 项目定位、本地/远程双形态、Go 模块依赖、Cobra/Viper 入口与 API 客户端装配。
* [01 快速上手](01-quickstart.md) — 远程 HTTP、Docker OAuth、PAT 与源码构建四条路径；默认工具集与第一条请求。

## 第二段：认证与工具面

* [02 认证体系](02-authentication.md) — PAT / 本地 OAuth PKCE / 设备码 / GitHub App 的互斥、优先级与 GHES/ghe.com 差异。
* [03 工具集、工具与技能](03-toolsets-and-tools.md) — 23 个工具集、99 条本地工具、18 个工作流技能与 25 条弃用别名。

## 第三段：配置与安全

* [04 配置系统与优先级](04-configuration.md) — 本地 flag/环境变量与远程 HTTP 头/URL 路径对照；只读、排除与偏序规则。
* [05 作用域过滤与 Lockdown](05-scope-and-security.md) — Classic PAT scope 探测、OAuth 按需挑战、内容过滤缓存与注入边界。

## 第四段：部署与工程机制

* [06 传输协议与 HTTP 部署](06-transports.md) — stdio / Streamable HTTP、`Mcp-Param-*` 头校验、图标缓存、OAuth 元数据与 MRTR 密钥。
* [07 特性标志与 Insiders](07-feature-flags.md) — 17 个允许标志、3 个 Insiders 标志、CSV、Skills、MCP Apps 与文件扩展。
* [08 类型化 Schema、错误与测试](08-tool-schema-and-errors.md) — `2026-07-28` 协议分水岭、typed output、错误上下文与 toolsnaps。

## 第五段：治理与洞察

* [09 企业治理与边界](09-governance.md) — 六类治理控制面、审计限制、令牌实践与文档口径冲突。
* [10 洞察与可迁移模式](10-insights-and-patterns.md) — 5 条洞察（I-01~I-05）与 5 个 L1 可迁移模式（P-1~P-5）。

```{toctree}
:hidden:
:maxdepth: 7

00-introduction
01-quickstart
02-authentication
03-toolsets-and-tools
04-configuration
05-scope-and-security
06-transports
07-feature-flags
08-tool-schema-and-errors
09-governance
10-insights-and-patterns
```
