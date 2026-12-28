---
type: Concept
title: GraphQL 与 OpenAPI 映射
description: as_rest_api_attributes 键名转译、六个 GraphQL 入口、OpenAPI 类/方法双向映射与路径→方法 4 步预测法
tags: [pygithub, graphql, openapi, code-generation, api-mapping]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 08 GraphQL 与 OpenAPI 映射

## GraphQL：复用 REST 对象层级

PyGithub 主要面向 REST API v3，同时提供 GraphQL 访问，并把结果转译为同一套 `GithubObject` 对象层级（F-030、F-071）。

`as_rest_api_attributes()` 递归把 GraphQL 的 lower camelCase 转为 REST snake_case，并做三项显式重命名：`id → node_id`、`databaseId → id`、`url → html_url`（顺序敏感，`databaseId` 必须在 `id` 之后）。`RepositoryDiscussion(GraphQlObject, DiscussionBase)` 在 `_useAttributes()` 中调用该函数，从而把 GraphQL 的 `Discussion` 数据填入 REST 对象属性（F-030、F-072）。

`Requester` 提供六个 GraphQL 入口（F-051、F-071）：

| 入口 | 用途 |
|---|---|
| `graphql_query` / `graphql_query_class` | 执行查询，后者按 `data_path` 填充指定类 |
| `graphql_node` / `graphql_node_class` | 按 `node_id` 与输出 schema 查询节点 |
| `graphql_named_mutation` / `graphql_named_mutation_class` | 执行具名变更 |

方法文档以 `:graphql:` 注解登记操作名（本快照共 14 处），与 `:calls: POST /graphql` 共存（F-011、F-071）。GraphQL 分页要求响应含 `totalCount` 与四个字段的 `pageInfo`，`nodes` 缺失时 `_getPage()` 抛 `RuntimeError`（F-067）。

## OpenAPI：类与方法的双向地图

`OPENAPI.md` 记录快照 `api.github.com.2022-11-28.20251114T1100.json`：737 paths、875 schemas、1111 个 verb+path 操作、535 个经 `:calls:` 实现、约 629 个未实现（F-012）。

| 映射方向 | 依据 |
|---|---|
| 类 → schema | 类 docstring 列出 `/components/schemas/...` 路径 |
| 方法 → 路径 | `:calls:` 注解的 `VERB PATH <文档 URL>` |
| 路径 → 归属类 | 取路径中**最深命名资源**；集合读/创建与单项读取在父类，自我变更（`edit` / `delete`）在子类 |
| 路径 → 方法名 | HTTP 动词 + 资源 ID 之后的路径后缀，按约定表命名 |

`OPENAPI.md` 还规定 `@property` 与 `get_X()` 的分界：来自对象自身 JSON 负载且无参数的值用 `@property`；需要额外请求、带过滤参数或返回 `PaginatedList` 的用 `get_X()` 方法（F-073）。

## 4 步预测法

给定一条 OpenAPI 路径与响应 schema，可按以下顺序推导 PyGithub 实现（F-074）：

1. **识别归属类**：路径中最深命名资源对应的类（如 `/repos/{owner}/{repo}/issues/{issue_number}/sub-issues` → `Issue`）。
2. **推方法名**：HTTP 动词 + 后缀；POST 创建子集合 → `create_X(...)`，PATCH 自身 → `edit(...)`，DELETE 成员 → `remove_from_X(...)` 或 `delete()`。
3. **推返回类型**：单 `$ref` → 对应类实例；数组 → `PaginatedList[X]`；204 动作 → `None`；204 存在性检查 → `bool`；202 → `bool`。
4. **推参数**：路径参数与必填请求体字段为位置参数；可选请求体字段为 `Opt[T] = NotSet`；可清空字段接受 `None`。

仓库附带的 `scripts/get-openapi-path.sh` 与 `scripts/get-openapi-schema.sh` 从 stdin 读 JSON、以 jq 提取单条路径或 schema；`OPENAPI.md` 给出用 `comm -23` 对比规范路径与 `:calls:` 路径以找出未实现端点的命令（F-073）。

## 统计口径与文档漂移

本快照 `github/` 中 `:calls:` 共 628 行、去重 560 组 VERB PATH；`OPENAPI.md` 的 535 实现数对应更早的 OpenAPI 快照，且 `OPENAPI.MISSING.md` 在快照根目录不存在。两处数字不可直接相减；详见 [事实台账](../references/facts-and-verification.md) F-011、F-012、F-080。

## 阅读地图

- 从真实路径演练 4 步预测法：[从 OpenAPI 路径推导方法](../examples/openapi-to-method.md)
- 属性助手与 `NotSet` 三态参数：[02 对象模型](02-object-model.md)
