---
type: Concept
title: 推理、Agent、多语言与语音：Marco 家族全解
description: 梳理 Marco-o1、Marco-DeepResearch 六个子项目、complex-mcp 工具沙箱、Marco-LLM 多语言模型与 Marco-MT / Marco-Voice / TransBench 的定位与数据。
tags: [marco-o1, marco-deepresearch, complex-mcp, marco-llm, marco-mt, marco-voice, transbench]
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

# 推理、Agent、多语言与语音

“Marco”是 ATH-MaaS 的另一条品牌线：从推理模型 Marco-o1 出发，延伸到深度检索 Agent、工具沙箱评测、多语言/多文化 LLM、机器翻译和语音合成。本页按“推理 → Agent → 评测 → 语言 → 翻译 → 语音”的顺序组织。

## 全景关系

```mermaid
flowchart TB
    O1["Marco-o1<br>推理模型 · EDPO"] --> DR["Marco-DeepResearch<br>Agentic Search 六子项目"]
    DR --> MCP["complex-mcp<br>MCP 工具沙箱评测"]
    DR --> M3["M3Bench / OmniEvalKit<br>多模态基准"]
    LLM["Marco-LLM<br>多语言 & 多文化"] --> MT["Marco-MT<br>WMT2025 · M²PO"]
    LLM --> TB["TransBench<br>行业翻译评测"]
    V["Marco-Voice<br>情感语音合成"]
    L["Marco-Longspeech<br>仅 LICENSE"]
```

> 连线表示主题上的上下游/互补关系，并非代码依赖。

## Marco-o1：推理模型与 EDPO

| 项 | 记录 |
|---|---|
| 版本 | README 徽章 Version 2.0.0 |
| 原始论文 | arXiv 2411.14405 |
| 代码结构 | `src/v1`、`src/v2`、`src/v3`、`src/DEPO`、`src/tools` |
| EDPO | 2025-02-09 新闻提出 Difficulty-Estimated Policy Optimization：基于在线数据难度选择器；摘要称平均提升 2.4% |
| 后续论文 | 《A State-Transition Framework for Efficient LLM Reasoning》arXiv 2602.01198，ICLR 2026 接收 |

[F-068、F-069、F-070]

**读代码入口**：`src/DEPO` 对应 EDPO 算法，`src/v1~v3` 是三代推理实现，`src/tools` 是配套工具脚本。[F-068]

## Marco-DeepResearch：六个子项目

README 将其定位为“面向真实、困难的 Agentic Search”的家族，`Marco-DeepResearch-Family/` 下正好 6 个项目：[F-071]

```mermaid
flowchart LR
    subgraph DR["Marco-DeepResearch 家族"]
        H["HSCodeComp<br>层级规则应用<br>ACL 2026 Best Resource"]
        D["DeepWideSearch<br>又宽又深的检索<br>arXiv 2510.20168"]
        T["Table-as-Search<br>结构化规划<br>ACL 2026 Findings"]
        U["UMEM<br>自演化记忆<br>ICML 2026"]
        S["Search2Skill<br>检索蒸馏技能<br>AAAI 2027"]
        A["Marco-Agent-DeepResearch<br>8B Agent 与模型"]
    end
```

| 子项目 | 任务 | 论文 / 会议 | README 自述亮点 |
|---|---|---|---|
| HSCodeComp | 层级规则应用（HS 编码归类） | arXiv 2510.19631；ACL 2026 Best Resource Paper | 10 位码准确率：Marco Agent 65.0%，人类专家 95.0%，GPT-5 系 agent 46.8% |
| DeepWideSearch | 深而宽的信息检索 | arXiv 2510.20168 | 平均 414 个信息单元、4.21 步推理深度；A-MapReduce 79.09% Core Entity Accuracy |
| Table-as-Search | 长程 Agent 检索的结构化规划 | ACL 2026 Findings | — |
| UMEM | 统一记忆抽取与管理 | ICML 2026 | 主张避免“死记硬背陷阱” |
| Search2Skill | 从外部检索蒸馏可复用技能 + rubric-based RL | AAAI 2027（2026-12 新闻） | 比直接推理 +8.3%–9.3% |
| Marco-Agent-DeepResearch | 深度检索 Agent 与 8B 模型 | 技术报告 arXiv 2603.28376 | 发布 `Marco-DeepResearch-8B` |

[F-071～F-075]

> **怎么读这些数字**：HSCodeComp 的“人类 95.0% vs AI 46.8%”表达的是**领域任务仍有巨大差距**；“Marco Agent 65.0% vs GPT-5 系 46.8%”是同一页的另一组对照。两组数字口径不同，README 摘要与正文分别陈述，本包原样登记并标注自述。[F-073]

## complex-mcp：把“工具很多很乱”变成可评测的沙箱

- ICML 2026 论文 ComplexMCP，arXiv 2605.10787；README 自述 **“over 300 tools across 7 stateful sandboxes”**。[F-076]
- 结构上分两半：[F-077、F-078]

```mermaid
flowchart TB
    C["complex-mcp"]
    C --> S["servers/：8 个无状态工具服务<br>chem · crypto · graphs · lang · math · osint · time · unit"]
    C --> W["software/：7 个有状态软件沙箱 + utils<br>LightFlight · LightNews · LightShop · LightStock<br>LightSystem · LightTalk · LightWeather"]
    S --> B["benchmark/ + client/ + config/<br>general.yaml · light.yaml"]
    W --> B
    B --> R["python run_benchmark.py<br>--tool-config config/general.yaml --model [model]"]
```

- 脚本统计 `@(mcp|app|server).tool` 装饰器 **330 处**（原始匹配数，不是去重工具名数），与 README “over 300 tools” 一致。[F-079]
- 运行方式（README）：`docker build -t complexmcp:latest .` 后 `docker run -d --name complexmcp ...`，映射端口 `8000-8007` 与 `9000-9006`；随后 `python run_benchmark.py --tool-config config/general.yaml --model [model]`。[F-080]
- 规模：97 个受跟踪文件、57 个 `.py`，含 `tests/`。[F-094、F-092]

**为什么值得看**：它把“动态、相互依赖、大规模工具调用”做成可复现的评测环境——既有轻量无状态 server，又有带状态的 `Light*` 沙箱，覆盖工具调用的“状态依赖”难点。[F-076、F-078]

## M3Bench / OmniEvalKit

- M3Bench 仓库是 **OmniEvalKit** 的 frequently updated version（上游 `Now-Join-Us/OmniEvalKit`），论文 arXiv 2412.06693。[F-060]
- 目录：`data`、`dataloaders`、`evals`、`models`；84 个受跟踪文件、73 个 `.py`。[F-060、F-093]
- 定位：模块化、轻量的 LLM 及其全模态扩展评测工具箱。[F-060]

## Marco-LLM：多语言与多文化

四个子项目（README 新闻 2026-04）：[F-081]

| 子项目 | 内容 | 关键数字（自述） |
|---|---|---|
| CulturAll | 多语言多文化能力基准 | 14 语言、51 地区、16 主题、2,610 样本 |
| DetectRL-X | LLM 生成文本检测 | 8 语言、6 域、4 个商用 LLM、8 维度；ACL 2026 |
| Marco-Bench-MIF | 深度本地化多语言指令遵循 | 30 语言，ACL 2025；机器翻译会低估模型 7–22% |
| Marco-MoE | 稀疏多语言 MoE 模型族 | 见下表 |

Marco-MoE 的模型族（Base 均由 `Qwen3-0.6B-Base` 经 **Drop-Upcycling** 升级）：[F-082]

| 模型 | 总参 | 激活 | 激活比 | 语言数 |
|---|---:|---:|---:|---:|
| Marco-Nano-Base | 8B | 0.6B | 7.5% | 29 |
| Marco-Mini-Base | 17.3B | 0.86B | 5% | 29 |
| Marco-Mini-Global-Base | 17.3B | 0.86B | 5% | 64 |

README 自述 Instruct 版得分 75.5（英文均分）与 71.0（文化/区域），预训练语料 5.1T tokens、四阶段课程。[F-082]

## Marco-MT：WMT2025 与 M²PO

- 提交 WMT2025 General MT 任务；README 自述 13 个语言方向获 **12 枚奖牌（6 金 4 银 2 铜）**，EN→ZH 排名第 1。[F-083]
- 子目录 `MMPO/` 对应 ACL 2026 Main 论文 **M²PO**（Multi-Perspective Multi-Pair Preference Optimization）。[F-083]
- 仓库根目录无 LICENSE 文件；README 徽章写 Apache 2.0，需按官方仓库页确认。[F-084、F-013]

## Marco-Voice：统一框架下的音色克隆、情绪控制与跨语言合成

- arXiv 2508.02038；统一框架覆盖 voice cloning、emotion control、cross-lingual synthesis。[F-085]
- 方法要点：speaker–emotion 解耦（in-batch contrastive learning）+ rotational emotional embedding。[F-085]
- 数据集 CSEMOTIONS：约 10.2 小时普通话、6 位母语专业说话人；情绪展示列 7 类：Neutral、Happy、Sad、Angry、Fearful、Surprise、Playfulness。[F-086]
- 目录：`Dataset`、`Evaluation`、`Models`、`Test_set`、`Training`、`Utils`、`third_party`、`tools`；1,516 个受跟踪文件、578 个 `.py`，是全组织最大的仓。[F-087]
- **Windows 注意**：上游 5 个路径含冒号目录，Windows 下无法检出，已标记 `skip-worktree`；要在 Linux/WSL 完整检出。[F-019]

## TransBench：面向工业的翻译评测

| 维度 | 指标 | 数据 |
|---|---|---|
| General | BLEU | 通用翻译 |
| E-Commerce | E-MOS | 电商 |
| Cultural Localization | Accuracy | 文化适配 |

- 覆盖 16+ 语言；数据集含 E-Commerce、Customer Service、Cultural Adaptation、Stress Testing。[F-088]
- 作者单位标注为 Alibaba International Digital Commerce 与北京语言大学。[F-089]
- 仓库只有 5 个受跟踪文件、0 个 `.py`；根目录无 LICENSE 文件，README 徽章写 CC BY 4.0。[F-089、F-090]

## 小仓库：Marco-Longspeech 与空白仓

- `Marco-Longspeech` 只有 1 个 LICENSE（Apache 文本），无 README、无源码，不猜测其内容。[F-020、F-091]

## 选型速查

| 我要做什么 | 看这个 |
|---|---|
| 推理模型 / 难度估计策略优化 | Marco-o1（`src/DEPO`） |
| 深度检索 Agent 的基准与方法 | Marco-DeepResearch 六子项目 |
| 评测 LLM 在复杂工具沙箱中的表现 | complex-mcp |
| 评测 LLM / 全模态模型 | M3Bench（OmniEvalKit） |
| 做多语言多文化模型 | Marco-LLM（Marco-MoE） |
| 做机器翻译 / 翻译评测 | Marco-MT、TransBench |
| 做情感语音 / 音色克隆 | Marco-Voice |

## 相关概念

- [组织全景](00-org-overview.md)
- [生成、对齐与文字渲染](03-generation-and-alignment.md)
- [Pixelle 应用栈](05-pixelle-aigc-stack.md)
- [事实台账](../references/facts.md)