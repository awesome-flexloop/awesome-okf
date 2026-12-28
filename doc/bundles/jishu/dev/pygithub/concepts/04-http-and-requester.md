---
type: Concept
title: HTTP 层 Requester
description: Requester 请求管线、连接池与节流、301/302 重定向与主机白名单、限流头与 GraphQl 入口、调试帧缓冲
tags: [pygithub, requester, http, rate-limit, redirect, throttling]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 04 HTTP 层 Requester

`github/Requester.py`（1537 行）是 PyGithub 唯一持有 HTTP 状态与传输策略的组件：所有资源类通过 `self._requester` 发请求，自身不管理会话、重试或认证头（F-040、F-047）。

## 连接与请求入口

`HTTPSRequestsConnectionClass` / `HTTPRequestsConnectionClass` 模拟 httplib 连接对象，内部使用 `requests.Session` 与 `HTTPAdapter(max_retries, pool_connections, pool_maxsize)`；`session.auth = Requester.noopAuth` 使 `.netrc` 回退行为保持可用（F-040）。

`Requester` 提供九类请求入口：`requestJsonAndCheck`、`requestMultipartAndCheck`、`requestBlobAndCheck`、`requestJson`、`requestMultipart`、`requestBlob`、`requestMemoryBlobAndCheck`、`getFile`、`getStream`。带 `AndCheck` 的入口在 HTTP 错误时经 `createException()` 抛异常；`requestJson` 供需要自行判断状态码的场景使用（F-047、F-048）。

## 请求管线

```mermaid
flowchart TD
    A["资源类调用 requestJsonAndCheck"] --> B["__requestEncode<br/>认证头 · User-Agent · Accept · API 版本"]
    B --> C["__deferRequest<br/>按请求/写间隔节流"]
    C --> D["__createConnection / __customConnection<br/>__assertUrlAllowed 主机与路径白名单"]
    D --> E["__requestRaw<br/>发送 · 202/301/302 处理"]
    E --> F["__postProcess / __check<br/>createException 映射"]
    F --> G["返回 (headers, data)"]
    E --> H["finally: __recordRequestTime(verb)"]
```

`Requester.__init__` 解析 `base_url` 得到 `graphql_url`、`hostname`、`prefix`、`domains`、`scheme`、`port`；默认 `base_url` 对应域集合 `["github.com", "githubusercontent.com"]`，自托管时取主机名与去掉 `api.` 前缀的主机名（F-041）。

## 节流与重定向安全

| 机制 | 实现 | 来源 |
|---|---|---|
| 请求间隔 | `DEFAULT_SECONDS_BETWEEN_REQUESTS = 0.25`；按 `__last_requests` 计算等待 | F-017、F-046 |
| 写间隔 | `DEFAULT_SECONDS_BETWEEN_WRITES = 1.0`；非 GET 请求取请求间隔与写间隔较大值 | F-017、F-046 |
| 计时基准 | `__recordRequestTime(verb)` 在 `finally` 中按请求**结束**时刻记录 | F-046 |
| 202 处理 | GET/HEAD 收到 202 时等待 `PROCESSING_202_WAIT_TIME = 2` 秒后递归重试 | F-017、F-044 |
| 301 跟随 | 校验 scheme 与 hostname 一致，拒绝自指循环重定向，否则提示修正 `base_url` | F-045 |
| 302 跟随 | `follow_302_redirect=True` 时经 `__customConnection` 校验目标；跨主机移除 `Authorization` | F-043、F-045 |
| 主机白名单 | `__assertUrlAllowed()` 限制绝对 URL 主机名与同主机路径前缀 | F-043 |

`__custom_connections` 为 `deque`，`threading.Lock` 保护主连接，`close()` 逐一关闭（F-042）。异步包以 `asyncio.Lock` 与 `niquests.AsyncSession` 替代（F-078）。

## 限流头与零请求读取

| 属性 / 方法 | 网络行为 | 说明 |
|---|---|---|
| `current_rate_limits` | 不发请求 | 按资源聚合已见过的 `x-ratelimit-*` 值，返回 `RateLimitOverview` |
| `get_rate_limits()` | `GET /rate_limit` | 更新全部资源限流表 |
| `oauth_scopes` | 首次访问触发 `GET /rate_limit` | 读取 `X-OAuth-Scopes`；该请求不计限流；App installation token 返回 `None` |
| `rate_limiting` / `rate_limiting_resettime` | 不发请求 | 最近一次响应中的 `(limit, remaining)` 与重置时间 |

来源：`github/Requester.py`、`github/Consts.py`、`github/MainClass.py`（F-020、F-023、F-050）。

## GraphQL 与派生实例

`graphql_query()` 向 `graphql_url` POST `{"query", "variables"}`，响应含 `errors` 时把单条 `NOT_FOUND` 映射为 `UnknownObjectException(404)`，其余走 `createException(400, ...)`（F-051）。另有 `graphql_query_class`、`graphql_node`、`graphql_node_class`、`graphql_named_mutation`、`graphql_named_mutation_class` 六个入口（F-071）。

`withAuth`、`withLazy`、`withApiVersion`、`useCurrentRateLimits` 返回派生 `Requester` 实例以共享限流信息；`injectConnectionClasses()` 与 `injectLogger()` 为测试与宿主提供注入点（F-052）。

## 调试与异常边界

`NEW_DEBUG_FRAME()` / `DEBUG_ON_RESPONSE()` 维护请求/响应帧缓冲；`injectLogger()` 与 `github.enable_console_debug_logging()` 配合排查。异常映射与重试策略见 [07 异常体系与重试](07-errors-and-retry.md)（F-048、F-052）。
