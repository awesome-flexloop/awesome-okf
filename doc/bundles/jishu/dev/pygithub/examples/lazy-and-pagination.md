---
type: Example
title: 懒加载与分页组合
description: 在低请求预算下遍历 PaginatedList、按需补全、按页处理与条件刷新 update()
tags: [pygithub, example, lazy-loading, pagination, etag]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 懒加载与分页组合

## 目标

在限流预算内遍历仓库列表并按需读取详情，对比「逐对象补全」「按页处理」「条件刷新」三种请求模式（F-031~F-036、F-061~F-064）。

## 场景 1：只取列表已返回字段

```python
from github import Auth, Github

with Github(auth=Auth.Token("access_token"), lazy=True, per_page=100) as g:
    repos = g.get_user().get_repos()
    for repo in repos:
        print(repo.name, repo.full_name)   # 列表通常已含字段，不触发逐对象补全
```

`lazy=True` 让新建可补全对象保持未完成；读取列表响应中已填充的字段不触发 `_complete()`（F-031、F-036）。

## 场景 2：先估算总数，再按需取单页

```python
with Github(auth=Auth.Token("access_token")) as g:
    repos = g.get_user().get_repos()
    total = repos.totalCount                 # 一次 per_page=1 探测 (F-063)
    page = repos.get_page(0)                 # 0 起算，直接请求第 1 页 (F-062)
    print(total, len(page), page.rate_limit) # Page 携带该页响应头 (F-064)
```

`totalCount` 不是免费的：首次访问会发一次 `per_page=1` 探测请求（F-063）。`get_page()` 仅支持 REST，GraphQL 下抛 `RuntimeError`（F-062）。

## 场景 3：按页处理与条件刷新

```python
with Github(auth=Auth.Token("access_token")) as g:
    repo = g.get_repo("PyGithub/PyGithub")   # 仅构造 URL 句柄 (F-038)
    repo.complete()                          # 首次 GET，填充属性与 ETag/Last-Modified
    print(repo.completed, repo.description)

    refreshed = repo.update()                # If-None-Match / If-Modified-Since (F-033)
    print("refreshed" if refreshed else "304 Not Modified")
```

`update()` 收到 304 时返回 `False` 且保留缓存属性；`PaginatedList.pages()` 对已取页返回 `Page` 浅拷贝，避免重复请求（F-033、F-064）。

## 请求预算对照

| 操作 | 网络请求特征 |
|---|---|
| `g.get_repo(...)` | 0 次（仅拼 URL） |
| 访问列表已返回属性 | 0 次增量 |
| 访问未补全属性 | 每个对象最多 1 次 `GET self._url` |
| `totalCount` 首次访问 | 1 次 `per_page=1` 探测 |
| `update()` 未变更资源 | 1 次条件 GET，304 返回 `False` |
| `g.current_rate_limits` | 0 次 |

## 边界

- 异步包中 `lazy=True` 无效，且分页索引访问需 `await repos.getitem(0)`（F-036、F-078）。
- 本示例未实机运行；列表响应实际包含哪些字段取决于 GitHub 端点与 API 版本。

## 相关

- [03 懒加载与条件更新](../concepts/03-lazy-loading.md) · [06 分页抽象](../concepts/06-pagination.md)
