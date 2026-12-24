---
type: Concept
title: Pixelle 应用栈与 ComfyUI 生态：把模型变成能用的工作流
description: 对比 Pixelle-MCP、Pixelle-Studio、Pixelle-Video 与 ComfyUI-Copilot 四个应用型仓库的定位、架构、启动方式与边界，并给出组合选型。
tags: [pixelle-mcp, pixelle-studio, pixelle-video, comfyui-copilot, comfyui, mcp, aigc应用]
generated:
  by: doubao-main-agent
  at: "2026-12-23T16:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-23T16:00:00+08:00"
status: stable
stale_after: "2027-06-30"
sources:
  - id: facts
    resource: ../references/facts.md
  - id: inventory
    resource: ../references/source-inventory.md
---

# Pixelle 应用栈与 ComfyUI 生态

研究仓库回答“模型能做什么”，应用仓库回答“普通人怎么用起来”。ATH-MaaS 的四个应用型仓库——Pixelle-MCP、Pixelle-Studio、Pixelle-Video、ComfyUI-Copilot——都围绕 **ComfyUI 工作流**展开，但切入的层次不同。

## 四个仓库在一条链上的位置

```mermaid
flowchart LR
    subgraph Up["上层：面向用户的入口"]
        Studio["Pixelle-Studio<br>零代码文件处理 Agent 工作台"]
        Video["Pixelle-Video<br>短视频引擎（已有独立束）"]
        Copilot["ComfyUI-Copilot<br>工作流开发副驾"]
    end
    subgraph Mid["中层：工作流与工具协议"]
        MCP["Pixelle-MCP<br>Workflow-as-MCP Tool<br>统一 MCP + Web + 文件服务"]
        Comfy["ComfyUI / RunningHub<br>执行引擎"]
    end
    Studio --> MCP
    Video --> MCP
    Copilot --> Comfy
    MCP --> Comfy
```

> 连线表示职责关系；Pixelle-Studio 与 Pixelle-Video 是否在代码层直接调用 Pixelle-MCP 需读源码确认，本页只做定位。[P-27～P-29、P-07]

## Pixelle-MCP：工作流即 MCP 工具

| 项 | 记录 |
|---|---|
| 许可 | MIT |
| 包名 | PyPI `pixelle` |
| 时间线 | 2025-08-12 集成 LiteLLM；2025-09-03 从三服务重构为统一应用并发布 PyPI；2025-09-29 增加 RunningHub |
| 执行模式 | 本地 ComfyUI + RunningHub 云端 ComfyUI |
| 核心机制 | Workflow-as-MCP Tool 零代码方案：工作流自动转成 MCP 工具 |
| 仓库结构 | `pixelle/` 含 api、cli、comfyui、manager、middleware、tools、upload、web、utils；`workflows/` 22 个 JSON |
| 启动 | `uvx pixelle@latest`、`pip install -U pixelle && pixelle`、`uv run pixelle`、`docker compose up -d` |

[F-095～F-099]

```mermaid
flowchart TB
    User["用户 / LLM Agent"] -->|"MCP 协议"| S["MCP Server"]
    User -->|"Web 界面"| W["Web 界面"]
    S --> M["Workflow Engine"]
    W --> M
    M -->|"本地"| LC["本地 ComfyUI"]
    M -->|"云端"| RH["RunningHub ComfyUI"]
    M --> F["文件服务"]
```

**它解决什么问题**：ComfyUI 的工作流是 JSON 图，普通 LLM Agent 没法直接调用；Pixelle-MCP 把每个工作流封装成一个 MCP 工具，并统一了 Web 界面、文件服务与 MCP 端点，于是“零代码新增一个 AIGC 工具”变成“导入一个工作流 JSON”。[F-097、F-098]

**注意**：22 个 JSON 是仓库自带示例工作流数量（实测），不是“支持的全部模型数”。[F-098]

## Pixelle-Studio：用自然语言写 SOP，自动生成 Skill

| 项 | 记录 |
|---|---|
| 许可 | Apache 文本 |
| 定位 | 零代码 AI 文件处理 Agent 工作台（“Your Zero-Code AI File Expert”） |
| 核心抽象 | 自然语言描述 SOP → Skills |
| 可靠性自述 | 三层 failover + WebSocket 心跳 |
| 上下文自述 | 渐进式 Skill 加载节省 90%+ tokens |
| 技术栈 | Next.js 16 + Python 3.10+ |
| 内置 Skills（8） | amap、deep-research、docx、exa-search、pdf、pptx、social-media-video、xlsx |
| 后端模块 | `app/` 含 auth、config、context、database、evaluation、execution、llm、orchestrator、routes、skills、tool_search、tools；另有 `agent.py`、`subagent.py`、`mcp_aggregator.py`、`mcp_client.py`、`skills_manager.py`、`prompt_builder.py` |

[F-100～F-102]

```mermaid
flowchart LR
    SOP["自然语言 SOP"] --> SK["skills_manager.py<br>生成/管理 Skill"]
    SK --> LS["渐进式加载<br>（先索引，命中再读全文）"]
    LS --> OR["orchestrator<br>任务编排"]
    OR --> AG["agent.py / subagent.py"]
    AG --> TL["tool_search + tools"]
    TL --> OUT["文件 / 研究 / 视频等交付物"]
```

**值得学的工程点**：
- 把“提示词工程”产品化为 **Skill 目录 + 渐进加载**——减少长上下文，也让用户不必写代码。[F-100、F-101]
- 三层 failover + WebSocket 心跳是 Web Agent 产品化的基础设施，面向“长任务不中断”。[F-100]

## Pixelle-Video：短视频引擎（已有独立知识包）

- 定位：AI 全自动短视频引擎；Apache 文本；末次提交 2026-06-14。[F-103、F-104]
- **本包不重复**其安装、模板、工作流与“赛博煎蛋”信源核验，请直接读：
  - [Pixelle-Video 知识包：输入一个主题自动出片的开源 AI 短视频引擎](../../../products/pixelle-video/index.md)
- 本包只补组织内关系：它与 Pixelle-MCP 同属“ComfyUI 工作流能力产品化”路线，Pixelle-Video 是**垂直成品**（主题 → 视频），Pixelle-MCP 是**通用底座**（工作流 → 工具）。[F-095～F-104]
- 三个 Pixelle 仓库的末次提交：MCP 2025-12-17 → Studio 2026-02-27 → Video 2026-06-14，呈“底座 → 工作台 → 垂直应用”的推出节奏。[F-104]

## ComfyUI-Copilot：工作流开发副驾

| 项 | 记录 |
|---|---|
| 许可 | MIT |
| 论文 | ACL 2025 demo（`aclanthology.org/2025.acl-demo.61`） |
| 版本节点 | v2.0.0，2025-08-14 公告从“辅助工具”升级为 Workflow Development Coworker |
| 核心功能（6） | 工作流生成（3 个库内推荐 + 1 个 AI 生成）、一键 Debug、工作流改写、参数调优 GenLab、节点推荐、节点查询 |
| 仓库形态 | 246 个受跟踪文件、32 个 `.py`；含前端 `ui`（tsx/ts）与后端 Python |
| 时效状态 | README 顶部公告：API 服务已暂停，Agent 能力需在设置页自填 API Key 与 Base URL |

[F-105～F-108]

```mermaid
flowchart LR
    U["用户描述需求"] --> G["工作流生成<br>3 推荐 + 1 AI 生成"]
    G --> D["一键 Debug<br>参数/连线/缺模型"]
    D --> RW["工作流改写<br>加节点/改参数/调结构"]
    RW --> GL["GenLab<br>批量参数组合对比"]
    D --> C["当前画布 / 本地 ComfyUI 环境感知"]
```

**和 Pixelle-MCP 的区别**：ComfyUI-Copilot 是装在 ComfyUI 里的“副驾”，帮人**做工作流**；Pixelle-MCP 是把工作流**变成工具**给 Agent 用。两者可以同时存在于同一个 ComfyUI 环境。[F-097、F-105]

> ⚠️ **时效提醒**：README 公告 API 服务已暂停，需要自备 API Key/Base URL。引用或部署前先看仓库最新 README。[F-107]

## 四仓库对照表

| 维度 | Pixelle-MCP | Pixelle-Studio | Pixelle-Video | ComfyUI-Copilot |
|---|---|---|---|---|
| 面向对象 | Agent 开发者 / MCP 用户 | 不懂代码的文件处理用户 | 短视频创作者 | ComfyUI 工作流作者 |
| 抽象 | 工作流 → MCP 工具 | 自然语言 SOP → Skill | 主题 → 视频 | 需求 → 工作流 / 调参 |
| 技术栈 | Python 统一应用（MCP server + Web + 文件服务） | Next.js 16 + Python 3.10+ | Python（见独立束） | ComfyUI 自定义节点 + Python 后端 + TS 前端 |
| 运行依赖 | 本地 ComfyUI 或 RunningHub | 自身后端 + LLM | LLM / TTS / 图像视频模型 | ComfyUI + LLM API |
| 许可 | MIT | Apache | Apache | MIT |
| 时效注意 | — | — | — | API 服务暂停公告 |

[F-095～F-108]

## 怎么选

- **想给 LLM Agent 加图像/视频工具** → Pixelle-MCP（把工作流封装成 MCP 工具）。
- **想把“重复文件处理流程”变成 Skills** → Pixelle-Studio。
- **只想做主题到视频的成品** → 直接看 [Pixelle-Video 束](../../../products/pixelle-video/index.md)，不要在 Pixelle-MCP 上从零搭。
- **在 ComfyUI 里手工搭工作流需要助手** → ComfyUI-Copilot（注意 API 暂停公告）。

## 相关概念

- [组织全景](00-org-overview.md)
- [生成、对齐与文字渲染](03-generation-and-alignment.md)
- [工程模式与洞察](06-patterns-and-insights.md)
- [信源台账](../references/source-inventory.md)