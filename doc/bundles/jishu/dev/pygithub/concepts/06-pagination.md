---
type: Concept
title: 分页抽象
description: PaginatedList 的 REST Link 与 GraphQL pageInfo 双模、totalCount 探测成本、Page 对象与切片/倒序操作
tags: [pygithub, pagination, paginatedlist, link-header, graphql]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 06 分页抽象

`github/PaginatedList.py` 用一个类统一 REST 与 GraphQL 的列表遍历，是 `get_*` 系列方法的标准返回类型（F-061）。

## 双模驱动

| 维度 | REST 模式 | GraphQL 模式 |
|---|---|---|
| 判定 | `firstUrl is not None or firstData is not None` | 传入 `graphql_query` 且 `list_item` 为字符串列表 |
| 下一页依据 | `Link` 头中的 `next` / `prev` / `last` | `pageInfo` 的 `hasNextPage` / `hasPreviousPage` 与 `endCursor` / `startCursor` |
| 游标变量 | URL 参数 `page` / `per_page` | variables `first`+`after` 或 `last`+`before` |
| 必需响应字段 | 数组或含 `list_item` 的对象 | `totalCount`、`pageInfo`（四个字段）、`nodes` |
| 额外能力 | `reversed`、`get_page(n)` | 仅迭代与反向迭代；`get_page()` 抛 `RuntimeError` |

来源：`github/PaginatedList.py`、`doc/graphql.rst`（F-061、F-062、F-067）。

## 惰性增长与缓存

`PaginatedListBase` 维护 `__elements` 与 `__pages` 两个列表：迭代、`__getitem__(int)` 与切片按需调用 `_grow()` → `_fetchNextPage()` 追加一页；`pages()` 按页迭代，已取页返回 `Page.copy()` 浅拷贝（F-062、F-064）。

`Page(list[T])` 继承内建 `list`，附带该页响应的 `rate_limit`、`copy()` 与 `_reversed()`；`has_unfetched_pages` 可在不发请求的前提下判断后续是否还有页（F-062、F-064）。

## totalCount 的探测成本

首次访问 `totalCount` 会调用 `_fetchFirstElement()`（F-063）：

- REST：发一次 `per_page=1` 的 `GET`，从 `Link: last` 的 `page` 参数、响应 `total_count` 字段或数组长度得到总数；同时读取 `incomplete_results`；
- GraphQL：发一次 `first: 1` 或 `last: 1` 查询，读取 `totalCount`。

`incomplete_results` 反映 GitHub 搜索超时导致的结果不完整，与 `totalCount` 共用同一探测逻辑（F-063）。`PaginatedList` 构造时默认 `list_item="items"`、`total_count_item="total_count"`，若 requester 的 `per_page` 非默认且 `firstParams` 未指定，则注入 `per_page`（F-016、F-066）。

## 属性注入与分页属性

`override_attributes(overrides)` 与 `merge_dicts()` 支持递归合并字典，为列表元素注入父级 URL 等派生属性，例如 `PaginatedList.override_attributes({"url": ...})`（F-065）。`CompletableGithubObjectWithPaginatedProperty` 则通过向补全请求注入 `page=1` 与 `per_page`，让对象自身的分页属性与 requester 配置保持一致（F-035）。

## 使用形态

```python
for repo in g.get_user().get_repos():
    print(repo.name)                     # 惰性逐页拉取
repos = g.get_user().get_repos()
print(repos.totalCount)                  # 一次 per_page=1 探测
first = repos[0]                         # 只取到首元素所在页
for page in repos.pages():               # 按页处理，复用已取页
    print(len(page), page.rate_limit)
```

`reversed(repos)` 在 REST 下先取 `Link: last` 再反向遍历；`get_page(0)` 从 0 起算页码并直接请求对应页（F-062）。

## 阅读地图

- 列表元素为何可能是未补全句柄：[03 懒加载与条件更新](03-lazy-loading.md)
- GraphQL 分页查询示例：[08 GraphQL 与 OpenAPI 映射](08-graphql-and-openapi.md)
