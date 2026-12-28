---
okf_version: "0.2"
type: Concept
title: "PyGithub 概念层索引"
description: "11 篇概念文档导航——定位架构、快速上手、对象模型、懒加载、HTTP 层、认证策略、分页、异常重试、GraphQL/OpenAPI、异步生成、洞察与模式"
---

# 概念文档

本目录包含 PyGithub 的 11 个概念文档（含索引），按「认知 → 对象与 HTTP → 工程机制 → 洞察」的学习路径排列。

## 第一段：认知与上手

* [00 定位与架构总览](00-introduction.md) — 快照规模、依赖、可选依赖、四层架构与模块地图。
* [01 快速上手](01-quickstart.md) — 安装选项、第一条请求、上下文管理、GHES、日志与脱敏。

## 第二段：对象模型与请求机制

* [02 对象模型与属性模式](02-object-model.md) — 三基类、`Attribute` 协议、`_make*Attribute`、`NotSet`/`None`、双导入模式。
* [03 懒加载与条件更新](03-lazy-loading.md) — 完成态机、`withLazy`、`get_repo` 特例、ETag 条件 GET 与分页属性。
* [04 HTTP 层 Requester](04-http-and-requester.md) — 请求管线、节流、重定向、主机白名单、限流头与调试帧。

## 第三段：认证、分页与容错

* [05 认证策略](05-authentication.md) — 七种 Auth、JWT 签名、自动刷新、`WithRequester` 与能力边界。
* [06 分页抽象](06-pagination.md) — REST `Link` 与 GraphQL `pageInfo` 双模、`totalCount` 探测、`pages()`。
* [07 异常体系与重试](07-errors-and-retry.md) — `createException` 映射、`GithubRetry` 主/次限流退避与等待上限。

## 第四段：生态与演进

* [08 GraphQL 与 OpenAPI 映射](08-graphql-and-openapi.md) — `as_rest_api_attributes`、6 个 GraphQL 入口、4 步路径→方法预测法。
* [09 异步包生成与迁移](09-async-generation.md) — CI 生成流水线、同步→异步六条规则、锁与 `lazy` 差异。
* [10 洞察与可迁移模式](10-insights-and-patterns.md) — 5 条洞察（I-01~I-05）与 5 个 L1 可迁移模式（P-1~P-5）。

```{toctree}
:hidden:
:maxdepth: 7

00-introduction
01-quickstart
02-object-model
03-lazy-loading
04-http-and-requester
05-authentication
06-pagination
07-errors-and-retry
08-graphql-and-openapi
09-async-generation
10-insights-and-patterns
```
