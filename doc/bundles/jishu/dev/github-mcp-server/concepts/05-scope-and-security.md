---
type: Concept
title: 作用域过滤与 Lockdown
description: Classic PAT scope 探测与工具隐藏、OAuth 按需挑战、Lockdown 内容过滤与仓库权限缓存，以及三层安全边界
tags: [github-mcp-server, scopes, lockdown, prompt-injection, security]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 05 作用域过滤与 Lockdown

## 三层边界互不替代

理解本服务的安全模型，关键是区分三件事：**认证**（所有操作必须有有效令牌，无匿名写）→ **授权**（由 GitHub 原生权限模型执行，MCP 不能让人访问超出其 API 权限的资源）→ **提示注入内容过滤**（Lockdown，best-effort，不是授权边界）[^F076]。

## Classic PAT：启动时投影工具面

服务器用 Classic PAT（`ghp_`）启动时，向 GitHub API 发起轻量 `HEAD /user` 请求读取 `X-OAuth-Scopes` 响应头，隐藏缺少所需 scope 的工具 [^F029]。作用域存在包含关系：`repo` 含 `public_repo` 与 `security_events`；`admin:org` 含 `write:org` 含 `read:org`；`project` 含 `read:project` [^F030]。

只依赖 `repo`/`public_repo` 的只读工具**始终可见**，因为 GitHub API 不返回 `public_repo` 头且这些工具可用于匿名读取公开仓库；`create_or_update_file` 等写工具在缺 `repo` 时会被隐藏 [^F031]。若范围探测因网络或限流失败，服务器记录 `WARN: failed to fetch token scopes, continuing without scope filtering` 并继续提供全部工具（fail-open）[^F033]。

细粒度 PAT（`github_pat_`）、GitHub App 安装令牌（`ghs_`）与服务器到服务器令牌无 `X-OAuth-Scopes` 头，跳过工具筛选，权限由 API 强制执行 [^F032]。每个工具可定义两项小检查：面向 Classic PAT 的可见性检查，以及面向单次调用的 OAuth 挑战检查（按参数决定，例如写 workflow 文件才追加 `workflow` scope）[^F034]。

## OAuth：按需 Scope Challenge

远程 OAuth 不是预先隐藏工具，而是全部可见、按需申请：调用工具时若令牌缺 scope，返回 `403 Forbidden` 与带所需 scope 的 `WWW-Authenticate` 头，客户端提示用户补充授权后重试 [^F034]。本地 stdio 的 `--oauth-scopes` 则同时约束令牌授权与工具清单，只请求 `repo,read:org` 会隐藏依赖 `gist`、`workflow`、`notifications` 的工具 [^F036]。

## Lockdown：降低不可信内容进入上下文

`--lockdown-mode` / `GITHUB_LOCKDOWN_MODE` / `X-MCP-Lockdown` 仅对**公开仓库**中无 push 权限作者的内容生效：私有仓库不受影响，协作者仍可见自己的内容 [^F043]。`github-actions[bot]` 与 `copilot` 两个受信任机器人账号始终视为安全，避免过滤常规 CI 输出 [^F044]。

不同工具的响应方式不同：`issue_read:get` 与 `pull_request_read:get`、`get_diff`、`get_files`、`get_commits` 在作者无 push 权限时直接报错；`issue_read:get_comments`、`get_sub_issues` 与 `pull_request_read:get_comments`、`get_review_comments`、`get_reviews` 过滤掉相应内容 [^F045]。

实现上 `pkg/lockdown/lockdown.go` 的 `RepoAccessCache` 默认 TTL 20 分钟，以 GraphQL 查询仓库可见性与 viewer login，以 REST `GetPermissionLevel` 判断作者权限（`admin`/`write` 视为有 push 权限）；缓存键按身份 SHA-256 摘要隔离，避免不同调用者的判定互相污染 [^F046]。HTTP 模式下服务端 `--lockdown-mode` 构成只能收紧不能放松的上限 [^F047]。

> **关键提醒**：Lockdown 明确**不是**授权边界。它不改变底层凭据可读可写的内容，被某个工具过滤掉的文本仍可能经其他工具或同一凭据直接调用 GitHub API 获得 [^F043]。真正的权限控制必须落在 PAT/App 权限与组织策略上。

[^F029]: `docs/scope-filtering.md`「How It Works」「Classic vs Fine-Grained Personal Access Tokens」。
[^F030]: `docs/scope-filtering.md`「Scope Hierarchy」。
[^F031]: `docs/scope-filtering.md`「Public Repository Access」。
[^F032]: `docs/scope-filtering.md`「PAT vs OAuth Authentication」「Fine-grained PATs」「GitHub App and Server-to-Server Tokens」。
[^F033]: `docs/scope-filtering.md`「Graceful Degradation」。
[^F034]: `docs/scope-filtering.md`「Scope Checks」「OAuth Scope Challenges (Remote Server)」。
[^F036]: `docs/oauth-login.md`「Scope filtering」与授权 URL 通道优先级。
[^F043]: `README.md`「Lockdown Mode」；`docs/server-configuration.md`「Lockdown Mode」。
[^F044]: `README.md`「Lockdown Mode」trusted bot 例外；`pkg/lockdown/lockdown.go` `trustedBotLogins`。
[^F045]: `README.md`「Lockdown Mode」工具行为列表。
[^F046]: `pkg/lockdown/lockdown.go` `RepoAccessCache`、`defaultRepoAccessTTL`、`WithIdentity`、`checkPushAccess`。
[^F047]: `docs/server-configuration.md`「Lockdown Mode」上界说明。
[^F076]: `docs/policies-and-governance.md`「Security Principles for Both Modes」。
