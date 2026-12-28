---
type: Concept
title: 认证策略
description: 七种 Auth 实现、JWT 签名与自动刷新、WithRequester 协议、日志脱敏与 GitHub App 入口选择
tags: [pygithub, auth, token, jwt, github-app, netrc, oauth]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 05 认证策略

`github/Auth.py` 把认证建模为 `Auth` 抽象基类，统一暴露 `token_type`、`token`、`authentication(headers)`、`mask_authentication(headers)` 与 `_masked_token`（F-053）。

## 七种具体策略

| 类 | 遗产 / 协议 | 认证头与关键行为 |
|---|---|---|
| `Auth.Token` | `Auth` | `Authorization: token <token>`，用于 PAT / fine-grained token（F-054） |
| `Auth.Login` | `HTTPBasicAuth` | 用户名 + 密码，GitHub 已弃用密码认证（F-054） |
| `Auth.NetrcAuth` | `HTTPBasicAuth` + `WithRequester` | 从 `.netrc` 读取 machine/login/password（F-055、F-059） |
| `Auth.AppAuth` | `JWT` | 以 app_id + 私钥或 `sign_func` 签发 JWT（F-056） |
| `Auth.AppAuthToken` | `JWT` | 直接使用已有 JWT 字符串（F-055） |
| `Auth.AppInstallationAuth` | `Auth` + `WithRequester` | 换取并自动刷新 installation access token（F-057） |
| `Auth.AppUserAuth` | `Auth` + `WithRequester` | 代表用户访问并自动刷新 user access token（F-058） |

另有 `JWT` 与 `JwtSigner` 辅助类负责签名（F-055）。

## JWT 与 App 认证参数

`Auth.AppAuth` 接受 `app_id`（推荐 client ID，也支持数字 app ID）与 `private_key`（PEM 字符串或生成器）或 `sign_func`（二选一）；JWT 常量（F-018、F-056）：

| 常量 | 值 |
|---|---|
| `DEFAULT_JWT_ALGORITHM` | `"RS256"` |
| `DEFAULT_JWT_EXPIRY` | `300` 秒（范围 15–600） |
| `DEFAULT_JWT_ISSUED_AT` | `-60` 秒（抵御时钟漂移） |
| `ACCESS_TOKEN_REFRESH_THRESHOLD_SECONDS` | `20` 秒 |

`create_jwt()` 生成含 `iat`、`exp`、`iss` 的 payload 并调用签名函数；使用私钥签名需要 `PyGithub[jwt]`（F-008、F-056）。

## 自动刷新与 WithRequester

`WithRequester` 定义于 `github/Requester.py` 末尾，提供 `requester` 属性与 `withRequester(requester)`，供 `AppInstallationAuth`、`AppUserAuth`、`NetrcAuth` 复用（F-059）。`Requester.__init__` 在发现 `isinstance(auth, WithRequester)` 时自动调用 `auth.withRequester(self)`（F-041）。

- **`AppInstallationAuth.withRequester()`**：用 `AppAuth` 构造 `GithubIntegration`；`token` 属性在 `expires_at - 20s` 之前自动调用 `get_access_token(installation_id, permissions=...)` 刷新（F-057）。
- **`AppUserAuth`**：持有 `refresh_token`，访问 `token` 时自动刷新；官方文档记录用户访问令牌 8 小时过期、refresh token 6 个月过期（F-058）。

## 入口选择：Auth 决定能力维度

`doc/examples/Authentication.rst` 明确区分三条 App 相关路径：

```mermaid
flowchart LR
    A["Auth.AppAuth<br/>JWT 签名"] --> B["GithubIntegration<br/>App 级枚举与安装管理"]
    A --> C["AppAuth.get_installation_auth(id)<br/>→ AppInstallationAuth"]
    B --> D["get_github_for_installation(id)<br/>→ Github"]
    C --> E["Github(auth=AppInstallationAuth)"]
    D --> F["仓库/Issue/PR 等对象图"]
    E --> F
```

GitHub App JWT 只能调用有限端点；要操作仓库资源，须经 `GithubIntegration` 或 `AppInstallationAuth` 换取 installation token（F-055、F-057）。`MainClass` 的 4 个 deprecated 认证参数（`login_or_token`、`password`、`jwt`、`app_auth`）会发出 `DeprecationWarning`，应统一使用 `auth=`（F-015）。

## 脱敏

`mask_authentication(headers)` 在日志层替换 `Authorization`；`Auth.Token._masked_token` 返回固定字符串 `"token (oauth token removed)"`（F-053、F-060）。详见 [01 快速上手](01-quickstart.md) 的日志说明与 [GitHub App 安装令牌接入](../examples/app-installation-auth.md) 示例。
