---
type: Concept
title: ATH-MaaS 组织全景：37 个仓库的全景地图
description: ATH-MaaS（原 AIDC-AI）2026-12-23 快照的组织画像：37 个公开仓库的规模、许可、时间线与四条主线，作为整套教程的地图页。
tags: [ath-maas, 组织画像, ovis, marco, pixelle, 全景图]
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

# ATH-MaaS 组织全景

`ATH-MaaS`（旧名 `AIDC-AI`）是一支以多模态模型、生成与对齐、推理 Agent、多语言与 AIGC 应用栈为主要产出的开源组织。本包以 **2026-12-23** 的 GitHub 组织快照（37 个公开仓库）为边界，把仓库按读者问题重新组织成一张可导航的知识地图。[F-001、F-002]

> **一句话结论**：这不是一个“单项目组织”，而是**以 Ovis（理解/统一模型）与 Marco（推理/多语言/语音）为两条研究纵轴、以 Pixelle 与 ComfyUI-Copilot 为应用横轴、以文字渲染质量与偏好对齐为 2025–2026 年新增支线**的多仓库组合。[F-021、F-024、F-068、F-095]

## 快照数字一览

| 指标 | 数值 | 口径 |
|---|---:|---|
| 公开仓库目录 | 37 | 组织快照 |
| 有提交 / 空仓 | 35 / 2 | `BridgeEdit`、`ProgressOPD` 为空 [F-003] |
| 受跟踪文件 | 6,059 | `git ls-files`（含 skip-worktree 与 gitlink）[F-007] |
| 磁盘可见文件 | 6,049 | 排除 `.git`；与 6,059 的差额为 10 [F-008] |
| `.py` 受跟踪文件 | 2,653 | `git ls-files -z` 口径 [F-009] |
| README / 缺 README | 34 / 3 | 缺 `BridgeEdit`、`Marco-Longspeech`、`ProgressOPD` [F-010] |
| `docs/` 仓库 / `tests/` 仓库 | 9 / 4 | 见 [03 生成与对齐](03-generation-and-alignment.md) 的工程形态表 [F-011、F-012] |
| 根目录 LICENSE 文件 | 27 有 / 10 无 | 21 Apache 文本、5 MIT、1 CC BY-NC 4.0 [F-013、F-014] |
| README 含 arXiv / HF 链接 | 29 / 24 | 文本匹配计数 [F-015、F-016] |
| 末次提交跨度 | 2024-11-04 → 2026-12-04 | 2024: 4，2025: 11，2026: 20 [F-017、F-018] |

## 组织时间线

```mermaid
timeline
    title ATH-MaaS 公开仓库的末次提交时间线（按年份）
    2024 : 打底四件套（AutoGPTQ / Meissonic / M3Bench / Wings）
    2025 : Ovis2（1 月）· TG-LLaVA · Parrot · CHATS · UNIC-Adapter · TeEFusion · Diffusion-SDPO · Marco-o1 · Marco-Voice · TransBench · Pixelle-MCP
    2026 : Omni-View · Pixelle-Studio · Ovis-Image · Pixelle-Video · Ovis2.5 · complex-mcp · Ovis 嵌入双仓 · PixText · GEARS · TextVerifier · Marco-DeepResearch
```

> 时间线按“仓库末次提交日期”归年，不等于首次发布日（例如 Ovis-U1 的发布新闻是 2025-06-28，但仓库末次提交在 2025-12-02）。[F-018、F-030]

## 四条主线（先看这张图）

```mermaid
flowchart TB
    org["ATH-MaaS（原 AIDC-AI）<br>37 个公开仓库"]

    subgraph L1["纵轴 A：多模态理解与统一模型"]
        ovis["Ovis 主线<br>Ovis2 / Ovis2.5"]
        u1["Ovis-U1<br>3B 理解+生成+编辑"]
        img["Ovis-Image<br>7B 文字渲染"]
        emb["Ovis 嵌入双仓<br>Omni / VL-Embedding"]
        other1["Parrot · TG-LLaVA<br>Wings · Omni-View"]
    end

    subgraph L2["纵轴 B：推理 · 多语言 · 语音"]
        o1["Marco-o1<br>推理模型 + EDPO"]
        dr["Marco-DeepResearch<br>6 个子项目"]
        mcp["complex-mcp<br>工具沙箱评测"]
        llm["Marco-LLM · Marco-MT<br>多语言/文化/翻译"]
        voice["Marco-Voice<br>语音合成"]
        tb["TransBench · M3Bench"]
    end

    subgraph L3["横轴 C：生成质量与对齐"]
        gen["Meissonic · CHATS<br>Diffusion-SDPO · TeEFusion"]
        ctrl["UNIC-Adapter<br>可控生成"]
        textq["PixText · TextVerifier<br>场景文本精修与验证"]
        gears["GEARS<br>视频扩散测试时扩展"]
    end

    subgraph L4["横轴 D：AIGC 应用栈"]
        pmcp["Pixelle-MCP<br>工作流变 MCP 工具"]
        pstudio["Pixelle-Studio<br>零代码 Agent 工作台"]
        pvideo["Pixelle-Video<br>短视频引擎（已有独立束）"]
        copilot["ComfyUI-Copilot<br>工作流副驾"]
    end

    org --> L1
    org --> L2
    org --> L3
    org --> L4
    u1 --> img
    u1 --> gen
    pmcp --> pvideo
    pstudio --> pvideo
```

## 组织统计的直观读法

| 观察 | 数字证据 | 你能怎么用 |
|---|---|---|
| 仓库规模高度不均 | `Marco-Voice` 1,516 文件、`Marco-DeepResearch` 1,254 文件；3 个 Awesome 清单仅 3–12 文件 [P-13、P-18] | 学习时按“代码仓 / 论文仓 / 清单仓”区别对待 |
| 2026 年是发布高峰 | 35 个有提交仓库中 20 个末次提交在 2026 年 [F-018] | 组织仍在活跃迭代；引用时固定 commit |
| 开源许可以 Apache 为主 | 27 个含 LICENSE 的仓库里 21 个 Apache 文本、5 个 MIT、1 个 CC BY-NC [F-014] | 商用前逐仓确认；`TeEFusion` 是唯一明确非商用 |
| 10 个仓库无 LICENSE 文件 | 多为 Awesome 清单、README 型嵌入模型、Marco-LLM/MT/TransBench 等 [F-013] | “无许可证文件 ≠ 可自由使用”，引用时需谨慎 |
| 论文与代码打包 | 29 个 README 含 arXiv 链接，24 个含 HF 链接 [F-015、F-016] | 一个仓库通常对应“论文 + 权重 + 训练/推理代码”三件套 |

## 与其他知识包的边界

- **`Pixelle-Video` 不重复写**：已有独立束 [jishu/ai/products/pixelle-video](../../../products/pixelle-video/index.md)，本包只在 [Pixelle 应用栈](05-pixelle-aigc-stack.md) 里做组织内定位与横向关系。
- **只做组织级全景**：单个仓库不拆成独立束；深入某个项目时，按本包“仓库入口”给出 GitHub 地址与 commit，再按需单独建束。
- **不含 star 数、融资、商业数据**：这些不是仓库快照能核实的事实。

## 推荐阅读顺序

1. 先读 [能力地图与分类学](01-taxonomy-map.md)，知道 37 个仓库怎么分簇、按问题怎么找。
2. 想理解模型能力，读 [多模态理解与嵌入](02-multimodal-understanding.md) 与 [生成、对齐与文字渲染](03-generation-and-alignment.md)。
3. 想理解 Agent 与语言能力，读 [推理、Agent、多语言与语音](04-reasoning-agent-and-language.md)。
4. 想做应用或看工程文化，读 [Pixelle 应用栈](05-pixelle-aigc-stack.md) 与 [工程模式与洞察](06-patterns-and-insights.md)。
5. 需要动手时，从 [示例索引](../examples/index.md) 选一条最小路径。

## 相关概念

- [能力地图与分类学](01-taxonomy-map.md)
- [多模态理解与嵌入](02-multimodal-understanding.md)
- [生成、对齐与文字渲染](03-generation-and-alignment.md)
- [信源台账](../references/source-inventory.md) · [事实台账](../references/facts.md)