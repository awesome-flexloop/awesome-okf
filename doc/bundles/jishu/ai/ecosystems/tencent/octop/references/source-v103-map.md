---
type: Reference
title: "Octop v1.0.3b12 源码地图与变更清单"
description: "Octop 1.0.3b12（commit b734aace，MIT）相对 v1.0.2b5 的版本依赖、仓库布局、模块计数、迁移版本、CLI/API 面、主题/集群/数据面/知识图谱/托管专家/认证/桌面 Electron 与历史 v2 退役的信源登记。"
tags: [octop, source-map, v1.0.3b12, electron, themes, cluster, migration]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-593~F-710（v1.0.3b12，commit b734aace）
  - id: changelog
    resource: /references/source-v1-map.md
    title: 基线轮源码地图（v1.0.2b5，commit e473dd3c）
---

# Octop v1.0.3b12 源码地图与变更清单

本信源登记 Octop 仓库 **v1.0.3b12**（tag `v1.0.3b12`，commit `b734aace0670541a970d3aade6be43621ebaba19`，2026-12-11，MIT）相对基线 **v1.0.2b5**（commit `e473dd3c`）的版本、布局与能力变更。信源路径以仓库内相对路径标注，commit 锚定，不引用本地工作区路径。所有计数为 2026-12-20 对源码工作树的 Glob/Grep/脚本实测（对应 F-593~F-710）。

## 1. 版本与分发面

| 项 | 逐字值 | 信源 |
|---|---|---|
| `src/octop/__init__.py:7` | `__version__ = "1.0.3b12"` | F-593 |
| pyproject `name` / `version` | `octop` / `1.0.3b12` | F-593 |
| description | `Smarter self-hosted AI assistant for multiple users and agents, built on octop-harness` | F-593 |
| requires-python / license | `>=3.12` / `{ text = "MIT" }` | pyproject.toml |
| 构建后端 | hatchling（`hatchling>=1.18`、`hatchling.build`） | pyproject.toml |
| 入口 | `octop = "octop.cli.main:cli"` | pyproject.toml |
| 导入期补丁 | `install_httpx_cidr_no_proxy()`（httpx 0.28 NO_PROXY CIDR，issue #1347） | F-594 |
| 运行时四包 | `octop-harness[all,cubesandbox-native,remote-backends]>=1.0.15`、`octop-memory>=1.0.8`、`octop-gateway>=1.0.7`、`octop-browser>=1.0.1` | F-595 |
| 新增核心依赖 | ldap3、firecrawl-anydoc、tencentcloud-sdk-python、pyotp、webauthn、boto3、python-socks、httpx[socks] | F-596 |
| extras | 6 组：dev、browser、tos、desktop、local-embedding、knowledge-ocr | F-597 |
| Helm chart | version 0.1.0、appVersion `1.0.3b12`、kubeVersion `>=1.25.0-0` | F-600 |

## 2. 仓库布局

顶层目录 14 个：`.cursor`、`.githooks`、`.github`、`.vscode`、`dashboard`、`deploy`、`desktop`、`docs`、`examples`、`fnos`、`plugins`、`scripts`、`src`、`tests`（F-599）。相对 v1.0.2b5 的关键迁移：

- 根 `docker/` 迁入 `deploy/docker/`；`deploy/` 另含 `helm/octop/`（9 个模板）与 `k8s/`（F-600~F-603）。
- `desktop/src/` 由 Go/Wails 改为 Electron 壳（pnpm 12.15.0 + Node >=22.6 + Electron 45），`desktop/portable/` 保留绿色 zip 打包（F-682~F-689）。
- `docs/` 实测 38 个 Markdown（含 `docs/adr/` 3 篇，新增 ADR 003 技能包/知识库 PG 存储）（F-604~F-605）。

## 3. 模块计数（实测）

| 对象 | 计数 | 信源 |
|---|---|---|
| `src/octop/**/*.py` | 781 | F-604 |
| `tests/**/*.py` | 717 | F-604 |
| `src/octop/infra/` 子目录 | 25 | F-606 |
| `src/octop/api/routers/` .py 文件 | 100（含 4 子目录） | F-607 |
| HTTP 装饰器 / WS 装饰器 | 659 / 10 | F-608 |
| `api/app.py` `_RouterMount` 条目 | 78 | F-609 |
| CLI `COMMANDS` 键 | 27 | F-610 |
| `cli/commands/` 命令模块 + 包 | 26 + `doctor/` | F-611 |
| `cli/support/` .py 文件 | 14 | F-612 |
| DB 迁移 SQL 文件 | 56（SQLite 28 + PG 28，001~028） | F-613 |
| 子代理库文件 | zh 273 / en 218 | F-614 |
| 内置专家 library 目录 | 3（default、ops-engineer、tencent-cvm-ops） | F-615 |
| bundled 插件目录 | 0（仅 `__init__.py`，市场远程安装） | F-616 |
| 仓库根 `plugins/` 目录 | 6 | F-617 |
| 连接器目录 | 36（gateway 21 / remote 13 / internal 1 / stdio 1） | F-618 |
| 通道目录 kinds | 12（含 slack、whatsapp、xiaoyi、mqtt） | F-619 |
| 知识库模块 | `infra/knowledge/` 27 文件 | F-646 |
| 数据面后端模块 | `infra/backend/` 18 文件 | F-637 |
| 权限条目 | 59（nav 3 / settings 16 / control 5 / admin 35） | F-662 |
| 桌面端文件 | `desktop/src` 110 文件，`main/` 53 个 .ts | F-684 |

## 4. 迁移与 schema

`src/octop/infra/db/migrations/` 成对 001~028（F-613、F-698），相对 v1.0.2b5 的 v19 新增 020~028：`020_skill_copy_policy`、`021_skill_package_download`、`022_skill_package_shared`、`023_user_groups`、`024_user_group_profile`、`025_user_mfa`、`026_invite_redemptions`、`027_usage_log_preserve_history`、`028_connector_credential_lease`。`migrate.py` 声明版本存 `_schema_version`；`infra/db/` 顶层 11 文件含 `lease.py`、`sqlite_doctor.py`、`probe.py`、`rebind.py`（F-693）。

## 5. CLI 与 API 面

- CLI 27 命令（F-610）：相对 22 命令新增 `cls`、`doctor`、`bridge`、`cloud`、`migrate`（`bridge` 在 v1.0.2b5 之后、`cls`/`cloud`/`doctor`/`migrate` 均为 1.0.3 系列新增）。`doctor` 为包形态（`doctor db` 支持 `--fix`/`--reset` 等），`migrate` 含 `openclaw`/`hermes` 子命令，`cls` 含 `show`/`test`/`config`，`cloud` 含 `import-tccli`（F-656~F-658、F-654）。
- API：100 个路由文件、659 HTTP + 10 WS 装饰器、78 条挂载（F-607~F-609）。新增路由文件见 F-694；`/api/auth` 下挂 auth_mfa、auth_device、auth_oauth、auth_oidc、auth_ldap（F-670）；`/api/admin/themes`、`/api/user-groups`、`/api/users/roles`、`/api/admin/observability`、`/api/cloud`、`/api`（agent-mcp）均进入挂载表（F-671）。

## 6. 子系统新增/变更索引

| 子系统 | 关键符号/文件 | 事实 |
|---|---|---|
| 主题 | `infra/themes.py`、`infra/theme_sync.py`、`api/routers/themes.py`、`config.py:22,691` | F-620~F-628 |
| 集群 | `infra/db/lease.py`（90/30/25s）、`deploy/helm/octop/`、`docs/cluster_CN.md` | F-600~F-602、F-629~F-632、F-639 |
| 数据面 | `infra/backend/adapter.py`（13 kind）、`e2b_compat_sandbox.py`、`resolver.py` | F-633~F-639 |
| 知识图谱/重排 | `infra/knowledge/graph*.py`、`rerank.py`、`api/routers/knowledge_bases.py` | F-640~F-645 |
| 托管专家/迁移 | `infra/agents/managed.py`、`agent_mcp/`、`octop_api.py`、`file_checkpoints.py`、`infra/git/`、`infra/migration/` | F-647~F-659 |
| 认证/分组 | `infra/auth/mfa/`、`infra/auth/ldap/`、`infra/users/groups.py`、`resource_policy.py`、`permissions.py` | F-660~F-672 |
| 可观测/用量/云 | `api/routers/observability.py`、`infra/usage/analytics.py`、`infra/cloud/tencent.py`、`infra/text_assist.py` | F-673~F-677 |
| 桌面 Electron | `desktop/src/package.json`、`main/index.ts`、`main/supervisor/sidecar.ts` | F-682~F-689 |
| History v2 退役 | `infra/history/retire_v2.py`、`config.py:613` | F-690~F-691 |
| 远程备份 | `infra/backup/remote/`（4 kind：webdav/cos/s3/dropbox） | F-692 |
| 服务端扩展 | `infra/extensions.py`（`octop.extensions` 入口组） | F-659 |
| 插件通道 | `infra/gateway/plugin_channels.py`、`plugins/manager.py` 限额 | F-695~F-696 |

## 7. 变更来源

CHANGELOG 覆盖 1.0.3b1~1.0.3b12（2026-10-25 至 2026-12-11），逐条摘要见 F-672、F-678~F-681、F-688、F-691、F-699~F-706；`docs/release-1.0.3_CN.md` 为官方 1.0.3 发布说明（集群化、权限与资源管理、托管专家、云端协同本地执行、OctopBot 内测、其他改动）。本知识包以源码事实为准，CHANGELOG/发布说明标注为文档声称。
