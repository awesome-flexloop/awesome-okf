---
type: Concept
title: "1.0.3 接口面变更：CLI 27 命令、API 659+10、迁移 v28 与 history v2 退役"
description: "Octop 1.0.3b12 全局面：仓库布局迁移（docker→deploy/docker）、CLI 27 命令、100 路由文件/659 HTTP+10 WS/78 挂载、迁移 001~028、history v2 只读导出退役、36 连接器/12 通道、bundled 插件清空与 market 模块。"
tags: [octop, cli, api, migrations, history-v2, connectors, channels, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-593~F-619、F-690~F-710（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图
---

# 1.0.3 接口面变更：CLI 27 命令、API 659+10、迁移 v28 与 history v2 退役

本页汇总 v1.0.3b12 相对 v1.0.2b5 的全局接口面与布局变化，并给出旧文档口径的更新索引。

## 版本与布局

- 版本 `1.0.3b12`（`src/octop/__init__.py:7`、`pyproject.toml:7`），description 仍为 "…built on octop-harness"（F-593）。
- 包导入时调用 `install_httpx_cidr_no_proxy()`（F-594）。
- 运行时四包升级为 `octop-harness[all,cubesandbox-native,remote-backends]>=1.0.15`、`octop-memory>=1.0.8`、`octop-gateway>=1.0.7`、`octop-browser>=1.0.1`（F-595）；核心依赖新增 ldap3、firecrawl-anydoc、tencentcloud-sdk-python、pyotp、webauthn、boto3、python-socks、httpx[socks]（F-596）；extras 6 组（新增 tos）（F-597）。
- 顶层目录 14 个：根 `docker/` 迁入 `deploy/docker/`，新增 `deploy/`（docker/helm/k8s）与 `examples/`（F-599、F-603）。
- `src/octop` 下 .py 781 个、`tests` 下 .py 717 个、`docs/**/*.md` 38 个（含 3 篇 ADR）（F-604）。
- `infra/` 子目录 25 个（F-606）。

## CLI：27 命令

`src/octop/cli/registry.py` 的 `COMMANDS` 实测 27 键（F-610）：

```text
memory, init, run, service, config, cls, user, agent, chats, channel, cron,
provider, models, skills, admin, captcha, version, completion, update, clean,
backup, doctor, bridge, acp, plugin, cloud, migrate
```

相对 v1.0.2b5 的 22 命令新增 5 个（F-610、F-611）：

| 命令 | 形态 | 关键子命令/选项 | 事实 |
|---|---|---|---|
| `cls` | group | show / test / config（`--access-type` Agent\|Langfuse、`--internal/--public`） | F-658 |
| `doctor` | 包（`doctor/db.py`） | `doctor db`：`--full`、目标路径、`--fix`、`--reset`、`--yes` | F-656 |
| `bridge` | 模块 | 管理远程 Octop 桥接对端 | F-610 |
| `cloud` | group | `import-tccli`（profile、`--user`、`--json`、`--quiet`） | F-657 |
| `migrate` | group | `openclaw` / `hermes`（`--from`/`--agent`/`--user`/`--skip`/`--overwrite`/`--dry-run`） | F-654 |

`cli/commands/` 实测 26 个命令模块 + `doctor/` 包；`cli/support/` 实测 14 个 .py，新增 `channel_bind.py` 与 `channel_form.py`（F-611、F-612）。CHANGELOG 1.0.3b11 记载命令行可配置、绑定和诊断消息渠道（`CHANGELOG.md:27` 文档声称）。

## HTTP API：100 文件、659+10、78 挂载

- `src/octop/api/routers/` 实测 100 个 .py 文件（含 browser/chat/desktop/mobile 4 子目录）（F-607）。
- 全部 `@router.(get|post|put|patch|delete)` 实测 659 处，`@router.websocket` 10 处（F-608）。
- `api/app.py` 的 `_RouterMount(...)` 条目实测 78 条（F-609、F-708）。
- 新增路由文件清单见 F-694；`/api/auth` 下挂 `auth_mfa`、`auth_device`、`auth_oauth`、`auth_oidc`、`auth_ldap`（F-670）；`/api/admin/themes`、`/api/user-groups`、`/api/users/roles`、`/api/admin/observability`、`/api/cloud`、`/api`（tag `agent-mcp`）进入挂载表（F-671）。

与 v1.0.2b5 基线的对照（旧文 [20 章](20-api-cli-surface.md) 保留历史口径）：

| 项 | v1.0.2b5 | v1.0.3b12 |
|---|---|---|
| CLI 命令 | 22 | 27 |
| router 挂载 | 60 | 78 |
| HTTP 装饰器 | 472 | 659 |
| WS 装饰器 | 9 | 10 |
| 迁移最大版本 | 019 | 028 |

## 数据库迁移：001~028

`src/octop/infra/db/migrations/` 实测 56 个 SQL = SQLite 28 + PG 28（F-613）。020~028 为 v1.0.3 系列新增（F-698）：

`020_skill_copy_policy`、`021_skill_package_download`、`022_skill_package_shared`、`023_user_groups`、`024_user_group_profile`、`025_user_mfa`、`026_invite_redemptions`、`027_usage_log_preserve_history`、`028_connector_credential_lease`（各含 `.sql` 与 `.pg.sql`）。

`infra/db/` 顶层 11 个 .py 文件，新增 `lease.py`、`sqlite_doctor.py`、`probe.py`、`rebind.py`（F-693）。

## History v2 退役

`src/octop/infra/history/` 实测 12 个 .py 文件（F-690）：`retire_v2.py` docstring 逐字 "One-time, read-only export of the retired versioned history archive."；常量 `ARCHIVE_NAME = "history_v2.sqlite"`（:32）、`MARKER_NAME = "history_v2.required"`（:33）；函数 `has_history_v2`（:36）、`migrate_history_v2`（:40）——以只读方式打开归档，要求控制面为 SQLite，并在任何 agent 写入新历史或裁剪 checkpoint 祖先之前迁移。`config.py:613` 定义 `_warn_retired_history_config()`（F-691）。

CHANGELOG 1.0.3b5 逐字记载「下线 history v2，启动时把已有归档迁回原有历史表」（F-691）。旧文 [16 章](16-history-trajectory.md) 的 history v2 设计仅作 v1.0.2b5 历史口径。

## 连接器与通道

- 连接器目录 36 项（F-618）：mcp_mode gateway 21 / remote 13 / internal 1 / stdio 1；auth_kind api_key 14 / custom_fields 9 / personal_token 7 / oauth2 5 / imap_app_password 1；category office 10 / knowledge 9 / professional 6 / travel 5 / media 3 / productivity 2 / self_hosted 1。较 v1.0.2b5 的 25 项新增项含 tencent-ima、tencent-lexiang、tencent-weiyun、ragflow、weknora、dify、github、gitea、kdocs、eastmoney-mxds、cnb、wps-knowledgebase（逐字全量清单见 F-618）。CHANGELOG 1.0.3b5/b8/b9 记载 ragflow、GitHub、Gitea、金山文档、WPS 知识库、CNB、东方财富妙想（F-699、F-678、F-679）。
- 通道 kinds 12 项（F-619）：weixin、qq、wecom、feishu、yuanbao、dingtalk、telegram、discord、slack、whatsapp、xiaoyi、mqtt；较 v1.0.2b5 新增 slack、whatsapp、xiaoyi、mqtt。`catalog.py` 的 `_ALIASES` 含 slack/whatsapp 字段映射，`BUILTINS = frozenset(k.value for k in ChannelKind)`（:23）。CHANGELOG 1.0.3b8 记载新增 Slack 与双模式 WhatsApp 渠道（F-678）；发布说明另提 OctopBot 内测通道（`docs/release-1.0.3_CN.md` 文档声称）。
- 插件通道：`infra/gateway/plugin_channels.py` 把 `kind: channel` 插件的 `PluginContext.channel()` 注册在 boot/reload 时应用到 octop_gateway（F-695）。

## 插件与市场

- `infra/agents/plugins/bundled/` 仅 `__init__.py`；`seed.py` docstring 逐字 "The in-tree catalog is empty. New plugins install from the remote market ZIP."（F-616）。
- 根 `plugins/` 6 个目录：bilibili-anime、demo-greeting-skill、demo-toolkit、demo-turn-logger、demo-ui-card、server-status（F-617）。
- `infra/market/` 8 个 .py 文件：__init__、errors、experts、http、install、normalize、plugins、source（F-697）。
- 插件管理器限额（F-696）：`_MAX_PLUGIN_ARCHIVE_BYTES = 100 * 1024 * 1024`（:63）、`_MAX_PLUGIN_ZIP_ENTRIES = 2_000`（:64）、`_MAX_PLUGIN_MEMBER_BYTES = 64 * 1024 * 1024`（:66）、`_MAX_PLUGIN_COMPRESSION_RATIO = 100.0`（:67）。
- 专家 library 3 个（default、ops-engineer、tencent-cvm-ops）（F-615）；子代理库文件 zh 273 / en 218（F-614）。CHANGELOG 1.0.3b3 记载内置专家并入专家市场；1.0.3b6 记载专家市场默认打开「精选」，书签标出 22 个专家模板（`CHANGELOG.md:116,212` 文档声称）。

## 远程备份与服务端扩展

- 远程备份：`infra/backup/remote/` 11 个 .py 文件，`BACKUP_REMOTE_KINDS = frozenset({"webdav","cos","s3","dropbox"})`（F-692）；CHANGELOG 1.0.3b8 记载新增 WebDAV、腾讯云 COS、S3 远程备份目标（F-678）。
- 服务端扩展：`infra/extensions.py` 入口组 `octop.extensions`，钩子 `on_startup`/`on_shutdown`/`configure_app`/`public_paths`（F-659）；CHANGELOG 1.0.3b8 记载支持通过 `octop.extensions` 安装扩展包（`CHANGELOG.md:89` 文档声称）。

## 旧文档口径更新索引

| 旧文档 | v1.0.2b5 口径 | v1.0.3b12 新口径 |
|---|---|---|
| 04-db-di | schema v19 | 迁移至 028（v28），PG 存技能包/知识库/专家记忆 |
| 07-connector-system | 25 连接器 | 36 连接器 |
| 08-knowledge-rag | 仅向量检索 | 增加知识图谱与重排序（25 章） |
| 11-agent-marketplace | library 18 专家、子代理 zh272/en217 | library 3、子代理文件 zh273/en218、市场 22 模板 |
| 13-plugin-system | bundled 26 插件 | bundled 空，市场远程安装；新增插件通道 |
| 15-backup-and-storage | 存储 10 kind | 可解析 13 kind + 远程备份 4 kind（24 章） |
| 16-history-trajectory | history v2 不可逆服务 | 1.0.3b5 下线并只读迁回 |
| 17-users-auth-security | 26 权限 | 59 权限 + MFA/Passkey/LDAP + 用户组（27 章） |
| 19-dashboard-frontend | 固定 Dashboard | 可插拔主题（22 章） |
| 20-api-cli-surface | CLI 22、60 挂载、472+9 | CLI 27、78 挂载、659+10 |
| 21-packaging-deployment | Go/Wails 桌面、根 docker/ | Electron 壳（29 章）、deploy/docker 与 Helm（23 章） |

## 相关文档

- [Octop v1.0.3b12 源码地图](../references/source-v103-map.md)
- [23 集群化部署](23-cluster-deployment.md) · [24 存储后端扩容](24-storage-backends-e2b.md) · [26 托管专家与迁移](26-managed-experts-migration.md) · [27 认证与授权纵深](27-auth-groups-mfa.md) · [29 桌面端 Electron](29-desktop-electron.md)
