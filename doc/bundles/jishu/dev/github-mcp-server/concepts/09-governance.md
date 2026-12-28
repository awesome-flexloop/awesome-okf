---
type: Concept
title: 企业治理与边界
description: 六类企业控制面、当前治理限制、令牌最佳实践，以及治理文档与当前认证能力之间的口径冲突
tags: [github-mcp-server, governance, enterprise, policy, audit]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 09 企业治理与边界

## 六类控制面

`docs/policies-and-governance.md` 登记了组织与企业可组合使用的六类现有控制机制 [^F075]：

| 控制面 | 作用范围 | 典型位置 |
|---|---|---|
| MCP servers in Copilot 策略 | 禁用后完全阻断受管 Copilot 编辑器访问本服务（远程+本地、所有认证方式） | Enterprise/Org → Policies → Copilot |
| Copilot Editor Preview 策略（临时） | 阻断尚未迁移编辑器通过 OAuth 使用远程服务，不影响本地部署与 PAT | 同上，逐步退役 |
| OAuth App 访问策略 | 第三方宿主以 OAuth 连接时需组织管理员批准 | Org → Settings → Third-party Access → OAuth app policy |
| GitHub App 安装 | 管理员选择安装仓库与权限；仅企业版可企业级安装，OAuth App 仅按组织安装 | Org → Settings → Third-party Access → GitHub Apps |
| PAT 策略 | 可禁用 Classic PAT、限制细粒度 PAT 访问组织资源（默认需组织所有者批准） | 用户/组织/企业 Developer Settings |
| SSO 强制（叠加控制） | OAuth 令牌与 PAT 需关联近期 SSO 登录；不适用于 GitHub App 安装令牌 | Enterprise/Org → SSO settings |

安全基线包括：所有操作要求认证、访问受 GitHub 原生权限模型约束、HTTPS 传输、受 GitHub API 限流约束、底层 API 调用在可用时进入审计日志 [^F076]。

## 当前限制

GitHub 尚未提供单一企业/组织级总开关来阻断全部用户的所有 GitHub MCP 流量，需要按「Copilot 编辑器 + 第三方宿主 OAuth/App + 全宿主 PAT」三条线组合覆盖 [^F077]。MCP 专用审计日志也尚未提供：当前 MCP 流量以普通 API 调用形式出现在标准审计日志中，缺少实时活动连接列表、按工具或宿主应用的细分看板以及逐动作审计视图 [^F077]。

推荐实践是优先使用细粒度 PAT 或 OAuth/GitHub App、设置令牌过期与轮换（文档建议最长 90 天）、按仓库最小授权、定期审查 App 安装与 OAuth 白名单 [^F075] [^F076]。

## V 门勘误：文档口径冲突（F-078）

对抗审查发现 `docs/policies-and-governance.md`（文末标注反映 2025-07 状态）的「Local GitHub MCP Server」小节称本地运行"需要 PAT、由 PAT 策略管理" [^F078]。但同一快照的 `README.md`、`docs/oauth-login.md` 与 `docs/github-app-auth.md` 已明确本地 stdio 支持 PAT、OAuth PKCE 登录与 GitHub App 安装令牌三种认证，且源码 `cmd/github-mcp-server/main.go` 对三者做了互斥校验 [^F078]。

**本包口径**：以 README、认证文档与源码为准；治理文档该处视为历史时点快照，做企业合规评估时需按当前认证面重新核对控制覆盖（尤其是本地 OAuth 与 GitHub App 不受单纯 PAT 策略管束）。完整核验记录见 [事实台账与核验边界](../references/facts-and-verification.md)。

[^F075]: `docs/policies-and-governance.md`「Control Mechanisms」「Security Best Practices」。
[^F076]: `docs/policies-and-governance.md`「Security Principles for Both Modes」。
[^F077]: `docs/policies-and-governance.md`「Current Limitations」。
[^F078]: `docs/policies-and-governance.md`「1. Local GitHub MCP Server」对照 `README.md`「Prerequisites」、`docs/oauth-login.md`、`docs/github-app-auth.md` 与 `cmd/github-mcp-server/main.go`；对抗审查采纳项 V-6。
