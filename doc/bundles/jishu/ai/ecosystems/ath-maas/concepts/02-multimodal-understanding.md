---
type: Concept
title: 多模态理解与嵌入：从 Ovis 到 Omni-View
description: 解析 Ovis 主线（Ovis2 → Ovis2.5 → Ovis-U1 → Ovis-Image）、两代 Ovis 嵌入模型，以及 Parrot、TG-LLaVA、Wings、Omni-View 四条旁支的设计要点。
tags: [ovis, ovis2.5, ovis-u1, ovis-image, 多模态嵌入, parrrot, tg-llava, omni-view]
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

# 多模态理解与嵌入

ATH-MaaS 在多模态方向最成体系的一条线是 **Ovis**：从 2024-06 的 Ovis1.0 一路迭代到 2025-08 的 Ovis2.5，再分叉出统一模型 Ovis-U1、文字渲染模型 Ovis-Image，以及 2026-09 的两代嵌入模型。本页把这条线拉直，再补齐四条旁支。

## 家族谱系

```mermaid
flowchart LR
    O10["Ovis1.0<br>2024-06-14"] --> O2["Ovis2<br>2025-01-26<br>1/2/4/8/16/34B"]
    O2 --> U1["Ovis-U1<br>3B 统一模型<br>2025-06-28 发布"]
    O2 --> O25["Ovis2.5<br>2025-08-15<br>2B / 9B"]
    U1 --> IMG["Ovis-Image<br>7B 文字渲染"]
    O25 -.-> EMB1["Ovis-VL-Embedding<br>9B / 2B · 2026-09-28"]
    U1 -.-> EMB2["Ovis-Omni-Embedding<br>3B 全模态 · 2026-09-28"]
    O2 -.-> P["旁支：Parrot · TG-LLaVA<br>Wings · Omni-View"]
```

> 实线表示 README 明示的版本演进（Ovis1.0 → Ovis2 → Ovis2.5 来自 Ovis README 新闻；Ovis-U1 → Ovis-Image 来自 “Built upon Ovis-U1”）；虚线表示同族/同组织但 README 未直接声明依赖，仅作谱系参考。[F-022、F-023、F-024、F-030、F-033、F-036、F-039]

## Ovis 主线：Ovis2 → Ovis2.5

| 版本 | 发布时间 | 规格 | 关键自述 | 证据 |
|---|---|---|---|---|
| Ovis1.0 | 24/06/14 | — | “the inaugural version of the Ovis model” | [F-022] |
| Ovis2 | 25/01/26 | 1/2/4/8/16/34B | 小模型表现、推理、视频与多图、多语言 OCR、高分辨率 | [F-023] |
| Ovis2.5 | 25/08/15 | 2B / 9B | native-resolution 视觉感知、thinking mode、STEM/图表/grounding/视频 | [F-024] |

Ovis2.5 的模型组合（README 表）：

| 模型 | 视觉塔 | 语言模型 | 技术报告 |
|---|---|---|---|
| Ovis2.5-2B | `siglip2-so400m-patch16-512` | `Qwen3-1.7B` | arXiv 2508.11737 |
| Ovis2.5-9B | `siglip2-so400m-patch16-512` | `Qwen3-8B` | arXiv 2508.11737 |

[F-025、F-026]

### 代码怎么读（已 Grep 验证）

```text
Ovis/ovis/model/
├── configuration_ovis.py
├── conversation_formatter.py
├── modeling_ovis.py      # class VisualEmbedding, VisualTokenizer, OvisPreTrainedModel, Ovis
└── vit/
    ├── configuration_siglip2_navit.py
    └── modeling_siglip2_navit.py
```

- `modeling_ovis.py` 的 4 个顶层类恰好是：`VisualEmbedding(torch.nn.Embedding)`、`VisualTokenizer(torch.nn.Module)`、`OvisPreTrainedModel(PreTrainedModel)`、`Ovis(OvisPreTrainedModel)`。[F-027]
- `vit/` 下是 SigLIP2 的 NaViT 风格实现（配置 + 模型两个文件）。[F-028]
- README 标注的验证环境：Python 3.10、Torch 2.4.0、Transformers 4.51.3、DeepSpeed 0.15.4。[F-029]
- `docs/` 下有 `Ovis2_5_Tech_Report.pdf`、`OvisOCR2_Tech_Report.pdf`、`Ovis25_arch.png`，可配合架构图阅读。[F-065]

> **学习提示**：读 Ovis 源码时，先看 `VisualTokenizer` 如何把图像 patch 变成视觉 token，再看 `Ovis` 如何把视觉 token 嵌入文本序列；`conversation_formatter.py` 负责多轮/多图的对话格式拼装。

## Ovis-U1：一个 3B 模型同时做理解、生成、编辑

| 维度 | README 记录 |
|---|---|
| 参数规模 | 3B |
| 覆盖任务 | 多模态理解、文生图、图像编辑 |
| 关键结构 | diffusion-based visual decoder（MMDiT）+ bidirectional token refiner |
| 自述分数 | OpenCompass 69.6、DPG-Bench 83.72、ImgEdit-Bench 4.00 |
| 仓库形态 | 根目录 5 个测试脚本：`test_img_to_txt.py`、`test_multi_img_to_txt.py`、`test_txt_to_img.py`、`test_img_edit.py`、`test_txt_to_txt.py` |
| 技术报告 | arXiv 2506.23044 |

[F-030、F-031、F-032]

**怎么看这三个分数**：它们在 README 中分别对应“理解 / 生成 / 编辑”三类基准，作者用它们说明一个 3B 模型可以同时覆盖三类任务；本包未复现，引用时请带“README 自述”。[F-032]

## Ovis-Image：7B 专攻文字渲染

- 定位：基于 Ovis-U1 的 **7B 文生图模型**，针对高质量文字渲染优化。[F-033]
- 作者表述：文本渲染质量可比 20B 级 Qwen-Image，在文字中心场景竞争 GPT4o；单张高端 GPU 可运行。[F-034]
- 生态接入（README 列出）：vllm-omni、stable-diffusion.cpp、diffusers（PR 12740）、ComfyUI（PR 11030）；`diffusers>=0.36.0` 提供 `OvisImagePipeline`。[F-035]
- 代码形态：`ovis_image/model/` 含 `ovis/` 子目录、`autoencoder.py`、`hf_embedder.py`、`layers.py`、`model.py`、`ops.py`、`tokenizer.py` 等，共 15 个 `.py`。[F-067]

> **与 [PixText / TextVerifier](03-generation-and-alignment.md) 的关系**：Ovis-Image 是“把字生成好”的基座方向；PixText 是“把已有的错误文字修好”；TextVerifier 是“判断字有没有写错”。三者构成一条**生成 → 精修 → 验证**的文字渲染质量链。

## 两代嵌入模型：Ovis-VL-Embedding 与 Ovis-Omni-Embedding

| 对比项 | Ovis-VL-Embedding | Ovis-Omni-Embedding |
|---|---|---|
| 规模 | 9B / 2B | 3B |
| 初始化基座 | `Qwen3.5-9B` / `Qwen3.5-2B` | `Qwen2.5-Omni-3B` |
| 向量维度 | 4096 / 2048 | — |
| 输入模态 | 文本、图像、视觉文档、视频、交错多模态（不含音频） | 文本、图像、视觉文档、视频、音频、交错多模态 |
| 结构处理 | 去掉语言模型头，取最后一个非 padding token 的 final hidden state，无额外投影头 | 移除 Talker 与语言模型头，取最后一个非 padding token 的 final hidden state |
| 自述成绩 | MMEB 78 数据集：9B 81.13 / 2B 77.46 | MMEB-v3 190 数据集：58.46（+5.19） |
| 仓库形态 | 仅 2 个文件（README + logo） | 仅 2 个文件（README + logo） |
| 技术报告 | arXiv 2609.25165 | arXiv 2609.25165 |

[F-036～F-040、F-110]

```mermaid
flowchart LR
    Q["Qwen 系列多模态骨干"] --> RM["移除 LM head<br>（Omni 还移除 Talker）"]
    RM --> H["取最后一个非 padding token 的<br>final hidden state"]
    H --> V["直接作为检索 embedding"]
    V --> B["MMEB / MMEB-v3 打分"]
```

**值得注意的工程选择**：两个嵌入仓库都没有训练独立投影头或模态塔，而是直接复用原骨干的隐藏状态。这让“换骨干即换模型”，但也把语义粒度绑在骨干的最后一层上。仓库本身只有 README 与权重链接，要读实现需要看基座模型代码或论文（本包未核）。[F-037、F-039]

## 四条旁支

| 仓库 | 年份 / 会议 | 核心主题 | 一句话要点 |
|---|---|---|---|
| Parrot | ICML 2025 | 多语言视觉指令微调 | 文本引导的视觉 token 对齐 + MoE 多语言对齐；发布 MMMB 基准（6 语言、15 类、12,000 题）[F-041] |
| TG-LLaVA | AAAI 2025 | 文本引导视觉编码 | 用可学习 latent embeddings 把文本指令桥接到视觉编码器，并加入高分辨率局部 patch 信息；基于 LLaVA-1.5 [F-043] |
| Wings | NeurIPS 2024 | 多模态 LLM 避免文本遗忘 | 强调多模态训练中纯文本能力不退化；发布 `Wings-Qwen1_5-8B` [F-044] |
| Omni-View | ICLR 2026 | 3D 多视角理解 + 生成 | understanding model + texture module + geometry module 三件套，两阶段训练，自述 VSI-Bench 55.4 [F-045] |

- `Parrot/parrot/` 的目录结构：`model`、`train`、`deploy`、`utils`，以及 `parap_qwen2`、`moe_model`、`multimodal_encoder`（clip / siglip）。[F-042]
- 旁支仓库多为“论文复现仓”形态：Parrot 有 `train` / `deploy` 目录，Wings 有 `trainer.py` 与 `model` 目录，TG-LLaVA 的代码集中在 `tg_llava/model` 并含 Qformer 等模块。[F-042、F-043、F-044]

## 怎么选：理解 / 嵌入 / 3D 一页决策

```mermaid
flowchart TD
    Q{"目标是什么？"}
    Q -->|"通用多模态理解，要轻量可部署"| A["Ovis2.5-2B / 9B"]
    Q -->|"一个模型同时理解 + 生成 + 编辑"| B["Ovis-U1"]
    Q -->|"只做文字渲染的 7B 文生图"| C["Ovis-Image"]
    Q -->|"做多模态检索/向量库"| D["Ovis-VL-Embedding（不要音频）<br>Ovis-Omni-Embedding（要音频）"]
    Q -->|"做 3D / 多视角理解"| E["Omni-View"]
    Q -->|"研究多语言视觉指令"| F["Parrot"]
```

## 相关概念

- [组织全景](00-org-overview.md)
- [生成、对齐与文字渲染](03-generation-and-alignment.md)
- [推理、Agent、多语言与语音](04-reasoning-agent-and-language.md)
- [信源台账](../references/source-inventory.md)