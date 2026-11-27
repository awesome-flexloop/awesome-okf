---
okf_version: "0.2"
type: Concept
title: "产品形态：桌面端、CLI、Skill、HTTP API 与 MCP"
description: "SAG-Wiki 的四种使用形态与三层配置模型：谁能离线用、谁需要决策模型、谁需要回答模型；附隐私边界、版本口径与选型清单"
tags: [sag-wiki, desktop, cli, mcp, http-api, privacy, product]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T17:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-11-27T17:02:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: article-source
    resource: /references/article-source.md
  - id: verification
    resource: /references/verification.md
  - id: github-sag-wiki
    url: https://github.com/Zleap-AI/SAG-Wiki
  - id: cli-docs
    url: https://github.com/Zleap-AI/SAG-Wiki/blob/main/docs/zh-CN/CLI%E4%B8%8EHarness%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.md
---

# 产品形态：桌面端、CLI、Skill、HTTP API 与 MCP

## 一个内核，四种入口

```mermaid
flowchart TD
    Desktop["桌面端 · Svelte + Tauri"] --> Client["sag-client"]
    Agent["终端 / Agent · sag CLI"] --> Client
    Skill["Claude Code / Codex / OpenCode Skill"] --> Agent
    HTTP["HTTP API · /v1 + API Key"] --> Service
    MCP["应用内 MCP · 六个只读工具"] --> Service
    Client --> Service["sag service · Rust 内核"]
    Service --> Local["本地文件 + SQLite 索引"]
    Service --> Jev["Jev · 证据判断"]
    Service --> LLM["LLM · 生成回答（可选）"]
```

（结构依据官方 README「开发者指南」与 F-036；MCP 为应用内工具，不开放 HTTP 端口，见勘误 E-4。）

## 形态对照

| 形态 | 适合谁 | 前置条件 | 能做什么 | 不能做什么 |
|------|--------|---------|---------|-----------|
| 桌面端 | 个人知识库日常使用 | macOS DMG / Windows 安装包（F-032） | 加文件夹、快速搜索、引用问答、编辑 Markdown、数据源导入 | 无 GUI 的服务器环境 |
| CLI `sag` | 开发者、Agent、Linux 服务器 | Node.js 18+，`npm i -g @zleap-ai/sag`（F-033、F-035） | 管理目录、语义检索、`-F`/`-E` 本地匹配、JSON 输出（F-050、F-051） | 生成回答（纯 CLI 只做检索） |
| Agent Skill | 编程 Agent 使用者 | 上述 CLI + Skill 目录（F-053） | 让 Claude Code / Codex / OpenCode 直接检索索引 | 与桌面端功能等同的 UI 操作 |
| HTTP API | 业务系统集成 | `sag api start` + API Key（F-054） | 服务端检索、状态查询、多目录范围 | 文件上传、远程知识库管理（官方明确本轮不做） |
| MCP | 桌面端内的模型调用 | 桌面端运行 | `search`/`list`/`read`/`grep`/`getTime`/`calculate` 六个只读工具 | 对外暴露 MCP 服务；不存在 `sag api mcp config`（E-4） |

## 三层配置：花多少钱取决于你用到哪层

| 要做的事 | 需要准备 | 是否联网 | 成本 |
|---------|---------|---------|------|
| 文件索引 + 快速搜索 | 添加文件夹 | 否 | 0（F-038） |
| SAG2 深入检索 | 决策模型（默认 Jev，或兼容 Jev 协议的自建服务） | 是 | 按 token 计（约 11 万/题，F-048 关联表） |
| 引用问答 | 回答模型 + API Key（同时用 SAG2 检索还要决策模型） | 是 | 回答模型费率 |

三个容易踩的点：

1. **决策模型和回答模型不能混用地址**，即使供应商相同（F-039）。
2. 自建本地决策服务要兼容 Jev 的 `state`、`questions`、`answers.*.noul` 协议，否则接不上（官方 README）。
3. 纯 CLI 只配置检索服务，问答模型在桌面端设置；别指望 CLI 里配出问答能力。

## 隐私与数据边界

| 项目 | 事实 |
|------|------|
| 原文件 | 不复制、不移动，留在原位置（F-027、F-056） |
| 索引与元数据 | 保存在本机 `sag.sqlite`（F-036） |
| 建库与快速搜索 | 全程本地，不上传（F-038） |
| 深入检索 | 问题、候选片段、已选证据上下文发送给你配置的决策模型服务（F-056） |
| 引用问答 | 问题与相关片段发送给回答模型服务 |
| 适用红线 | 涉密/受监管资料要么自建本地模型服务，要么不开深入检索与问答 |

## 版本口径（核验时点 2026-11-27）

- 桌面端最新 release：**v0.4.6**（2026-11-24），资产含 macOS arm64/x64 dmg 与 Windows x64 setup.exe。
- npm CLI 最新：**0.4.4**（`@zleap-ai/sag`）。
- 两者版本号不同步属正常：桌面端与 npm CLI 是两条发布通道，共用同一份本地数据与服务。升级前先看 release notes，避免数据库版本不兼容（F-057 的「数据库来自更新版本」一条）。

## 选型清单：什么时候值得上

**值得上：**

1. 资料分散在本地多个文件夹，且经常新增/修改（F-058）。
2. 需要从答案跳回原文核对（审计、写作、法务、研究）。
3. 人和 Agent 要查同一份知识库（F-027、F-053）。
4. 语料大但问题量可控——建库几乎零成本，查询才计费。

**不必上：**

1. 资料量很小、内容几乎不变——系统自带搜索更快。
2. 只需要精确匹配某个字符串——`sag -F` 或 grep 就够（F-050）。
3. 查询以大量同义改写/跨语言为主，且已有成熟向量管线——BM25 首轮可能召不回候选（见 [01-mechanism.md](01-mechanism.md) 末节）。
4. 目标是自动生成复杂报告，且无法接受引用链不完整——SAG-Wiki 只保证「找证据」，不保证「写得对」（F-049）。

## 官方文档补充（非博文事实）

以下能力来自官方 README 与文档站，博文未覆盖，供扩展阅读：

- 数据源导入：Claude Code、Codex、Evernote、Google Keep、Apple Notes；在线来源含飞书、Lark、Notion、语雀、GitHub、GitLab、钉钉文档、腾讯 ima、RSS/Atom；Apify 可跑 Actor 导入网页。
- 扫描件与表格：安装 Docling 组件后支持 OCR 与表格识别；纯扫描件需等识别入库后才可搜。
- 网页剪藏：首次建库自动创建 `Documents/sag-wiki/clippings`（F-037）。
- Linux 无桌面方案：`sag api web start` 起网页服务，浏览器访问（F-055）。

来源：[README-CN.md](https://github.com/Zleap-AI/SAG-Wiki/blob/main/README-CN.md)、[folders.mdx](https://github.com/Zleap-AI/SAG-Wiki/blob/main/docs-site/content/docs/folders.mdx)。
