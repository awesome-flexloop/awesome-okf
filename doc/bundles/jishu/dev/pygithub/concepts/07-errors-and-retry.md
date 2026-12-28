---
type: Concept
title: 异常体系与重试
description: GithubException 层级、createException 状态码映射、GithubRetry 主/次限流退避与 max_rate_limit_wait 上限
tags: [pygithub, exception, retry, rate-limit, backoff]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 07 异常体系与重试

## 异常层级

`github/GithubException.py` 定义完整异常族；`GithubException` 携带 `status`、`data`、`headers`、`message` 四个属性（F-068）：

```
Exception
├── GithubException(status, data, headers, message)
│   ├── BadCredentialsException
│   ├── UnknownObjectException
│   ├── BadUserAgentException
│   ├── RateLimitExceededException
│   │   └── RateLimitExceededExceedsMaxWait  (+ wait 属性)
│   ├── TwoFactorException
│   └── IncompletableObject
└── BadAttributeException(actual_value, expected_type, transformation_exception)
```

`BadAttributeException` 独立继承 `Exception`，由 `_BadAttribute.value` 在解析字段类型不符时抛出（F-026、F-068）。`IncompletableObject(400)` 表示懒对象缺少可补全的 URL（F-032）。

## createException 映射

`Requester.createException(status, headers, output)` 按状态码与消息文本选择具体异常（F-048）：

| 状态码与条件 | 异常类 |
|---|---|
| 401 + 消息 `bad credentials` | `BadCredentialsException` |
| 401 + `X-GitHub-OTP: required` | `TwoFactorException` |
| 403 + 消息以 `missing or invalid user agent string` 开头 | `BadUserAgentException` |
| 403 + 主/次限流消息 | `RateLimitExceededException` |
| 404 + 消息含 `not found` 或 `no object found` | `UnknownObjectException` |
| 其他 | `GithubException`（保留 `message`） |

`isPrimaryRateLimitError()` 匹配 `api rate limit exceeded` 前缀；`isSecondaryRateLimitError()` 匹配 `you have exceeded a secondary rate limit` 前缀及两句重试建议后缀（F-049）。

## GithubRetry 退避策略

`GithubRetry` 继承 `urllib3.util.retry.Retry`，默认 `status_forcelist = 500..599 + [403]`，`allowed_methods = Retry.DEFAULT_ALLOWED_METHODS ∪ {"GET", "POST"}`，`DEFAULT_SECONDARY_RATE_WAIT = 60` 秒（F-069）。`Github.default_retry = GithubRetry()`；`retry=None` 可关闭重试（F-022）。

```mermaid
flowchart TD
    A["403 响应"] --> B{"有 Retry-After 头?"}
    B -->|"是"| C["按 urllib3.Retry.sleep() 等待并重试"]
    B -->|"否"| D["读取响应体 message"]
    D --> E{"isRateLimitError?"}
    E -->|"否"| F["createException 抛出具体异常"]
    E -->|"主限流"| G["backoff = X-RateLimit-Reset - now + 1s"]
    E -->|"次限流"| H["backoff = secondary_rate_wait (60s)"]
    G --> I{"backoff > max_rate_limit_wait?"}
    H --> I
    I -->|"是"| J["抛 RateLimitExceededExceedsMaxWait(wait=backoff)"]
    I -->|"否"| K["取 max(backoff, retry.get_backoff_time()) 后重试"]
```

`max_rate_limit_wait` 默认 `None`（不设上限）；若设置值小于 `secondary_rate_wait`，任何次限流都会直接抛异常而不等待。`RateLimitExceededExceedsMaxWait.wait` 暴露被截断前所需的退避秒数（F-068、F-070）。

## 主动节流与限流观测

异常重试之外，`Requester.__deferRequest()` 以默认 0.25s 请求间隔与 1.0s 写间隔主动节流（F-017、F-046）。`current_rate_limits` 零请求读取已观测值，`get_rate_limits()` 发 `GET /rate_limit` 刷新全资源表（F-050）。

> **实践提示**：捕获顺序应为具体子类 → `GithubException`；`e.status`、`e.data`、`e.headers` 可直接用于构造告警或自定义退避逻辑（F-068）。

## 阅读地图

- 请求管线与 202/301/302 处理：[04 HTTP 层 Requester](04-http-and-requester.md)
- 快速对照表：[常量、认证与异常速查](../references/cheatsheet.md)
