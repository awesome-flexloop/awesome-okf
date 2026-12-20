---
okf_version: "0.2"
type: Concept
title: "与 AI 协作：marimo pair 接 coding agent 与内置 AI 助手"
description: "molab 支持两种 AI 协作：用 marimo pair 把 Claude Code/Codex/OpenCode 等 coding agent 接到运行中的 notebook；或使用编辑器内置的免费开源模型助手（无需 API key）；官方规则禁止转售/代理/再暴露 AI 端点"
tags: [molab, marimo, marimo-pair, ai-assistant, coding-agent]
sources:
  - id: marimo-docs-molab
    resource: https://docs.marimo.io/guides/molab/
    title: Run in the cloud with molab — marimo docs
    last_modified: 2026-12-19
  - id: marimo-blog-reintroducing-molab
    resource: https://marimo.io/blog/reintroducing-molab
    title: "molab, now with GPUs! (Reintroducing molab)"
    author: marimo
    last_modified: 2026-06-01
  - id: marimo-vs-colab
    resource: https://marimo.io/features/vs-colab-alternative
    title: marimo as a Colab alternative
  - id: molab-restrictions
    resource: https://molab.marimo.io/pages/molab/restrictions
    title: molab restrictions on use
    last_modified: 2026-12-04
---

# 与 AI 协作：marimo pair 接 coding agent 与内置 AI 助手

## 1. 两种协作方式

| 方式 | 做法 | 能力 | 事实编号 |
|---|---|---|---|
| **marimo pair** | 本地安装 marimo pair skill → 在 notebook 菜单选「Pair with an agent」→ 复制弹出的 prompt → 交给 Claude Code / Codex / OpenCode 等 agent | agent 可以做你能做的一切：写代码、装包、操作 UI widgets、读取实时状态 | F-030 |
| **内置 AI 助手** | 直接用 marimo 编辑器里的 AI 功能 | 重构已有单元格、生成新单元格、行内补全；molab 免费开放快速开源模型，**无需自带 API key** | F-031 |

两者可以同时使用（F-030、F-031）。

## 2. 内置 AI 的模型来源：两处口径

| 来源 | 时点 | 模型提供方 | 代表模型 | 事实编号 |
|---|---|---|---|---|
| 公告《Reintroducing molab》 | 2026-06-01 | Weights and Biases Inference | Kimi-K2.6 | F-032 |
| Colab 对照页 | 2026-12-20 抓取 | CoreWeave Serverless Inference on CoreWeave Forge | 未点名 | F-033 |

> **本束裁决**：两处都是官方页面但时点不同，模型提供方可能已迁移（Weights & Biases Inference → CoreWeave Serverless Inference）。可执行结论：**以 molab 编辑器里实际显示的模型为准**；「免费、无需 API key」是两处一致的口径（F-031–F-033）。

## 3. 用 marimo pair 的推荐姿势

1. **先有运行中的 notebook**：marimo pair 连接的是「运行中的 marimo notebook」，所以先在 molab 打开 notebook（F-030）；
2. **在本地安装 skill**：按 marimo pair 的安装入口把 skill 装到你的 coding agent 环境（F-030）；
3. **复制 prompt**：从 notebook 菜单「Pair with an agent」复制 prompt（F-030）；
4. **让 agent 干活**：写代码、装包、改 UI widgets 都行（F-030）；
5. **人工复核**：agent 改完的单元格仍要人看输出与数据，不要盲信。

> **为什么推荐 pair 而不是让 agent 直接操作云端 shell？** 官方规则明确把「绕过 marimo 编辑器改用替代 UI」「SSH 等远程控制」列为可能导致 notebook 无警告终止的行为（F-056）；marimo pair 是官方提供的协作通道（F-030）。

## 4. AI 相关红线

| 红线 | 说明 | 事实编号 |
|---|---|---|
| 不得转售/代理/再暴露 AI 端点 | restrictions 页列为 abuse | F-034、F-055 |
| 不得把 notebook 用于非交互任务 | 可能被终止 | F-056 |
| 不得绕过 marimo 编辑器改用 ComfyUI 等替代 UI | 可能被终止 | F-056 |
| 不得挖矿/代理穿透/文件托管 | abuse 清单 | F-055 |

## 5. 安全清单

- [ ] 我只通过官方 marimo pair 或编辑器内置 AI 使用 AI 能力，不代理/转售 AI 端点；
- [ ] agent 产出的代码在运行前经过人工审阅（尤其是装包、删文件、联网操作）；
- [ ] 不把 API key、token 写进 notebook 正文，改用 `.env` + Secrets panel（见 [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md)）；
- [ ] 不把 notebook 当非交互批处理作业运行。
