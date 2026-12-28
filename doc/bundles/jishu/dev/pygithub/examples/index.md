---
okf_version: "0.2"
type: Example
title: "PyGithub 实战示例索引"
description: "4 篇实战示例导航——首个仓库与 Issue、App 安装令牌、懒加载与分页、OpenAPI 路径推导"
---

# 实战示例

本目录包含 4 个基于上游官方文档与源码语义整理的示例，均以 `github` 同步包为例；异步写法见 [09 异步包生成与迁移](../concepts/09-async-generation.md)。

* [首个仓库与 Issue 工作流](first-repo-and-issues.md) — 认证、只读查询、创建 Issue、异常捕获与连接释放。
* [GitHub App 安装令牌接入](app-installation-auth.md) — `Auth.AppAuth`、`GithubIntegration`、`AppInstallationAuth` 三条路径。
* [懒加载与分页组合](lazy-and-pagination.md) — 低请求预算遍历、`totalCount` 探测、`pages()` 与条件 `update()`。
* [从 OpenAPI 路径推导方法](openapi-to-method.md) — 4 步预测法的两次完整演练。

> 示例摘自上游官方文档与源码语义，本包未实机运行；代码中的令牌、私钥与仓库名均为占位符。

```{toctree}
:hidden:
:maxdepth: 7

first-repo-and-issues
app-installation-auth
lazy-and-pagination
openapi-to-method
```
