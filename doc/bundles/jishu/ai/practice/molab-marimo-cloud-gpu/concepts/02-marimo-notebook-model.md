---
okf_version: "0.2"
type: Concept
title: "marimo 是什么：响应式、纯 .py、无隐藏状态的 Python notebook"
description: "marimo 是开源响应式 Python notebook：运行单元格或交互 UI 时自动运行依赖单元格（或标记 stale）；存为纯 Python、可执行/可部署/原生 SQL；提供安装、编辑、运行、转换与测试命令"
tags: [marimo, reactive-notebook, python, sql, notebook-model]
sources:
  - id: marimo-docs-home
    resource: https://docs.marimo.io/
    title: "marimo: The Reactive Python Notebook — docs"
  - id: marimo-vs-colab
    resource: https://marimo.io/features/vs-colab-alternative
    title: marimo as a Colab alternative
---

# marimo 是什么：响应式、纯 .py、无隐藏状态的 Python notebook

## 1. 一句话定义

marimo 是一个**开源响应式 Python notebook**：运行一个单元格或操作 UI 元素时，marimo 会自动运行依赖它的单元格（或按配置把它们标记为 stale），让代码与输出保持一致，从源头避免「隐藏状态」类 bug（F-022）。每个 notebook 存为**纯 Python**（Git-friendly），可作为脚本执行、可作为 app 部署，并原生支持 SQL（F-023）。

## 2. 与 Jupyter/Colab 的关键差异

| 维度 | 传统 notebook（Jupyter/Colab） | marimo |
|---|---|---|
| 存储格式 | `.ipynb`（JSON，含执行计数/输出/元数据） | `.py` 纯 Python 文件（F-023） |
| 状态模型 | 单元格可乱序执行，易出现隐藏状态 | 响应式 + 确定性执行顺序，无隐藏状态（F-022、F-024） |
| 运行方式 | 主要交互式运行 | 可交互、可 `marimo run` 当 app、可 `python notebook.py` 当脚本（F-023、F-026） |
| SQL | 依赖扩展 | 原生 SQL 单元格（F-023） |
| 包管理 | 手动 | 内置包管理器，import 时自动装缺失包；可序列化依赖（F-024、F-061） |
| 测试 | 需额外工具 | 可对 notebook 跑 pytest（F-028） |
| 复用 | 复制代码 | 可跨 notebook 导入函数和类（F-028） |

> **为什么这件事对 molab 用户重要？** molab 是 marimo 的托管服务（F-060），你在 molab 里写的就是 marimo notebook：它既是交互界面，也是一个可被 `git` 管理、可被脚本执行、可被 agent 编辑的 Python 文件。

## 3. 安装与常用命令

| 目的 | 命令 | 事实编号 |
|---|---|---|
| 安装 | `pip install marimo` | F-025 |
| 安装推荐扩展（SQL cells、AI completion 等） | `pip install marimo[recommended]` | F-025 |
| 交互式创建/编辑 | `marimo edit` | F-026 |
| 作为 web app 运行 | `marimo run your_notebook.py` | F-026 |
| 作为脚本执行 | `python your_notebook.py` | F-026 |
| 从 Jupyter 转换 | `marimo convert your_notebook.ipynb > your_notebook.py` | F-027 |
| 列出教程 | `marimo tutorial --help` | F-025 相关 |
| 本地运行 molab notebook | `marimo edit https://molab.marimo.io/notebooks/nb_...` | F-029 |

> **安全提醒**：本地运行 notebook 会在你的机器上执行任意 Python 代码——**只运行你信任的 notebook**（F-029）。

## 4. molab 里的 marimo 体验

- **编辑器即 marimo 编辑器**：AI 功能集成在编辑器内（重构/生成单元格等），molab 免费开放快速开源模型（F-031）；
- **内置包管理器**：在 sidebar 的包管理器可安装指定版本，import 缺失包时自动安装（F-061）；
- **可下载回本地**：点击下载按钮下载 notebook 目录，或把 notebook URL 传给 `marimo edit`（F-029、F-062）；
- **可分享为 slides/apps**：每个 notebook 都能作为交互式 slides 或 data app 分享（F-041）。

## 5. 入门教程（Discover 页）

molab Discover 页列出 6 个入门教程（F-008）：

1. Welcome to marimo；
2. Markdown（富文本、数学与内嵌 Python 值）；
3. Plotting（matplotlib、altair、plotly 交互图表）；
4. SQL（原生 SQL 单元格查询 DataFrame 与数据库）；
5. Interactive UI（slider、dropdown、form 响应输入）；
6. Google Drive（连接 Google Drive 并从 sidebar 浏览文件）。

## 6. 常见误区

- **「响应式 = 每次都会全跑」**：不是。marimo 只运行需要的单元格；对昂贵 notebook 还可配置为 lazy，把受影响单元格标记 stale（F-022）。
- **「纯 .py 就不能有输出」**：marimo 的 notebook 是 Python，但编辑器/分享页仍可展示输出；GitHub 静态预览要显示输出需要提交 session JSON（F-038）。
- **「marimo 只在本机」**：molab 是它的托管形态；同一份 notebook 可以下载回本地跑（F-060、F-062）。
