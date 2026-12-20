---
type: Example
title: "主题开发：从 theme.json 到上传与切换"
description: "按 Octop 1.0.3b12 主题规范制作并安装自定义前端：theme.json 字段、目录布局、ZIP 限制、管理端 API、OCTOP_THEME 覆盖、坏主题 503 排错与集群同步。"
tags: [octop, themes, frontend, vite, zip, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: theme
    resource: /concepts/22-theme-system.md
    title: 可插拔前端主题
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-620~F-628
---

# 主题开发：从 theme.json 到上传与切换

本示例依据 `docs/themes.md`、`docs/THEME_DEVELOPMENT.md`、`src/octop/infra/themes.py` 与 `src/octop/api/routers/themes.py`。主题是一套完整前端，不是 CSS 皮肤；一次部署只有一个活动主题。

## 1. 目录与清单

主题目录必须满足「目录名 = `theme.json` 的 `id`」（F-626）：

```text
my-theme/
├── theme.json
├── preview.png          # 可选，≤ 8 MiB
└── dist/
    └── index.html       # 必需，路径由 entry 指定
```

`theme.json` 最小示例：

```json
{
  "id": "my-theme",
  "name": "My Theme",
  "version": "1.0.0",
  "entry": "dist",
  "author": "Your Name",
  "description": "A custom Octop frontend.",
  "min_octop_version": "0.1.0",
  "preview": "preview.png"
}
```

字段约束（F-626）：`id` 为 1–64 位字母/数字/`.`/`_`/`-`，不能是 `default`；`entry` 为含 `index.html` 的相对目录，不允许 `..` 与绝对路径，`.` 合法；`preview` 相对主题根（不是 `entry`），支持 png/jpg/webp/gif/svg；`min_octop_version` 高于当前 Octop 构建时拒绝加载。

## 2. 构建

任何能产出静态文件的工具链都可以；官方以 Vite 为例（`docs/themes.md`）：

```ts
// vite.config.ts
export default {
  base: "/",
  build: { outDir: "dist" },
  server: {
    proxy: {
      "/api": "http://127.0.0.1:8088",
      "/ws": { target: "ws://127.0.0.1:8088", ws: true },
    },
  },
};
```

把 `theme.json` 与 `preview.png` 放在 `dist/` **旁边**（主题根），不要放进 `dist/`。也可在管理页「下载模板」取得起始包（`build_theme_template_zip`，F-621，对应 `examples/theme-starter/`）。

## 3. 与后端契约

必须保留三个前缀（F-626）：

| 前缀 | 归属 |
|---|---|
| `/api/` | Octop HTTP API |
| `/ws` | Octop WebSocket |
| `/.well-known/` | Octop |

其余非真实文件路径回退到 `entry/index.html`（客户端路由）。需要用户态时携带 `Authorization: Bearer <token>`；响应含 `X-Octop-Access-Token` 时替换本地保存的 token。不要注册全站 service worker：非 `default` 主题若无 `sw.js`，Octop 下发清理 worker（清空 Cache Storage 并 unregister）以清除旧缓存（F-628）。

## 4. 安装与切换

本地开发可把主题根复制到 `~/.octop/themes/<id>/`，然后通过管理页或 API 切换。管理端 6 个路由挂载在 `/api/admin/themes`（F-625）：

| 操作 | 请求 |
|---|---|
| 列出已安装主题 | `GET /api/admin/themes` |
| 切换活动主题 | `PUT /api/admin/themes/active`（请求体含主题 id） |
| 上传 ZIP | `POST /api/admin/themes`（multipart 上传） |
| 下载模板 | `GET /api/admin/themes/template` |
| 预览图 | `GET /api/admin/themes/{theme_id}/preview` |
| 删除主题 | `DELETE /api/admin/themes/{theme_id}` |

ZIP 校验（F-620、F-622）：压缩包 ≤ 100 MiB、条目 ≤ 5000、解压总量 ≤ 250 MiB；路径穿越与符号链接被拒绝。管理页要求 `app_config` 权限（文档声称）。切换写入 `~/.octop/config.json` 的 `theme`，下次页面加载生效，无需重启进程；`OCTOP_THEME` 环境变量优先于文件并禁用切换（F-623、F-626）。

## 5. 排障

| 现象 | 原因与处理 |
|---|---|
| 打开首页返回 503 | 配置的主题缺失、无可用 `theme.json`/`index.html`，或 `min_octop_version` 过高；Octop 不回落 `default`。改 `config.json` 的 `theme` 为 `default` 或 `OCTOP_THEME=default` |
| 上传后无法切换 | 检查 `OCTOP_THEME` 是否设置（覆盖期间禁用切换） |
| 切换后仍看到旧页面 | 旧主题注册过全站 service worker；确认新主题不带全站 sw 或等待清理 worker 生效后刷新 |
| 集群中只有部分副本显示新主题 | 集群同步周期 `SYNC_INTERVAL_SECONDS = 15.0`，检查 `settings.active_frontend_theme` 与各副本 `~/.octop/themes/`（F-624） |

## 相关文档

- [22 可插拔前端主题](../concepts/22-theme-system.md)
- [29 桌面端 Electron](../concepts/29-desktop-electron.md)
- [30 1.0.3 接口面变更](../concepts/30-v103-surface-changes.md)
