---
okf_version: "0.2"
type: Concept
title: "分享与 GitHub 同步：静态预览、WASM、slides/apps 与 iframe 嵌入"
description: "molab notebook 默认 public 但不可发现；可 fork、镜像 GitHub 作为 source of truth、静态预览（需提交 session JSON）、/wasm 预览（Pyodide）、Open in molab badge、slides/data app 与 iframe 嵌入（含查询参数）"
tags: [molab, sharing, github-sync, wasm, iframe, slides]
sources:
  - id: marimo-docs-molab
    resource: https://docs.marimo.io/guides/molab/
    title: Run in the cloud with molab — marimo docs
    last_modified: 2026-12-19
  - id: marimo-vs-colab
    resource: https://marimo.io/features/vs-colab-alternative
    title: marimo as a Colab alternative
---

# 分享与 GitHub 同步：静态预览、WASM、slides/apps 与 iframe 嵌入

## 1. 默认可见性：public 但不可发现

molab notebook **默认是公开的，但默认不可被搜索发现**（类似 GitHub Gists）——只要拿到链接，任何人都能查看/运行/ fork（F-035、F-036）。

| 行为 | 结果 | 事实编号 |
|---|---|---|
| 分享链接 | 查看者看到静态预览，并可一键 fork 到自己的工作区 | F-036 |
| 被 fork | fork 会携带 notebook 的数据，保证可分享与可复现 | F-054 |
| 被 Discover 收录 | 落地页 Discover tab 展示社区 notebook；可在社交平台分享并 @ 官方争取收录 | F-044 |

> **隐私提醒**：不要把密钥、个人数据写进 notebook 正文——notebook 默认公开；密钥放 `.env`（不随 fork 复制，见 [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md)）。

## 2. GitHub 同步（synced notebook）

从 molab 首页的新建 notebook 下拉按钮粘贴 GitHub 上的 notebook URL，即可把它加为**同步 notebook**（F-037）：

- **GitHub 是 source of truth**：本地开发、push 后 molab 自动反映变化（F-037）；
- 同步 notebook 可静态预览、可在临时服务器运行、可用 WebAssembly 在浏览器运行并嵌入网页（F-037）；
- 会给出分享链接与 open-in-molab badge 片段（F-037、F-040）。

### 2.1 静态预览与 session JSON

- 默认显示静态预览；从静态预览页可一键启动临时服务器或 fork（F-038 相关）；
- **要让静态预览包含输出**，需提交 notebook 对应的 session JSON 到 notebook 旁的 `__marimo__/session/` 目录；在 marimo 编辑器运行 notebook 时会自动生成，也可用 `marimo export session notebook.py` 生成（F-038）。

### 2.2 WebAssembly 预览

- 在 GitHub notebook 预览 URL 后加 `/wasm`，或在 Preview 下拉切到 WebAssembly（F-039）；
- WASM 预览经 **Pyodide** 运行，**不是所有 notebook 都兼容**；与静态预览一样不需要查看者登录，并可 iframe 嵌入（F-039）。

## 3. 分享形态

| 形态 | 做法 | 事实编号 |
|---|---|---|
| 链接 / fork | 直接分享 notebook URL | F-036 |
| Open in molab badge | markdown 片段引用 `https://marimo.io/molab-shield.svg`，链接指向 `molab.marimo.io/github/<owner>/<repo>/blob/...` | F-040 |
| Data app | 运行中的 notebook 点分享按钮 → 「Run as app」 | F-041 |
| Slides | 先切换 app preview，再在页面顶部视图下拉选「slides」 | F-041 |
| iframe 嵌入 | 在 GitHub notebook 的 WASM 预览页点分享按钮拿 iframe 片段 | F-042 |

### 3.1 iframe 查询参数

| 参数 | 默认 | 作用 | 事实编号 |
|---|---|---|---|
| `embed=true` | `false` | 隐藏 molab 顶栏，更干净的嵌入 | F-042 |
| `mode=edit` | `read` | 允许查看者编辑代码单元格 | F-042 |
| `include-code=false` | `true` | 完全隐藏代码（仅 `mode=read` 时有效） | F-042 |
| `show-code=false` | `true` | 默认隐藏代码，但查看者仍可展开 | F-042 |

### 3.2 从源码直接嵌入（不托管 GitHub）

用 lz-string 压缩 notebook 源码并放到 URL hash（F-043）：

```text
https://molab.marimo.io/new/wasm/?embed=true#code/{compressed}
```

- 小于 14 KB 的 notebook 也可用 `code` 查询参数 + URI 编码替代 lz 压缩（F-043）；
- 查询参数必须放在 hash 之前（F-043）。

## 4. 分享前自检

- [ ] notebook 里没有密钥、token、个人隐私数据（默认公开）；
- [ ] 要展示输出：已提交 `__marimo__/session/` 下的 session JSON，或改用动态预览；
- [ ] 需要浏览器内运行：确认依赖与 API 兼容 Pyodide/WASM（否则用临时服务器预览）；
- [ ] 需要嵌入网页：iframe 的 `sandbox`/`allow` 属性按官方片段保留，参数放在 hash 之前；
- [ ] 分享 slides/app：确认敏感单元格已移除或隐藏。
