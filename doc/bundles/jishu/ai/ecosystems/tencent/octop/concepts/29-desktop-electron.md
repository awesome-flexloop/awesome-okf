---
type: Concept
title: "桌面端 Electron 壳：sidecar 监督、静态协议与更新协调"
description: "Octop 1.0.3b5 起桌面端从 Wails/Go 改为 Electron 45 + electron-vite + pnpm 12.15；desktop/src 110 文件、main 53 个 .ts、SidecarSupervisor、static-handler/ws-relay/stream-proxy、device-session 与 electron-updater 协调。"
tags: [octop, desktop, electron, sidecar, typescript, pnpm, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-682~F-689、F-626（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 桌面 Electron
---

# 桌面端 Electron 壳：sidecar 监督、静态协议与更新协调

CHANGELOG 1.0.3b5 变更条目逐字记载「桌面端不再使用 Wails」（F-688）。`desktop/README.md` 说明 `desktop/src/` 是 Electron 壳，拥有 Python sidecar 但不含业务逻辑；`desktop/portable/` 保留绿色 zip 打包；`desktop/docs/` 存放目标架构与本地账号声明文档（F-683、F-689）。本页替代 v1.0.2b5 轮 [21 章](21-packaging-deployment.md) 中 Go/Wails 桌面部分的现行口径（旧文作为历史版本事实保留）。

## 包与构建链

`desktop/src/package.json` 实测（F-682）：

| 项 | 值 |
|---|---|
| name / version / private | `octop-desktop` / `0.1.0` / `true` |
| license / homepage | MIT / `https://octop.cloud` |
| packageManager | `pnpm@12.15.0`（`devEngines` 要求 onFail: error） |
| engines | node `>=22.6`、pnpm `>=12 <13` |
| dependencies | `adm-zip ^0.6.1`、`electron-updater ^6.3.9` |
| devDependencies | `electron ^45.0.0`（:42）、`electron-vite ^3.1.0`、`electron-builder ^26.18.0`、`react ^19.3.1`、`react-dom ^19.3.1`、`@types/node ^24.10.1`、`typescript ~5.8.3`、`vite ^6.3.5` |
| scripts | dev/dev:start/dev:no-sandbox/dev:runtime/typecheck/build/test/package/package:dir |

`desktop/README.md` 声明 pnpm 版本在 `package.json` 的 `packageManager`、`devEngines.packageManager` 与 `mise.toml` 三处保持一致；`.npmrc` 自 pnpm 11 起只读配置（F-683）。

## 目录与职责

`desktop/src/` 顶层含 `main`、`preload`、`renderer`、`shared`、`scripts`、`resources`、`build`、`electron-builder.config.ts`、`electron.vite.config.ts`、`package.json`、`pnpm-lock.yaml`、`pnpm-workspace.yaml`、`tsconfig.json`、`mise.toml`、`mac-privacy-plist.ts`（F-684）；`main/` 下 .ts 文件 53 个，`desktop/src` 全量文件 110 个（F-684）。

`main/` 子目录职责（F-687）：

| 子目录 | 模块 |
|---|---|
| `dev` | dashboard-dev-server |
| `log` | desktop-log |
| `protocol` | static-handler、stream-proxy、ws-relay |
| `session` | device-credential、device-session、safe-storage-cipher |
| `storage` | client-settings |
| `supervisor` | health、process-tree、random-port、runtime-extractor、sha256、shell-env、sidecar、version、zip-safety |
| `update` | download、installer、update-coordinator |
| `windows` | about-info、app-menu、chrome、early-window、main-window、present、size、tray |

## 主进程与 sidecar 监督

`desktop/src/main/index.ts` 1210 行，导入 Electron 的 `app`、`BrowserWindow`、`dialog`、`ipcMain`、`Menu`、`nativeImage`、`net`、`protocol`、`screen`、`shell`、`Tray` 等；导入 `SidecarSupervisor`（`supervisor/sidecar`）、`WsRelay`（`protocol/ws-relay`）、`resolveActiveThemeRoot`/`renderThemeErrorHtml`/`SERVICE_WORKER_RESET_JS`（`protocol/static-handler`）、`DeviceCredentialStore`/`DeviceSessionClient`/`safeStorageCipher`、`ClientSettingsStore`、`readLoginShellEnv`/`resolveOctopHome`、`reserveRandomPort`、`bundledDashboardDir`/`classifyRuntime`/`portableZipName`/`extractPortableZip`/`installedRuntimeDir`、`compareVersions`、`sha256File`、`buildSidecarEnv`、`contentTypeFor`/`isExternalLink`/`resolveDashboardFile`/`resolveStaticPath`、`isApiPath`/`sanitizeForwardHeaders`/`toBackendUrl`、`selectRelease`/`manifestFromDownloadsResponse` 等（F-685）。

`supervisor/sidecar.ts` 定义 `SidecarConfig`（:12）、`SidecarExitNotice`（:22）、`SidecarExit`（:31）、类 `SidecarSupervisor`（:37）；`OUTPUT_TAIL_MAX = 64 * 1024`（:29）（F-686）。`desktop/README.md` 描述壳在随机回环端口 spawn Octop、拥有托盘/窗口 chrome、拒绝自更新；绿色运行时在用户启动前展开：Windows 用 NSIS `tar.exe`，macOS/Linux 复制 `package.sh` 组装的树（F-683）。

## 静态协议、主题与更新

- 静态处理器共享 Web 端主题语义：导入 `resolveActiveThemeRoot`、`renderThemeErrorHtml`、`SERVICE_WORKER_RESET_JS`（F-626）；Web 与桌面共用当前活动主题（CHANGELOG 1.0.3b12，F-681）。
- 更新：`update/` 含 `download`、`installer`、`update-coordinator`，依赖 `electron-updater ^6.3.9`（F-682、F-687）。CHANGELOG 1.0.3b12 修复条目记载桌面端升级时 sidecar 以退出码 0 结束、Windows 安装包解压运行时更可靠、进程退出留出更长等待时间（F-688）。
- CHANGELOG 1.0.3b11 修复条目记载 Windows 桌面端升级时显示进度，macOS 服务重启更可靠（`CHANGELOG.md:35` 文档声称）。

## 与旧版 Wails 架构的对照

| 维度 | v1.0.2b5（Wails/Go） | v1.0.3b12（Electron/TS） |
|---|---|---|
| 语言与工具链 | Go 1.25 + Wails v3 beta.13 | TypeScript + Electron 45 + electron-vite + electron-builder |
| 包管理 | Go module | pnpm 12.15.0（Node >=22.6） |
| 文件规模 | `desktop/src` 30 个 .go | `desktop/src` 110 文件（main 53 个 .ts） |
| 进程模型 | Go 主进程内嵌 WebView + 便携 runtime | Electron 主进程监督 Python sidecar（随机回环端口） |
| 依据 | F-576~F-585（历史） | F-682~F-689（现行） |

## 相关文档

- [21 打包与部署](21-packaging-deployment.md)（Wails/Docker/FnOS 历史口径）
- [22 可插拔前端主题](22-theme-system.md)
- [30 API/CLI/迁移版本变更](30-v103-surface-changes.md)
