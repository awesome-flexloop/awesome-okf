---
type: Example
title: 首个仓库与 Issue 工作流
description: 使用 Auth.Token 读取仓库、创建 Issue、按具体异常捕获并释放连接的完整示例
tags: [pygithub, example, token, issue, exception]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 首个仓库与 Issue 工作流

## 目标

用最小权限 PAT 完成「取仓库 → 读取已知字段 → 创建 Issue → 捕获 API 异常 → 释放连接」，对应 `README.md` 与 `doc/examples/Exceptions.rst` 的标准用法（F-014、F-021、F-054、F-068）。

## 代码

```python
from github import Auth, Github, GithubException
from github import BadCredentialsException, RateLimitExceededException, UnknownObjectException

auth = Auth.Token("access_token")  # 占位符，勿写入仓库或日志

with Github(auth=auth, per_page=100) as g:
    try:
        repo = g.get_repo("PyGithub/PyGithub")   # 仅构造 URL 句柄 (F-038)
        print(repo.full_name, repo.description)  # 访问属性触发补全 (F-032)
        issue = repo.create_issue(
            title="Found a bug",
            body="Description of the bug",
            assignee=None,                       # 显式清空指派人 (F-028)
        )
        print(issue.number, issue.html_url)
    except UnknownObjectException:
        print("仓库或 Issue 不存在 (404)")
    except BadCredentialsException:
        print("令牌无效或权限不足 (401/403)")
    except RateLimitExceededException:
        print("触及限流，查看 g.current_rate_limits")
    except GithubException as e:
        print(f"其他 API 错误: {e.status} {e.data}")
```

## 逐段解读

1. **`with Github(...) as g`**：`__exit__` 调用 `close()` 释放会话；也可显式 `g.close()`（F-021）。
2. **`per_page=100`**：`PaginatedList` 在 `firstParams` 未指定 `per_page` 且 requester 非默认时注入该值（F-016、F-066）。
3. **`get_repo()` 不发请求**：只按 `/repos/{owner}/{repo}` 构造 `Repository`；首次访问 `full_name` 或 `description` 触发 `GET self._url`（F-032、F-038）。
4. **`assignee=None` 与 `NotSet` 的区别**：`body` 传字符串会被发送；若省略 `assignee` 则为 `NotSet` 并从请求体剔除；显式 `None` 发送 `null`（F-027、F-028）。
5. **异常捕获顺序**：具体子类优先于 `GithubException`；异常对象携带 `status`、`data`、`headers`、`message`（F-048、F-068）。

## 边界

- 本示例未在真实 GitHub 环境执行；令牌权限需覆盖目标仓库 Issue 写权限。
- 403 响应可能先由 `GithubRetry` 按限流消息退避重试，超过重试预算后才由 `createException()` 抛出 `RateLimitExceededException`（F-048、F-070）。

## 相关

- [01 快速上手](../concepts/01-quickstart.md) · [07 异常体系与重试](../concepts/07-errors-and-retry.md)
