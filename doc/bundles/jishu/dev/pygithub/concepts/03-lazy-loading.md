---
type: Concept
title: 懒加载与条件更新
description: CompletableGithubObject 完成态机、withLazy 边界、get_repo/get_user 特例、ETag 条件 GET 与分页属性参数注入
tags: [pygithub, lazy-loading, etag, conditional-get, completable]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 03 懒加载与条件更新

## 完成态机

`CompletableGithubObject` 围绕 `__completed` 布尔量与 `NotSet`  Sentinel 运转（F-031、F-032）：

```mermaid
flowchart LR
    A["构造：_initAttributes()<br/>全部字段 = NotSet"] --> B{"requester.is_not_lazy<br/>且 completed is None<br/>且未给 headers?"}
    B -->|"是"| C["complete() → _complete()<br/>GET self._url"]
    B -->|"否"| D["句柄态：completed=False"]
    D --> E["属性 getter<br/>_completeIfNotSet(self._attr)"]
    E --> F["_completeIfNeeded() → _complete()"]
    C --> G["_storeAndUseAttributes()<br/>_set_complete()"]
    F --> G
    G --> H["全部属性可用，后续读取不发请求"]
```

1. `_initAttributes()` 把所有字段置为 `NotSet`（F-025）。
2. `@property` getter 先调用 `_completeIfNotSet(self._attr)`；若目标仍为 `NotSet`，则 `_completeIfNeeded()` 触发 `_complete()`（F-032）。
3. `_complete()` 对 `self._url.value` 发 GET，调用 `_storeAndUseAttributes(headers, data)` 并置 `__completed = True`；无 URL 时抛 `IncompletableObject(400)`（F-032、F-068）。
4. `completed` 属性暴露当前完成态；`raw_data`、`raw_headers` 在 `CompletableGithubObject` 上会先触发 `_completeIfNeeded()`（F-031、F-033）。

## lazy 开关与入口特例

`Github(lazy=True)` 使新建可补全对象保持未完成，`Github(lazy=False)` 为默认；`Github.withLazy(lazy)` 返回共享配置的新 `Github` 实例（F-021、F-036）。

**但默认非懒不等于所有入口立即发请求**：

| 入口 | 构造行为 | 来源 |
|---|---|---|
| `g.get_repo("owner/repo")` | 仅拼 URL 构造 `Repository`，不发 GET；`lazy` 参数已 deprecated | F-038 |
| `g.get_user()`（不传 login） | 返回 `completed=False` 的 `AuthenticatedUser` | F-037 |
| `g.get_user("login")` | 构造 `NamedUser` 并调用 `complete()`（未显式传 `lazy` 时） | F-037 |
| `g.get_organization("org")` | 构造 `Organization(requester, url=...)` | `github/MainClass.py` |
| 列表响应的嵌套对象 | 部分填充，`completed=False`；访问缺失属性时按需补全 | F-031 |

`doc/design.rst` 的口径是「对按名称显式请求的对象不用懒补全，以便尽早暴露名称问题」；源码中 `get_user(login)` 遵循此口径，`get_repo()` 则只构造 URL 句柄（F-037、F-038、F-039）。在异步包中，`lazy=True` 无效，因为构造函数不可 await（F-036、F-078）。

## 条件 GET 与 304 缓存

`CompletableGithubObject.update()` 用响应头中的 `etag` 与 `last_modified` 构造 `If-None-Match` 与 `If-Modified-Since`，发条件 GET（F-020、F-033）：

- 返回 `304 Not Modified`：保留缓存属性，返回 `False`；
- 返回其他状态：经 `Requester.__check` 校验后刷新 `_storeAndUseAttributes()`，置 `__completed = True`，返回 `True`。

`CompletableGithubObjectWithPaginatedProperty` 在 `_complete()` 与 `update()` 中注入 `page=1` 及非默认 `per_page`，使 `PaginatedList` 能从第一页的 `Link` 头继续遍历（F-035）。

## 请求预算的实际含义

把「取对象」与「取字段」拆开后，请求预算由**被访问的字段集合**决定，而非由对象数量决定：

- 批量遍历只读取列表中已返回的字段（如 `repo.name`）时，通常不触发逐对象补全；
- 读取未随列表返回的字段时，每个对象可能产生一次 `GET self._url`；
- 重复轮询同一资源优先 `update()` 而非重建对象，以复用 304；
- `g.current_rate_limits` 为零请求读取，适合在做批量补全前做预算判断（F-033、F-050）。

## 阅读地图

- 属性为何是 `Attribute` 而非裸值：[02 对象模型](02-object-model.md)
- 列表遍历与 `totalCount` 探测成本：[06 分页抽象](06-pagination.md)
- 可直接对照的代码：[懒加载与分页组合](../examples/lazy-and-pagination.md)
