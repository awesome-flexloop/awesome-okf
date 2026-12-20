---
type: Concept
title: "可观测性、用量四视图与云工作台"
description: "Octop 1.0.3 运维面：CLS/Langfuse 可观测路由与设置、usage analytics 四函数与 128k 上下文/364 天日历、腾讯云 CVM 凭证存储与 16 并发区域枚举、text_assist 与 provider 删除保护。"
tags: [octop, observability, cls, langfuse, usage, tencent-cloud, cvm, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-673~F-677、F-678、F-679、F-681、F-701（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 可观测/用量/云
---

# 可观测性、用量四视图与云工作台

v1.0.3 系列补齐企业运维面：腾讯云 CLS（AgentObs）可观测接入、Token 用量四视图、腾讯云 CVM 云主机页，以及表单/对话的 AI 润色。本文按模块整理源码事实。

## 可观测性：Langfuse 与腾讯云 CLS

`src/octop/api/routers/observability.py` 提供两组配置路由（F-673）：

| 方法 | 路径（挂载于 `/api/admin/observability`） | 处理器行号 |
|---|---|---|
| GET | `/langfuse` | 234 |
| PUT | `/langfuse` | 242 |
| POST | `/langfuse/test` | 257 |
| GET | `/cls` | 273 |
| PUT | `/cls` | 285 |
| GET | 生效 CLS 配置 | 317-320 |

请求/响应模型含 `LangfuseConfigResponse`、`LangfuseConfigBody`、`LangfuseTestBody`、`ClsTopicItem`、`ClsApplicationItem`、`ClsConfigResponse`（:59）、`ClsConfigBody`（:80）、`ClsListApplicationsBody`、`ClsApplicationListResponse`、`ClsCreateApplicationBody`、`ClsCreateApiKeyBody`、`ClsApiKeyResponse`、`ClsTestBody`、`ClsProbeResponse`（:184）（F-673）。底层设置在 `src/octop/infra/agents/settings/cls_observability.py` 与 `langfuse.py`（F-673）。

CLI 侧新增 `octop cls`：group（`cli/commands/cls.py:42`）含 `show`（:103）、`test`（:113）、`config`（:254），`config` 选项含 `--access-type` Choice(["Agent","Langfuse"])、`--internal/--public`（:286-289）（F-658）。CHANGELOG 1.0.3b8 记载新增腾讯云 CLS（AgentObs）可观测接入（F-678）；1.0.3b12 记载命令行配置 CLS 时默认把配置写到本机，供下次启动使用（F-681）；1.0.3b11 记载支持 CLS API Key 认证与 CLI 配置（CHANGELOG 条目）。

## Token 用量四视图

`src/octop/infra/usage/analytics.py` 模块 docstring 逐字 "Cross-table token usage analytics, session telemetry, and context health diagnostics."，并说明领域编排放在 `infra/usage/`，单表 repo（`usage_repo`、`thread_repo`、`trajectory_event_repo`）保持纯 SQL，HTTP 路由保持薄适配（F-675）。

常量 `_DEFAULT_CONTEXT_WINDOW = 128_000`（:24）、`_CALENDAR_DAYS = 364`（:25）、`_TOP_SERIES_LIMIT = 4`（:26）；四个构建函数 `build_usage_overview`（:273）、`build_usage_ledger`（:631）、`build_usage_sessions`（:698）、`build_usage_context`（:922）（F-675）。

路由 `src/octop/api/routers/usage.py`（F-676）：GET `/usage/summary`（:312）、`/usage/overview`（:341，split trend + 52 周日历）、`/usage/ledger`（:367）、`/usage/sessions`（:397）、`/usage/context`（:427）、`/usage/export.xlsx`（:447-451，StreamingResponse）。

Repo 侧 `src/octop/infra/db/repos/usage.py`：`DETAIL_EXPORT_LIMIT = 50_000`（:25）、`BACKGROUND_SOURCES = ("memory_extract", "proactive_care", "compaction")`（:26）、类 `UsageRow`（:38）、`UsageRepo`（:178）（F-676）。CHANGELOG 1.0.3b9 记载 Token 用量四视图统计（F-679）；1.0.3b9 修复条目记载用量统计补齐团队、主动关怀和后台记忆的模型调用（CHANGELOG 条目）。

## 腾讯云 CVM 云工作台

`src/octop/infra/cloud/tencent.py` 模块 docstring 声明（F-674）：为 Workbench 云主机页提供腾讯云 CVM 访问；使用与 `tccli` 相同的浏览器 OAuth 流程，操作者无需粘贴长期 AK/SK；SQLite 下登录态以加密文件存 `~/.octop/secrets/cloud/`，PostgreSQL 下存共享 `secrets` 表，首次使用时导入文件；refresh token 有效期内自动刷新 token。

关键常量：`_AUTH_URL = "https://cloud.tencent.com/open/authorize"`（:55）、`_REDIRECT_URL = "https://cli.cloud.tencent.com/oauth"`（:56）、`_API_ENDPOINT = "https://cli.cloud.tencent.com"`（:57）、`_APP_ID = 100038427476`（:58）、`_SITE = "cn"`、`_LANG = "zh-CN"`（:59-60）、`STATE_TTL_S = 600.0`（:64）、`CRED_REFRESH_SAFE_S = 300.0`（:65）、`ACCESS_REFRESH_SAFE_S = 300.0`（:66）、`REGION_CACHE_TTL_S = 300.0`、`INSTANCE_CACHE_TTL_S = 30.0`（:513-514）、`REGION_CONCURRENCY = 16`（:521）、`METRIC_LAG_S = 120`、`METRIC_CACHE_TTL_S = 15.0`、`METRIC_CACHE_MAX = 256`（:635-638）。

类 `CloudError`（:82）、`CloudCredential`（:177）、`CloudCredentialStore`（:294）；函数 `build_authorization`（:114）、`decode_ticket`（:127）、`fetch_sts`（:141）、`refresh_access_token`（:157）、`credential_from_ticket`（:222）、`refresh_credential`（:239）、`open_cloud_credential_store`（:476）、`require_credential`（:492）、`list_regions`（:524）、`list_instances`（:603）（F-674）。

CLI 侧新增 `octop cloud`：group `cloud`（`cli/commands/cloud.py:27`）与 `import-tccli`（:53），选项 profile、`--user`、`--json`、`--quiet`（:53-64）（F-657）。路由 `cloud.router` 挂 `/api/cloud`（F-671）。CHANGELOG 1.0.3b4 记载工作台增加云主机页：授权后查看腾讯云 CVM，并由常驻运维专家巡检和变更；1.0.3b4 变更记载多实例部署时腾讯云授权改存控制面，单机仍用本地文件（F-701、`CHANGELOG.md:189`）。

## 润色与 Provider 保护

- `src/octop/infra/text_assist.py` 与 `src/octop/api/routers/text_assist.py` 存在（F-677）；CHANGELOG 1.0.3b1 记载表单和对话可以让 AI 润色（`CHANGELOG.md:238`）。
- CHANGELOG 1.0.3b12 修复条目记载：删除仍被选用的模型服务商时列出占用位置并拒绝删除，覆盖专家、会话、记忆辅助模型、主动关心单独指定的模型，以及知识库的嵌入、OCR、重排和图谱；首选聊天模型在删除时清掉；已失效且未改动的知识库模型槽可照常保存（F-681）。

## 相关文档

- [15 自动备份、归档与存储后端](15-backup-and-storage.md)（v1.0.2b5 基线）
- [18 云手机、桌面会话与主动关怀](18-mobile-desktop-proactive.md)（v1.0.2b5 基线）
- [23 集群化部署](23-cluster-deployment.md)
