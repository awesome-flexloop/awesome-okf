---
type: Reference
title: 常量、认证与异常速查
description: PyGithub 默认常量、认证策略、异常映射、分页与重试参数的一页速查表
tags: [pygithub, cheatsheet, constants, auth, exception]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 常量、认证与异常速查

## 默认常量（`github/Consts.py`、`github/Auth.py`）

| 常量 | 值 | 说明 |
|---|---|---|
| `DEFAULT_BASE_URL` | `https://api.github.com` | `Requester` 据此解析 graphql_url 与允许域 |
| `DEFAULT_USER_AGENT` | `PyGithub/Python` | GitHub 要求 User-Agent（F-016） |
| `DEFAULT_TIMEOUT` | `15` | 秒；注释说明 GitHub 曾要求 10 秒内完成请求 |
| `DEFAULT_PER_PAGE` | `30` | 分页默认每页条数 |
| `DEFAULT_SECONDS_BETWEEN_REQUESTS` | `0.25` | 任意相邻请求最小间隔（秒） |
| `DEFAULT_SECONDS_BETWEEN_WRITES` | `1.0` | 写请求最小间隔（秒） |
| `PROCESSING_202_WAIT_TIME` | `2` | 202 GET/HEAD 重试等待（秒） |
| `DEFAULT_JWT_EXPIRY` | `300` | App JWT 默认过期（秒），范围 15–600 |
| `DEFAULT_JWT_ISSUED_AT` | `-60` | JWT `iat` 偏移（秒） |
| `DEFAULT_JWT_ALGORITHM` | `RS256` | App JWT 签名算法 |
| `ACCESS_TOKEN_REFRESH_THRESHOLD_SECONDS` | `20` | installation token 提前刷新阈值 |
| `DEFAULT_SECONDARY_RATE_WAIT` | `60` | 次限流默认退避（秒） |
| `API_VERSION_2022_11_28` / `API_VERSION_2026_03_10` | 字符串常量 | `api_version` 可选值 |

来源：F-016~F-019、F-069。

## 认证决策表

| 身份 | 推荐类 | 入口 | 附加依赖 |
|---|---|---|---|
| PAT / fine-grained token | `Auth.Token` | `Github(auth=...)` | 无 |
| 用户名密码（已弃用） | `Auth.Login` | `Github(auth=...)` | 无 |
| `.netrc` 凭证 | `Auth.NetrcAuth` | `Github(auth=...)` | 无 |
| App JWT（枚举安装） | `Auth.AppAuth` | `GithubIntegration(auth=...)` | `PyGithub[jwt]`（除非给 `sign_func`） |
| App installation token | `Auth.AppInstallationAuth` | `Github(auth=...)` 或 `get_github_for_installation` | `PyGithub[jwt]` |
| App user-to-server token | `Auth.AppUserAuth` | `Github(auth=...)` | `PyGithub[jwt]` |

`Github.__init__` 的 `login_or_token`、`password`、`jwt`、`app_auth` 为 deprecated 参数，统一使用 `auth=`（F-015、F-054~F-059）。

## 异常与状态码映射

| 条件 | 异常类 |
|---|---|
| 401 + `bad credentials` | `BadCredentialsException` |
| 401 + `X-GitHub-OTP: required` | `TwoFactorException` |
| 403 + bad user agent | `BadUserAgentException` |
| 403 + 主/次限流消息 | `RateLimitExceededException` |
| 403 且退避超过 `max_rate_limit_wait` | `RateLimitExceededExceedsMaxWait`（含 `wait`） |
| 404 + `not found` / `no object found` | `UnknownObjectException` |
| 懒对象无 URL 可补全 | `IncompletableObject(400)` |
| 字段类型解析失败 | `BadAttributeException`（独立继承 `Exception`） |
| 其他 API 错误 | `GithubException`（`status` / `data` / `headers` / `message`） |

来源：F-026、F-032、F-048、F-068、F-070。

## 分页与对象速查

| 操作 | 行为 |
|---|---|
| `for x in paginated_list` | 惰性按页拉取 |
| `paginated_list.totalCount` | 首次访问发 `per_page=1` 探测 |
| `paginated_list[0]` / `[:10]` | 按需取到目标索引所在页 |
| `paginated_list.pages()` | 按页迭代，已取页返回浅拷贝 |
| `paginated_list.get_page(n)` | 0 起算直接取第 n 页；GraphQL 不支持 |
| `obj.complete()` / `obj.update()` | 首次补全 / 条件 GET（304 返回 `False`） |
| `obj.raw_data` / `obj.raw_headers` | 原始响应负载与头（可补全对象先触发补全） |

来源：F-031~F-035、F-061~F-064。

## 异步迁移六条

1. `from github import Github` → `from githubasyncio import Github`
2. 触网方法加 `await`（`get_repo()` 仅拼 URL，无需 await）
3. 懒加载属性加 `await`（`await repo.description`）
4. `for` → `async for`
5. `repos[0]` → `await repos.getitem(0)`
6. `with` → `async with`；`lazy=True` 在异步下无效

来源：F-036、F-078、F-080。

## 相关

- 返回：[知识包首页](../index.md)
- [事实台账与核验边界](facts-and-verification.md)
