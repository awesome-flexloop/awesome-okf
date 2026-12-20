---
type: Concept
title: "认证与授权纵深：TOTP/Passkey、用户组与 59 条权限"
description: "Octop 1.0.3 安全模型：MFA 三方法（TOTP/WebAuthn/恢复码 10 个，5 次锁定 900 秒）、WebAuthn 设置与 RP 校验、LDAP、8 类资源分组可见性、5 个资源策略键、59 条权限分布与认证路由挂载。"
tags: [octop, mfa, totp, passkey, webauthn, ldap, user-groups, permissions, rbac, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-660~F-672、F-699、F-700（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 认证/分组
---

# 认证与授权纵深：TOTP/Passkey、用户组与 59 条权限

v1.0.2b5 的安全面为 26 条权限、SSO 4 provider、验证码 7 provider。v1.0.3 系列新增 MFA（TOTP/Passkey/恢复码）、LDAP 登录、用户组资源可见性、资源策略键，并把权限目录扩展到 59 条。

## MFA：三种方法

`src/octop/infra/auth/mfa/` 共 7 个文件：__init__.py、reauth.py、recovery.py、service.py、settings.py、totp.py、webauthn.py（F-663）。

`service.py`（F-664）：

| 项 | 值 |
|---|---|
| `MfaMethod` | `Literal["totp", "webauthn", "recovery"]`（:27） |
| `Amr` | `Literal["password", "ldap"]`（:28） |
| `MFA_MAX_ATTEMPTS` | 5（:30） |
| `MFA_LOCKOUT_SECONDS` | 900（:31） |
| `MfaService` | :34 |

`totp.py`（F-665）：`PENDING_TTL_SECONDS = 600`（:15）、`TOTP_VALID_WINDOW = 1`（:16，±1 步）；函数 `generate_secret`（:19）、`seal_secret`（:23）、`open_secret`（:27）、`otpauth_uri`（:35，issuer 默认 `"Octop"`）、`verify_code`（:44）、`begin_enroll`（:70）、`confirm_enroll`（:90）、`verify_for_user`（:115）。

`recovery.py`（F-666）：`RECOVERY_CODE_COUNT = 10`（:11），`generate_codes`（:21）、`normalize_code`（:25）、`codes_match`（:29）、`issue_codes`（:33）、`try_spend_code`（:41）。

`webauthn.py`（F-667）：`CHALLENGE_TTL_SECONDS = 300`（:38）、`RP_NAME = "Octop"`（:39）、`_USER_HANDLE_NAMESPACE = b"octop.webauthn.user_handle.v1:"`（:40）；`_stable_user_handle`（:47）、`registration_options`（:65）。

`settings.py`（F-668）：`SETTINGS_KEY = "webauthn.settings"`（:16）、`_LOOPBACK_RP_HOSTS = frozenset({"localhost"})`（:19）；`load_webauthn_config`（:53）、`passwordless_login_enabled`（:77）、`load_view`（:87）、`save_settings`（:103）、`passkey_block_reason`（:149）、`assert_origin_allowed`（:185）。文件另含 `_reject_ip_rp_id`（:30），拒绝 IP 字面量作为 RP ID。

CHANGELOG 1.0.3b2 记载账号支持 TOTP 与 Passkey：二次验证、无密码登录和恢复码；同版变更条目记载通行密钥登录默认关闭，需在应用设置里打开（F-699、`CHANGELOG.md:228` 文档声称）。数据库迁移 `025_user_mfa` 新增 MFA 表（F-698）。

## LDAP 与企业登录

`src/octop/infra/auth/ldap/` 共 5 个文件：__init__.py、client.py、config.py、service.py、throttle.py（F-669）；`docs/ldap.md` 存在。`Amr` 的 `"ldap"` 取值表明 LDAP 是独立认证来源（F-664）。CHANGELOG 1.0.3b3 记载可预建 LDAP 账号（F-700）。

认证路由新增 5 个文件并全部挂载到 `/api/auth`（F-670、`src/octop/api/app.py:359-365`）：`auth_mfa.py`、`auth_device.py`、`auth_oauth.py`、`auth_oidc.py`、`auth_ldap.py`。

## 用户组：8 类资源的可见性

`src/octop/infra/users/groups.py` 定义 8 个资源类型（F-660）：

`RESOURCE_SKILL_PACKAGE`、`RESOURCE_KNOWLEDGE_BASE`、`RESOURCE_CONNECTOR`、`RESOURCE_MODEL`、`RESOURCE_STORAGE_BACKEND`、`RESOURCE_PLUGIN`、`RESOURCE_BRIDGE`、`RESOURCE_EXPERT`（:15-24）；`RESOURCE_TYPES = frozenset(...)`（:26-36）；可见性常量 `VISIBILITY_ALL="all"`、`VISIBILITY_GROUPS="groups"`、`VISIBILITY_OWNER="owner"`（:39-41）。

函数 `model_resource_key`（:46）、`model_ref_allowed`（:50）、`group_visibility_sql`（:73）、类 `GroupAccess`（:95）、`expert_visible_to`（:243）、`empty_group_access`（:267）、`group_access_by_group`（:353）（F-660）。

发布说明描述：专家、技能包、知识库、连接器、云端协同等用户级资源，以及模型、存储后端、插件等系统级资源，都可绑定用户分组，资源可见范围限制在该分组内（F-702 引用 `docs/release-1.0.3_CN.md`）。数据库迁移 `023_user_groups`、`024_user_group_profile` 对应（F-698）；路由 `/api/user-groups` 与 `/api/users/roles` 进入挂载表（F-671）。

## 资源策略与角色

`src/octop/infra/users/resource_policy.py` 定义 5 个策略键（F-661）：

| 常量 | 值 |
|---|---|
| `POLICY_WORKSPACE_ROOT_DIR` | `"workspace_root_dir"`（:22） |
| `POLICY_TOKEN_QUOTA` | `"token_quota"`（:23） |
| `POLICY_MAX_AGENTS` | `"max_agents"`（:24） |
| `POLICY_ALLOWED_BACKEND_TYPES` | `"allowed_backend_types"`（:25） |
| `POLICY_DEFAULT_BACKEND_TYPE` | `"default_backend_type"`（:26） |

`FALLBACK_BACKEND_TYPE = "local_shell"`（:30）；`_BACKEND_POLICY_TYPE_SET` 与别名 `{"shell": "local_shell"}`（:50-51）；函数 `workspace_root_dir_of`（:78）、`effective_workspace_root_dir`（:88）、`token_quota_of`（:95）、`max_agents_of`（:109）（F-661）。发布说明称角色可限制功能模块与页面，并配置资源使用策略（如对话 Token 上限、可创建专家数量）（F-702）。

## 权限目录：59 条

`src/octop/infra/users/permissions.py` 的 `PERMISSIONS` 字典实测 59 个 `_p(...)` 条目（F-662）：

| 分类 | 数量 |
|---|---|
| nav | 3 |
| settings | 16 |
| control | 5 |
| admin | 35 |

模块 docstring 声明：权限是模块键（如 `"browser"`、`"users"`），拥有键即授予该模块管理页与写/配置动作；读访问与对话内 agent 使用不设门禁；`admin` 绕过全部；分类与 dashboard 导航组一致（settings/control/admin），`nav` 为可单独授予的无分组页（对话不设门禁）；admin 键可带 `page` 供按页/Tab 分组（F-662）。`PermissionDef` 字段含 `key`、`category`、`label_zh`、`label_en`、`page`、`page_zh`、`page_en`、`extra_tabs`、`assignable`（:26-38）。可见条目含 `experts`、`tasks`、`token_usage`、`skills`、`skill_builtin`、`skill_market`、`subagents`、`tools`、`agent_plugins`、`mbti`、`memory`、`channels`、`connectors`、`connector_enabled`、`connector_builtin`、`connector_custom`、`skill_packages`、`knowledge_bases`、`bridge`、`terminal`、`browser`、`cloud`、`desktop`、`mobile`、`users`、`user_roles`、`user_groups`、`sso` 及其 5 个 provider 子权限、`app_config`、`providers`、`ollama_models`、`onnx_models`、`storage_backends`、`memory_defaults`、`plugins`、`plugin_market`、`security` 及其 5 个子权限、`admin_console`、`envs`、`search`、`knowledge_settings`、`model_generation`、`model_decision`、`voice`、`observability`、`backup`、`tls`、`update`、`captcha` 等（F-662）。

## 安全加固条目（文档声称）

- CHANGELOG 1.0.3b1：密钥改为加密保存，旧明文仍能读出；插件上传和解压限制体积（F-672）。
- CHANGELOG 1.0.3b11：限制工作区路径和共享专家资源导出，减少未登录时可见的服务信息；更新 MCP 连接器配置时保留已保存的密钥，避免被脱敏占位符覆盖（F-672）。

## 相关文档

- [17 用户、RBAC、SSO 与验证码](17-users-auth-security.md)（v1.0.2b5 基线）
- [23 集群化部署](23-cluster-deployment.md)
- [30 API/CLI/迁移版本变更](30-v103-surface-changes.md)
