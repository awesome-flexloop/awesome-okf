---
type: Example
title: GitHub App 安装令牌接入
description: 对比 AppAuth + GithubIntegration、AppInstallationAuth 与 AppUserAuth 三条认证路径及刷新语义
tags: [pygithub, example, github-app, jwt, installation]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# GitHub App 安装令牌接入

## 目标

把 GitHub App 的私钥认证转换为可操作仓库对象的 `Github` 实例，并理解三条路径的适用边界（F-055~F-059）。

## 路径 A：AppAuth + GithubIntegration（枚举安装）

```python
from github import Auth, GithubIntegration

auth = Auth.AppAuth(app_id="Iv1.0123456789abcdef", private_key=private_key)
gi = GithubIntegration(auth=auth)
for installation in gi.get_installations():
    print(installation.id)
installation = gi.get_installations()[0]
g = installation.get_github_for_installation()
print(g.get_repo("user/repo").name)
```

`AppAuth` 以 RS256 签发 JWT（默认 300 秒过期、`iat` 偏移 -60 秒），需要 `PyGithub[jwt]`；App 级 JWT 仅能调用有限端点，枚举安装与换取安装令牌走 `GithubIntegration`（F-008、F-018、F-056）。

## 路径 B：AppInstallationAuth（自动刷新）

```python
from github import Auth, Github

app_auth = Auth.AppAuth(123456, private_key)
auth = app_auth.get_installation_auth(installation_id, token_permissions)
g = Github(auth=auth)
print(g.get_repo("user/repo").name)
```

或等价地通过 `GithubIntegration`：

```python
g = gi.get_github_for_installation(installation_id, token_permissions)
```

`AppInstallationAuth` 实现 `WithRequester`；`Requester.__init__` 自动注入自身，`token` 属性在 `expires_at - 20s` 前自动刷新 installation access token（F-057、F-059）。

## 路径 C：AppUserAuth（代表用户）

```python
g0 = Github()
app = g0.get_oauth_application(client_id, client_secret)
token = app.get_access_token(code)                 # 一次性 code
auth = app.get_app_user_auth(token)
g = Github(auth=auth)
```

用户访问令牌 8 小时过期、refresh token 6 个月过期；`AppUserAuth` 在访问 `token` 时自动刷新，务必保存 `refresh_token`（F-058）。

## 决策要点

| 场景 | 选择 |
|---|---|
| 管理 App 安装、读取安装列表 | `Auth.AppAuth` + `GithubIntegration` |
| 以某个安装身份操作仓库/Issue/PR | `Auth.AppInstallationAuth`（或 `get_github_for_installation`） |
| 代表具体用户执行操作 | `Auth.AppUserAuth` |
| CI/个人脚本 | `Auth.Token`（最小权限 PAT） |

## 安全边界

`Auth.mask_authentication()` 在日志层脱敏 `Authorization` 头；`AppAuth` 需要真实私钥，示例中的 `private_key` 与 `app_id` 为占位符，不得写回仓库（F-053、F-060）。本示例未实机运行。

## 相关

- [05 认证策略](../concepts/05-authentication.md)
- [事实台账](../references/facts-and-verification.md) F-053~F-060
