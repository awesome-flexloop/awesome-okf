---
type: Example
title: 从 OpenAPI 路径推导方法
description: 用 OPENAPI.md 的 4 步预测法演练 sub-issues 与 Autolink 两个真实路径到 PyGithub 类与方法的映射
tags: [pygithub, example, openapi, api-mapping, contribution]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 从 OpenAPI 路径推导方法

`OPENAPI.md` 的 4 步预测法把「一条 OpenAPI 路径 + 响应 schema」转成「归属类 + 方法名 + 返回类型 + 参数签名」（F-073、F-074）。下面按上游文档给出的两个完整示例演练。

## 演练 1：新增端点预测

**输入**：`POST /repos/{owner}/{repo}/issues/{issue_number}/sub-issues`，响应 `201` 且 `$ref: issue`。

| 步骤 | 推导 | 结论 |
|---|---|---|
| 1 归属类 | 最深命名资源为 `{issue_number}` | `Issue`（`github/Issue.py`） |
| 2 方法名 | POST + 后缀 `/sub-issues`（创建子集合） | `Issue.create_sub_issue(...)` |
| 3 返回类型 | 201 单 `$ref` 到 `issue` | `Issue` 实例 |
| 4 参数 | 路径参数与必填请求体字段为位置参数；可选字段为 `Opt[T] = NotSet` | 依 `requestBody` schema 确定 |

实现时还需补 `:calls:` 注解、`assert` 参数校验、使用 `NotSet.remove_unset_items()` 构造请求体，并以 `completed=True` 返回已持有完整响应的对象（F-075）。

## 演练 2：现有 Autolink 的双向核对

**类侧**：`github/Autolink.py` 的 docstring 标注 `/components/schemas/autolink`，继承 `NonCompletableGithubObject`（无独立端点，列表内联返回），生命周期由 `Repository` 管理（F-073）。

**路径侧**：

| PyGithub 方法 | 端点 | 返回类型推导 |
|---|---|---|
| `Repository.get_autolinks()` | `GET /repos/{owner}/{repo}/autolinks` | 数组 → `PaginatedList[Autolink]` |
| `Repository.create_autolink(...)` | `POST /repos/{owner}/{repo}/autolinks` | 单 `$ref` → `Autolink` |
| `Repository.remove_autolink(id)` | `DELETE /repos/{owner}/{repo}/autolinks/{autolink_id}` | 204 → `None` |

**Schema → 助手映射**：`id` → `_makeIntAttribute`、`key_prefix`/`url_template` → `_makeStringAttribute`、`is_alphanumeric` → `_makeBoolAttribute`、`updated_at`（`date-time`）→ `_makeDatetimeAttribute`；枚举字段不强制校验，按 `_makeStringAttribute` 存储。

## 工具辅助

```bash
JSON=api.github.com.*.json
cat $JSON | scripts/get-openapi-schema.sh /components/schemas/autolink
cat $JSON | scripts/get-openapi-path.sh '/repos/{owner}/{repo}/autolinks'
```

`get-openapi-schema.sh` 的参数需以 `/` 开头（把 `$ref` 的 `#` 去掉）；`OPENAPI.md` 另给出以 `comm -23` 对比规范路径集合与 `:calls:` 集合、列出未实现端点的命令（F-073）。

## 口径提醒

本快照 `:calls:` 为 628 行、去重 560 组 VERB PATH；`OPENAPI.md` 的 535 实现数对应更早快照，且 `OPENAPI.MISSING.md` 未在快照根目录出现。贡献前应以当前 `:calls:` 集合与最新 OpenAPI 规范重新求差集，而非照抄文档数字（F-011、F-012、F-080）。

## 相关

- [08 GraphQL 与 OpenAPI 映射](../concepts/08-graphql-and-openapi.md)
- [事实台账](../references/facts-and-verification.md) F-011、F-012、F-073、F-074、F-080
