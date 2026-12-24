---
type: Concept
title: 能力地图与分类学：37 个仓库的十簇划分
description: 把 ATH-MaaS 的 37 个仓库按"读者想解决什么问题"划成 10 个簇，给出每簇的仓库、核心问题、代表技术词与阅读入口。
tags: [ath-maas, 分类学, 能力地图, 仓库导航]
generated:
  by: doubao-main-agent
  at: "2026-12-23T16:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-23T16:00:00+08:00"
status: stable
stale_after: "2027-06-30"
sources:
  - id: inventory
    resource: ../references/source-inventory.md
  - id: facts
    resource: ../references/facts.md
---

# 能力地图与分类学

组织级知识包最容易犯的错，是按 GitHub 字母序罗列 37 个仓库。本页改为按**读者问题**分簇：先问“你想解决什么”，再给仓库入口。分簇依据是仓库 README 的主题与目录形态，而非组织官方声明（组织没有公开的官方分类）。

## 十簇总览

```mermaid
flowchart LR
    root["37 个仓库"]
    root --> A["A 理解与统一模型<br>6 个"]
    root --> B["B 多模态嵌入<br>2 个"]
    root --> C["C 图像生成与对齐<br>6 个"]
    root --> D["D 文字渲染质量<br>2 个"]
    root --> E["E 视频测试时扩展<br>1 个"]
    root --> F["F 推理与 Agent<br>4 个"]
    root --> G["G 多语言·翻译·语音<br>5 个"]
    root --> H["H AIGC 应用栈<br>4 个"]
    root --> I["I 工具链/fork<br>2 个"]
    root --> J["J 清单与空仓<br>5 个"]
```

## 簇明细

| 簇 | 仓库 | 读者问题 | 关键词 | 入口 |
|---|---|---|---|---|
| A 多模态理解与统一模型 | Ovis、Ovis-U1、Omni-View、Parrot、TG-LLaVA、Wings（6） | 怎么让模型“看懂图/视频/3D”，并进一步统一生成？ | Ovis2.5、MMDiT、visual tokenizer、3D 多视角 | [02 多模态理解](02-multimodal-understanding.md) |
| B 多模态嵌入与检索 | Ovis-Omni-Embedding、Ovis-VL-Embedding（2） | 怎么把文本/图/视频/音频编码成可检索向量？ | MMEB、last-token hidden state、Qwen3.5 / Qwen2.5-Omni | [02 多模态理解](02-multimodal-understanding.md) |
| C 图像生成与偏好对齐 | Meissonic、CHATS、Diffusion-SDPO、TeEFusion、UNIC-Adapter、Ovis-Image（6） | 文生图怎么更快、更对齐、更可控？ | NAT、CFG 蒸馏、DPO 变体、适配器 | [03 生成与对齐](03-generation-and-alignment.md) |
| D 场景文本渲染与验证 | PixText、TextVerifier（2） | 图里的字写错了，怎么修、怎么判？ | 像素空间分组生成、IDS、视觉原型打分 | [03 生成与对齐](03-generation-and-alignment.md) |
| E 视频测试时扩展 | GEARS（1） | 视频扩散生成质量不稳，怎么在推理时救？ | Stage-Aware Scheduler、Candidate Recycler | [03 生成与对齐](03-generation-and-alignment.md) |
| F 推理与 Agent 评测 | Marco-o1、Marco-DeepResearch、complex-mcp、M3Bench（4） | 推理模型、深度检索 Agent 和工具沙箱怎么评？ | EDPO、HSCodeComp、DeepWideSearch、MCP 沙箱 | [04 推理与 Agent](04-reasoning-agent-and-language.md) |
| G 多语言·翻译·语音 | Marco-LLM、Marco-MT、Marco-Voice、Marco-Longspeech、TransBench（5） | 多语言/多文化建模、机器翻译和情感语音怎么做？ | Drop-Upcycling、M²PO、CSEMOTIONS | [04 推理与 Agent](04-reasoning-agent-and-language.md) |
| H AIGC 应用栈 | Pixelle-MCP、Pixelle-Studio、Pixelle-Video、ComfyUI-Copilot（4） | 怎么把模型/工作流变成普通人能用的应用？ | Workflow-as-MCP Tool、Skills、ComfyUI | [05 Pixelle 应用栈](05-pixelle-aigc-stack.md) |
| I 工具链与 fork | AutoGPTQ、flashinfer（2） | 量化与 LLM 推理内核用什么？ | GPTQ、推理内核库（均为 fork） | 本页 |
| J 论文清单与空仓 | Awesome-Agentic-Visual-Creation、Awesome-Multi-Image-Generation、Awesome-Unified-Multimodal-Models、BridgeEdit、ProgressOPD（5） | 还有哪些论文值得看？哪些仓库能暂时忽略？ | Awesome list、空仓 | 本页 |

> 计数校验：6 + 2 + 6 + 2 + 1 + 4 + 5 + 4 + 2 + 5 = **37**，与组织快照一致。[F-002]

## 三类仓库形态（决定你怎么读）

```mermaid
flowchart TB
    Q{"这个仓库里有可运行代码吗？"}
    Q -->|"有，且带 docs/tests"| R1["研究工程仓<br>Ovis · Ovis-Image · Ovis-U1 · PixText · TextVerifier"]
    Q -->|"有，但以应用编排为主"| R2["应用工程仓<br>Pixelle-MCP · Pixelle-Studio · Pixelle-Video · ComfyUI-Copilot"]
    Q -->|"只有 README + 权重链接"| R3["模型卡仓<br>Ovis-Omni-Embedding · Ovis-VL-Embedding"]
    Q -->|"只有 Markdown 清单"| R4["清单仓<br>三个 Awesome"]
    Q -->|"没有提交"| R5["空仓<br>BridgeEdit · ProgressOPD"]
```

| 形态 | 特点 | 示例仓库（非穷尽） | 阅读策略 |
|---|---|---|---|
| 研究工程仓 | 有可运行代码、常带 `docs/` 或 `tests/`、README 给论文与运行命令 | Ovis、Ovis-Image、Ovis-U1、Meissonic、CHATS、Diffusion-SDPO、TeEFusion、UNIC-Adapter、PixText、TextVerifier、Omni-View、Parrot、Wings、TG-LLaVA、Marco-o1、Marco-Voice、Marco-DeepResearch、complex-mcp、GEARS、M3Bench | 读 README 的“方法 + 运行命令”，再看 `docs/` 与关键源码 |
| 应用工程仓 | 应用编排为主，前端 + 后端 + 工作流 | Pixelle-MCP、Pixelle-Studio、Pixelle-Video、ComfyUI-Copilot | 读架构图与启动命令，关注工作流 / 工具 / 技能三层 |
| 模型卡 / 评测说明仓 | 主要是 README 与权重/数据链接，少量或无源码 | Ovis-Omni-Embedding、Ovis-VL-Embedding、TransBench、Marco-LLM（以子项目 README 为主）、Marco-MT | 读初始化方式、打分公式与 HF 权重页 |
| 清单仓 | Markdown 论文清单 + 图片 | 三个 Awesome | 当检索入口用，不当教程读 |
| 工具 fork | 第三方工具的 fork | AutoGPTQ、flashinfer | 当依赖参考，不归功于组织原创 |
| 占位 / 空仓 | 无提交或只有 LICENSE | BridgeEdit、ProgressOPD、Marco-Longspeech | 记录存在即可 |

确切清单、分支、commit 与文件数见[信源台账](../references/source-inventory.md)。

## 按问题找仓库（决策树）

```mermaid
flowchart TD
    Start{"我现在要做什么？"}
    Start -->|"看懂多模态 / 做统一模型"| A1["Ovis → Ovis2.5 → Ovis-U1"]
    Start -->|"把多模态内容变向量"| A2["Ovis-VL-Embedding / Ovis-Omni-Embedding"]
    Start -->|"文生图提速或对齐"| B1["TeEFusion / CHATS / Diffusion-SDPO"]
    Start -->|"可控编辑 / 指令适配"| B2["UNIC-Adapter"]
    Start -->|"图片里的文字写错"| B3["PixText（修） → TextVerifier（判）"]
    Start -->|"视频生成推理时增强"| B4["GEARS"]
    Start -->|"推理模型 / DeepResearch"| C1["Marco-o1 → Marco-DeepResearch → complex-mcp"]
    Start -->|"多语言 / 翻译 / 语音"| C2["Marco-LLM / Marco-MT / Marco-Voice / TransBench"]
    Start -->|"做 AIGC 应用或工作流"| D1["Pixelle-MCP / Studio / Video / ComfyUI-Copilot"]
```

## 组织命名里的“家谱”

- **Ovis 家族**：Ovis（理解主线）→ Ovis-U1（统一 3B）→ Ovis-Image（7B 文字渲染）+ Ovis-VL-Embedding / Ovis-Omni-Embedding（嵌入支线）。[F-022～F-045]
- **Marco 家族**：Marco-o1（推理）→ Marco-LLM（多语言）→ Marco-MT（翻译）→ Marco-Voice（语音）→ Marco-DeepResearch（Agent 检索）；`Marco-Longspeech` 仅有 LICENSE。[F-020、F-068～F-091]
- **Pixelle 家族**：Pixelle-MCP（工作流→MCP 工具）→ Pixelle-Studio（零代码 Agent 工作台）→ Pixelle-Video（短视频引擎，已有独立束）。[F-095～F-104]
- **对齐/生成支线**：Meissonic（NAT 基座）→ CHATS / Diffusion-SDPO / TeEFusion（训练/推理时对齐）→ UNIC-Adapter（适配器可控）。[F-046～F-052]

## 相关概念

- [组织全景](00-org-overview.md)
- [多模态理解与嵌入](02-multimodal-understanding.md)
- [生成、对齐与文字渲染](03-generation-and-alignment.md)
- [推理、Agent、多语言与语音](04-reasoning-agent-and-language.md)
- [Pixelle 应用栈](05-pixelle-aigc-stack.md)