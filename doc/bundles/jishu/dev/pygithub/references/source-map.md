---
type: Reference
title: 上游文档与源码地图
description: PyGithub 快照 c46b502 的文档、核心模块、生成器、测试与工作流的阅读入口
tags: [pygithub, source-map, references, navigation]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 上游文档与源码地图

本页按「先读文档、再读核心模块、最后读生成器与测试」的顺序登记 `PyGithub/PyGithub` 快照 `c46b502` 的阅读入口（F-002、F-003）。

## 第一层：权威文档

| 文件 | 内容 | 对应本包 |
|---|---|---|
| `README.md` | 安装选项、Simple Demo、维护状态 | [01 快速上手](../concepts/01-quickstart.md) |
| `ARCHITECTURE.md`（682 行） | 面向开发者与 AI 编码助手的架构、属性模式、HTTP 层、分页、异常、命名约定、测试与双导入模式 | [02](../concepts/02-object-model.md)、[03](../concepts/03-lazy-loading.md)、[09](../concepts/09-async-generation.md) |
| `OPENAPI.md`（539 行） | OpenAPI 快照结构、类→schema、方法→路径、4 步预测法、覆盖率与辅助脚本 | [08 GraphQL 与 OpenAPI 映射](../concepts/08-graphql-and-openapi.md) |
| `doc/design.rst` | URL 类型学、懒加载、属性 vs 方法、`edit` 语义 | [02 对象模型](../concepts/02-object-model.md) |
| `doc/async.rst` | 异步安装、六条迁移规则、生成器原理、线程 vs asyncio | [09 异步包生成与迁移](../concepts/09-async-generation.md) |
| `doc/graphql.rst` | GraphQL 类、`as_rest_api_attributes`、查询/变更/分页入口 | [08 GraphQL 与 OpenAPI 映射](../concepts/08-graphql-and-openapi.md) |
| `doc/examples/*.rst` | Authentication、Branch、Commit、Exceptions、Issue、LazyMode、MainClass、Milestone、PullRequest、Repository、Webhook | 各概念与示例页 |

## 第二层：核心源码

| 文件 | 行数 | 观察重点 |
|---|---:|---|
| `github/__init__.py` | 119 | 19 个导出名、`set_log_level`、`enable_console_debug_logging` |
| `github/MainClass.py` | 1136 | `Github.__init__` 16 参数、`withLazy`、`get_user`/`get_repo`、6 个 `search_*`、限流入口 |
| `github/GithubObject.py` | 908 | `Attribute`、`NotSet`、`Opt`、`as_rest_api_attributes`、三基类与分页属性变体 |
| `github/Requester.py` | 1537 | 连接类、节流、重定向、主机白名单、`createException`、限流头、GraphQL、调试帧、`WithRequester` |
| `github/Auth.py` | 562 | `Auth`、`HTTPBasicAuth`、7 种策略、JWT 签名、自动刷新 |
| `github/PaginatedList.py` | 630 | `Page`、`PaginatedListBase`、`PaginatedList` REST/GraphQL 双模 |
| `github/GithubException.py` | 225 | 异常层级与 `BadAttributeException` |
| `github/GithubRetry.py` | 252 | `status_forcelist`、`increment()` 主/次限流退避 |
| `github/Consts.py` | 196 | 默认参数、头名、JWT 与 API 版本常量 |
| `github/Repository.py` 等约 170 个文件 | — | 一文件一类的资源实现，`:calls:` 与 `assert` 模式 |

## 第三层：异步生成、脚本与验证

| 路径 | 内容 |
|---|---|
| `async/README.md`、`async/pyproject.toml` | `PyGithub-asyncio` 包说明与依赖 |
| `async/scripts/generate_async.py`（6513 行） | AST + 正则异步生成器 |
| `scripts/sync_async.sh` | 从 `git ls-files` 复制静态文件到 `async/` |
| `scripts/get-openapi-path.sh`、`get-openapi-schema.sh` | OpenAPI JSON 查询助手 |
| `scripts/openapi.py`、`sort_class.py`、`fix_headers.py` | 规范对照与源码维护脚本 |
| `.github/workflows/ci.yml`、`_build-pkg.yml` | `gen-async` 生成、双包构建与测试矩阵 |
| `tests/Framework.py`、`tests/VcrSerializer.py`、`tests/ReplayDataFiles.py` | `unittest` + `vcrpy` 回放框架与孤儿磁带检查 |
| `tests/ReplayData/*.txt`（1026 个） | 录制请求/响应磁带 |

## 阅读约定

- 快照为浅克隆 `--depth 1`，含 `.git/shallow`；需要 `git log` / `blame` 时先 `git fetch --deepen=<N>` 或 `--unshallow`（F-002）。
- 上游源码位于本机操练场 `.chaos/libs/github-ecosystem/PyGithub`，仅作只读学习；**受跟踪文档不引用 `.chaos` 路径**，本包所有信源以公开仓库 URL 与快照哈希标注。
- 上游工程约定（如 `from __future__ import annotations`、setuptools 后端）不自动成为 SpecWeave 治理规则（F-075）。

## 相关

- 返回：[知识包首页](../index.md)
- [事实台账与核验边界](facts-and-verification.md) · [常量、认证与异常速查](cheatsheet.md)
