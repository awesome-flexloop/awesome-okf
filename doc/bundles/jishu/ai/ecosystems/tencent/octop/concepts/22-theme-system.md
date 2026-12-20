---
type: Concept
title: "可插拔前端主题：整套前端替换与集群对账"
description: "Octop 1.0.3b12 主题系统：theme.json 清单与 ZIP 校验（100MiB/5000 条/250MiB/预览 8MiB）、活动主题解析与坏主题 503 不回落、配置键与 OCTOP_THEME 覆盖、6 个管理端路由、集群 control_files+settings 同步与 15 秒本地缓存对账。"
tags: [octop, themes, frontend, cluster, zip, admin, 1.0.3b12]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-620~F-628（v1.0.3b12，commit b734aace）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 主题
---

# 可插拔前端主题：整套前端替换与集群对账

v1.0.3b12 引入可插拔前端主题。官方文档的定位是「一个主题是一套完整前端，不是 CSS 皮肤」：一次部署只有一个活动主题，所有用户、网页 Dashboard 与桌面端加载同一套主题包（F-626）。本文按源码梳理主题的发现、校验、安装、切换、删除与集群同步。

## 清单与目录布局

主题位于 `~/.octop/themes/<id>/`（`OCTOP_HOME` 存在时随其迁移），目录名必须等于 `theme.json` 的 `id`（F-626）。`theme.json` 字段：`id`、`name`、`version`、`entry`（含 `index.html` 的相对目录，不允许 `..` 与绝对路径，`.` 合法）、`author`、`description`、`min_octop_version`、`preview`（相对主题根，png/jpg/webp/gif/svg，≤ 8 MiB）（F-626、F-620）。

源码侧 `src/octop/infra/themes.py` 定义 `THEME_MANIFEST_FILENAME = "theme.json"`（F-620），以及三个 dataclass：`ThemeManifest`（:61）、`ThemeInfo`（:73）、`ActiveThemeResolution`（:90）（F-621）。`parse_theme_dir`（:159）解析并校验主题目录，`is_octop_version_compatible`（:105）比较 `min_octop_version`。

## 安装校验与模板

`install_theme_zip`（:747）在落盘前逐项校验（F-622）：

| 校验 | 常量 | 值 |
|---|---|---|
| 压缩包大小 | `MAX_THEME_ZIP_BYTES` | 100 × 1024 × 1024 |
| 条目数 | `MAX_THEME_ZIP_ENTRIES` | 5000 |
| 解压总字节 | `MAX_THEME_UNCOMPRESSED_BYTES` | 250 × 1024 × 1024 |
| 预览图 | `_MAX_PREVIEW_BYTES` | 8 × 1024 × 1024 |

`docs/themes.md` 补充声明：路径穿越与符号链接被拒绝，重复上传同 id 覆盖该主题，活动主题与 `default` 不可删除（F-626）。`build_theme_template_zip`（:430）生成起始模板 ZIP，管理页可下载（对应 `examples/theme-starter/`，F-627）。`delete_theme`（:829）删除主题，`list_themes`（:505）列出本地主题，`builtin_theme_info`（:487）与 `render_default_theme_preview_svg`（:292）提供内置 `default` 的元信息与预览。

## 活动主题解析与失败语义

配置层新增 `theme` 字段：`DEFAULT_THEME = "default"`（`src/octop/config.py:22`），`_THEME_ID_RE` 限定 1–64 位字母数字与 `.`/`_`/`-`（:23），`normalize_theme_id`（:26）把空值归一为 `default`、非法值抛 `ValueError`；`OctopConfig.theme` 默认 `DEFAULT_THEME`（:160）；合并配置时 `OCTOP_THEME` 环境变量覆盖文件值（:691-692）（F-623）。

`resolve_active_theme`（:560）返回 `ActiveThemeResolution`；`ensure_theme_usable`（:620）与 `render_theme_error_html`（:632）处理不可用主题。`docs/themes.md` 明确失败语义：配置的主题缺失、无可用 `theme.json`/`index.html` 或 `min_octop_version` 高于当前构建时，**不回落 `default`**，配置 id 保留，`/` 返回 503 页面并说明原因；恢复方式是把 `config.json` 的 `theme` 改回 `default` 或设置 `OCTOP_THEME=default`（F-626）。

`read_persisted_theme`（:701）/`set_persisted_theme`（:715）读写 `config.json`；`active_theme_env_override`（:724）报告环境变量覆盖，管理页在覆盖期间禁用切换（F-621、F-626）。

## 管理端 API

`src/octop/api/routers/themes.py:46` 定义 `APIRouter(prefix="/admin/themes", tags=["admin"])`，共 6 个路由（F-625）：

| 方法 | 路径 | 处理器 |
|---|---|---|
| GET | `""` | `get_themes`（:103-104） |
| PUT | `"/active"` | `put_active_theme`（:124-125） |
| POST | 上传 | `upload_theme`（:166-169） |
| GET | `"/template"` | `download_theme_template`（:204-205） |
| GET | `"/{theme_id}/preview"` | `get_theme_preview`（:218-219） |
| DELETE | 删除 | `remove_theme`（:263-266） |

挂载点为 `/api`（tag admin，见 [30 章](30-v103-surface-changes.md)）。

## 集群同步

`src/octop/infra/theme_sync.py` 面向 PostgreSQL 集群：各副本各自维护本地 `~/.octop/themes/`，主题 ZIP 存 `control_files`（`namespace="theme"`），活动主题 id 存 `settings`（`key="active_frontend_theme"`），副本本地缓存原子对账，静态服务请求热路径零 DB 查询（F-624）。

关键常量与函数（F-624）：

- `SETTINGS_KEY_ACTIVE_THEME = "active_frontend_theme"`（:35）、`SYNC_INTERVAL_SECONDS = 15.0`（:39）、`LOCAL_SHA_FILENAME = ".cluster-sha256"`（:38）。
- `is_cluster_theme_sync_enabled`（:44）、`publish_theme_archive`（:94）、`ensure_theme_published`（:115）、`delete_theme_from_db`（:136）、`get_db_active_theme`（:142）、`set_db_active_theme`（:153）、`sync_themes_from_db`（:172）。
- 管理端 `upload_theme`/`remove_theme`/`put_active_theme` 在集群模式下同时调用 `publish_theme_archive`/`delete_theme_from_db`/`set_db_active_theme`（F-625）。

## 桌面端与浏览器契约

桌面端 `main/index.ts` 从 `./protocol/static-handler` 导入 `resolveActiveThemeRoot`、`renderThemeErrorHtml`、`SERVICE_WORKER_RESET_JS`（F-626），即 Electron 壳与 Web 服务共享同一套主题解析与错误页语义。

`docs/themes.md` 约定主题必须保留三个前缀：`/api/`（HTTP API）、`/ws`（WebSocket）、`/.well-known/`；其余非真实文件路径回退到 `entry/index.html` 以支持前端路由；非 `default` 主题若不带 `sw.js`，Octop 下发 `SERVICE_WORKER_RESET_JS`（install 时 `skipWaiting`，activate 时清空 Cache Storage 并 `unregister`）以清除旧缓存（F-626、F-628）。

## 相关文档

- [30 API 装配面与 CLI 27 命令](30-v103-surface-changes.md)
- [19 Dashboard 前端架构](19-dashboard-frontend.md)（v1.0.2b5 基线）
- [29 桌面端 Electron](29-desktop-electron.md)
- [主题开发示例](../examples/theme-development.md)
