---
type: Concept
title: 快速上手
description: PyGithub 安装选项、认证与首个请求、上下文管理、GHES 接入、调试日志与脱敏行为
tags: [pygithub, quickstart, install, authentication, ghes]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 01 快速上手

## 安装

```bash
pip install PyGithub                 # requests 基础版
pip install PyGithub[niquests]       # 启用 niquests 传输
pip install PyGithub[encryption]     # 创建/更新 secrets
pip install PyGithub[jwt]            # App 私钥签名
```

安装 `niquests` 后它优先于 `requests` 生效；`encryption` 提供 `pynacl>=1.4.0`，`jwt` 提供 `pyjwt[crypto]>=2.4.0`（F-007、F-008）。运行依赖 `requests>=2.14.0` 与 `urllib3>=1.26.0`（F-006）。

## 第一条请求

上游 `README.md` 的标准示例：`Auth.Token` 构造认证对象 → `Github(auth=auth)` 创建入口 → `g.get_user().get_repos()` 遍历仓库 → `g.close()` 释放连接（F-014、F-016）。

```python
from github import Auth, Github

auth = Auth.Token("access_token")
g = Github(auth=auth)
for repo in g.get_user().get_repos():
    print(repo.name)
g.close()
```

GitHub Enterprise Server 通过 `base_url` 指定 API 根路径：`Github(base_url="https://{hostname}/api/v3", auth=auth)`。`Requester` 会据此解析 `graphql_url`、主机名、前缀与允许域集合（F-041）。

`Github` 支持上下文管理，`with Github(auth=auth) as g:` 退出时调用 `close()`（F-021）。

## 入口参数速览

`Github.__init__` 共 16 个参数，其中前 4 个（`login_or_token`、`password`、`jwt`、`app_auth`）为 deprecated 认证参数，建议统一使用 `auth=`（F-015、F-022）：

| 类别 | 参数与默认值 |
|---|---|
| 认证 | `auth: Auth \| None = None`（替代 4 个 deprecated 参数） |
| 端点 | `base_url = "https://api.github.com"`、`api_version = None` |
| 传输 | `timeout = 15`、`user_agent = "PyGithub/Python"`、`per_page = 30`、`verify = True`、`pool_size = None` |
| 节流与重试 | `seconds_between_requests = 0.25`、`seconds_between_writes = 1.0`、`retry = Github.default_retry`（`GithubRetry()`） |
| 对象行为 | `lazy = False` |

`api_version` 参数说明提示：部分 PyGithub 方法可能在该实现不支持指定版本时降级；`Consts.py` 同时声明 `2022-11-28` 与 `2026-03-10` 两个版本常量（F-019、F-022）。

## 日志与脱敏

`github/__init__.py` 建立名为 `github` 的 logger 并挂 `NullHandler`；提供 `set_log_level(level)` 与 `enable_console_debug_logging()` 两个入口（F-014）。

认证对象实现 `mask_authentication(headers)` 供日志层替换 `Authorization` 头：`Auth.Token._masked_token` 返回 `"token (oauth token removed)"`（F-053、F-060）。`Requester` 另提供 `injectLogger()` 与 `NEW_DEBUG_FRAME()` / `DEBUG_ON_RESPONSE()` 帧缓冲用于底层请求排查（F-052）。

> **实践提示**：上行文档给出日志脱敏机制，但生产系统写入外部日志前仍应自行验证脱敏生效；本包未实机运行日志输出（见 [事实台账](../references/facts-and-verification.md) 核验边界）。

## 能力边界速查

| 想做的事 | 推荐入口 |
|---|---|
| 查询当前限流（不发请求） | `g.current_rate_limits` 或 `g.rate_limiting` |
| 拉取全部资源限流 | `g.get_rate_limit()` |
| 查看令牌 OAuth scopes | `g.oauth_scopes`（首次访问触发 `GET /rate_limit`） |
| 按 ID 或全名取仓库 | `g.get_repo("owner/repo")`（仅构造 URL 句柄） |
| 搜索资源 | `g.search_repositories` / `search_users` / `search_issues` / `search_code` / `search_commits` / `search_topics` |
| 访问尚未支持的端点 | 对象暴露 `requester` 属性，可调用 `requestJsonAndCheck` |

上述限流、搜索与 `requester` 入口见 `github/MainClass.py` 与 `github/GithubObject.py`（F-023、F-047、F-050）。

## 下一步

- 理解 `get_repo()` 为何「取对象不发请求」：[02 对象模型](02-object-model.md) → [03 懒加载](03-lazy-loading.md)
- 选择认证策略：[05 认证策略](05-authentication.md)
- 可直接运行的完整示例：[首个仓库与 Issue 工作流](../examples/first-repo-and-issues.md)
