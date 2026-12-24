---
type: Reference
title: ATH-MaaS 组织信源台账（37 个公开仓库）
description: ATH-MaaS（原 AIDC-AI）组织 37 个公开仓库的快照台账：簇归属、分支、commit、末次提交日期、许可证与规模，供全文事实编号回查。
tags: [ath-maas, 信源台账, 组织快照, 开源仓库, 版本固定]
generated:
  by: doubao-main-agent
  at: "2026-12-23T16:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-23T16:00:00+08:00"
status: stable
stale_after: "2027-06-30"
sources:
  - id: org
    resource: https://github.com/ATH-MaaS
  - id: facts
    resource: /references/facts.md
---

# ATH-MaaS 组织信源台账

## 快照口径（G0 信源稳定性）

- **采集日**：2026-12-23。采集对象是 GitHub 组织 `ATH-MaaS`（原 `AIDC-AI`）当时可见的全部 **37 个公开仓库**。
- **固定方式**：每个仓库登记 GitHub origin URL 加短 commit hash（`git rev-parse --short HEAD`）。正文、示例与事实只引用 GitHub 地址与 commit，不登记任何本机临时路径或 `file:///` 地址；要复现某仓快照，克隆后 checkout 到表内 hash 即可。
- **不固定分支**：`main` / `master` 只是快照时的默认分支名，不是引用依据。
- **空仓**：`BridgeEdit`、`ProgressOPD` 在快照时上游无任何 commit（`git rev-parse HEAD` 返回字面 `HEAD`），不登记 commit。
- **fork**：`AutoGPTQ`、`flashinfer` 是 fork 仓库，上游分别为 `AutoGPTQ/AutoGPTQ`、`flashinfer-ai/flashinfer`；本台账登记的是组织内 fork 的 HEAD，不代表上游最新。
- **统计口径**：“文件/py”来自 `git ls-files`（含 `Marco-Voice` 的 5 个 skip-worktree 路径与 `flashinfer` 的 5 个 submodule gitlink），与磁盘可见文件数（6,049，不含 `.git`）不同，两者不混用。

## 仓库清单

| 编号 | 仓库 | 簇 | 分支@HEAD | 末次提交 | 许可（仓库根文件） | 文件/py | 一句话 |
|---|---|---|---|---|---:|---:|---|
| P-01 | [AutoGPTQ](https://github.com/ATH-MaaS/AutoGPTQ/tree/345af4b) | 工具链/fork | main@`345af4b` | 2024-11-04 | MIT | 173 / 103 | GPTQ 大模型量化包（fork 自 AutoGPTQ/AutoGPTQ） |
| P-02 | [Awesome-Agentic-Visual-Creation](https://github.com/ATH-MaaS/Awesome-Agentic-Visual-Creation/tree/39e7e20) | 资源清单 | main@`39e7e20` | 2026-10-04 | 无 LICENSE 文件 | 4 / 0 | 智能体视觉创作论文清单 |
| P-03 | [Awesome-Multi-Image-Generation](https://github.com/ATH-MaaS/Awesome-Multi-Image-Generation/tree/ef953c3) | 资源清单 | main@`ef953c3` | 2026-05-16 | Apache 文本 | 12 / 0 | 多图生成资源合集 |
| P-04 | [Awesome-Unified-Multimodal-Models](https://github.com/ATH-MaaS/Awesome-Unified-Multimodal-Models/tree/c81ef56) | 资源清单 | main@`c81ef56` | 2026-03-24 | 无 LICENSE 文件 | 3 / 0 | 统一多模态模型论文清单 |
| P-05 | [BridgeEdit](https://github.com/ATH-MaaS/BridgeEdit) | 空仓 | — | — | 无 LICENSE 文件 | 0 / 0 | 上游空仓 |
| P-06 | [CHATS](https://github.com/ATH-MaaS/CHATS/tree/edbded1) | 图像生成/对齐 | main@`edbded1` | 2025-08-19 | Apache 文本 | 13 / 3 | ICML 2025，人类偏好对齐 + 测试时采样做文生图 |
| P-07 | [ComfyUI-Copilot](https://github.com/ATH-MaaS/ComfyUI-Copilot/tree/a5aa6ac) | AIGC 应用栈 | main@`a5aa6ac` | 2026-09-11 | MIT | 246 / 32 | ComfyUI 工作流开发副驾 v2.0.0 |
| P-08 | [complex-mcp](https://github.com/ATH-MaaS/complex-mcp/tree/7c01f92) | 评测/Agent | main@`7c01f92` | 2026-09-28 | MIT | 97 / 57 | ICML 2026，ComplexMCP 工具沙箱评测 |
| P-09 | [Diffusion-SDPO](https://github.com/ATH-MaaS/Diffusion-SDPO/tree/84fb241) | 图像生成/对齐 | main@`84fb241` | 2025-11-11 | Apache 文本 | 37 / 18 | 扩散模型的安全直接偏好优化（插拔式） |
| P-10 | [flashinfer](https://github.com/ATH-MaaS/flashinfer/tree/9bf8415) | 工具链/fork | main@`9bf8415` | 2025-07-15 | Apache 文本 | 665 / 179 | LLM 服务内核库（fork 自 flashinfer-ai/flashinfer） |
| P-11 | [Guided_Editing_for_Adaptive_Recycling_Search](https://github.com/ATH-MaaS/Guided_Editing_for_Adaptive_Recycling_Search/tree/6aa7de7) | 视频生成/推理扩展 | main@`6aa7de7` | 2026-09-01 | 无 LICENSE 文件 | 54 / 48 | GEARS：视频扩散的测试时扩展（SIGGRAPH Asia 2026 & TOG） |
| P-12 | [M3Bench](https://github.com/ATH-MaaS/M3Bench/tree/2e0e290) | 基准/评测 | main@`2e0e290` | 2024-12-15 | Apache 文本 | 84 / 73 | 多模态基准与 OmniEvalKit 工具箱 |
| P-13 | [Marco-DeepResearch](https://github.com/ATH-MaaS/Marco-DeepResearch/tree/383253e) | 推理/Agent | main@`383253e` | 2026-12-04 | Apache 文本 | 1254 / 761 | 面向真实与困难的 Agentic Search 家族 |
| P-14 | [Marco-LLM](https://github.com/ATH-MaaS/Marco-LLM/tree/f291775) | 多语言/文化 | main@`f291775` | 2026-07-30 | 无 LICENSE 文件 | 88 / 9 | 多语言多文化 LLM 与基准（Marco-MoE 等） |
| P-15 | [Marco-Longspeech](https://github.com/ATH-MaaS/Marco-Longspeech/tree/ac8fec1) | 语音 | main@`ac8fec1` | 2026-02-06 | Apache 文本 | 1 / 0 | 仅 LICENSE 文件，无 README 与源码 |
| P-16 | [Marco-MT](https://github.com/ATH-MaaS/Marco-MT/tree/66cd56e) | 多语言翻译 | master@`66cd56e` | 2026-07-16 | 无 LICENSE 文件 | 39 / 12 | 机器翻译（WMT2025 提交、M²PO 偏好优化） |
| P-17 | [Marco-o1](https://github.com/ATH-MaaS/Marco-o1/tree/4f99998) | 推理/Agent | main@`f99998` | 2026-06-17 | Apache 文本 | 96 / 28 | 开放大推理模型（v2.0.0，含 EDPO） |
| P-18 | [Marco-Voice](https://github.com/ATH-MaaS/Marco-Voice/tree/669d5af) | 语音 | main@`669d5af` | 2025-12-03 | Apache 文本 | 1516 / 578 | 统一表达性语音合成（音色克隆 + 情绪控制） |
| P-19 | [Meissonic](https://github.com/ATH-MaaS/Meissonic/tree/67e2538) | 图像生成 | main@`67e2538` | 2024-11-14 | Apache 文本 | 11 / 7 | NAT 架构文本到图像基座，1024² 消费级显卡 |
| P-20 | [Omni-View](https://github.com/ATH-MaaS/Omni-View/tree/ecb7e05) | 多模态理解/3D | main@`ecb7e05` | 2026-01-27 | Apache 文本 | 162 / 146 | ICLR 2026，统一 3D 多视角理解与生成 |
| P-21 | [Ovis](https://github.com/ATH-MaaS/Ovis/tree/e1916bf) | 多模态理解 | main@`e1916bf` | 2026-07-15 | Apache 文本 | 52 / 23 | Ovis 多模态大模型主线（Ovis2.5-2B/9B） |
| P-22 | [Ovis-Image](https://github.com/ATH-MaaS/Ovis-Image/tree/e3ffe86) | 图像生成/文字渲染 | main@`e3ffe86` | 2026-05-15 | Apache 文本 | 26 / 15 | 7B 文生图模型，专攻高质量文字渲染 |
| P-23 | [Ovis-Omni-Embedding](https://github.com/ATH-MaaS/Ovis-Omni-Embedding/tree/cf8859f) | 嵌入/检索 | master@`cf8859f` | 2026-09-28 | 无 LICENSE 文件 | 2 / 0 | 3B 全模态嵌入（文本/图/文档/视频/音频） |
| P-24 | [Ovis-U1](https://github.com/ATH-MaaS/Ovis-U1/tree/55b7ce2) | 统一多模态 | main@`55b7ce2` | 2025-12-02 | Apache 文本 | 15 / 6 | 3B 统一模型：理解 + 文生图 + 图像编辑 |
| P-25 | [Ovis-VL-Embedding](https://github.com/ATH-MaaS/Ovis-VL-Embedding/tree/66c600c) | 嵌入/检索 | master@`66c600c` | 2026-09-28 | 无 LICENSE 文件 | 2 / 0 | 9B/2B 视觉-语言嵌入（不含音频） |
| P-26 | [Parrot](https://github.com/ATH-MaaS/Parrot/tree/ea5bf22) | 多模态理解 | main@`ea5bf22` | 2025-06-12 | Apache 文本 | 202 / 133 | ICML 2025，多语言视觉指令微调与 MMMB 基准 |
| P-27 | [Pixelle-MCP](https://github.com/ATH-MaaS/Pixelle-MCP/tree/b30e749) | AIGC 应用栈 | main@`b30e749` | 2025-12-17 | MIT | 185 / 97 | ComfyUI + MCP + LLM 的多模态 AIGC 框架（PyPI `pixelle`） |
| P-28 | [Pixelle-Studio](https://github.com/ATH-MaaS/Pixelle-Studio/tree/6eea32f) | AIGC 应用栈 | main@`6eea32f` | 2026-02-27 | Apache 文本 | 327 / 95 | 零代码 AI 文件处理 Agent 工作台（Next.js + Python） |
| P-29 | [Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video/tree/848b054) | AIGC 应用栈 | main@`848b054` | 2026-06-14 | Apache 文本 | 313 / 117 | AI 全自动短视频引擎（已有独立知识包） |
| P-30 | [PixText](https://github.com/ATH-MaaS/PixText/tree/3ba8100) | 图像生成/文字渲染 | main@`3ba8100` | 2026-10-29 | Apache 文本 | 174 / 46 | 像素空间分组生成的场景文本精修 |
| P-31 | [ProgressOPD](https://github.com/ATH-MaaS/ProgressOPD) | 空仓 | — | — | 无 LICENSE 文件 | 0 / 0 | 上游空仓 |
| P-32 | [TeEFusion](https://github.com/ATH-MaaS/TeEFusion/tree/911e256) | 图像生成/推理加速 | main@`911e256` | 2025-07-25 | CC BY-NC 4.0 | 8 / 3 | ICCV 2025，把 CFG 蒸馏进文本嵌入 |
| P-33 | [TextVerifier](https://github.com/ATH-MaaS/TextVerifier/tree/b5df1bf) | 图像生成/文字渲染 | main@`b5df1bf` | 2026-10-22 | Apache 文本 | 17 / 7 | 中文渲染错误验证器（结构感知双塔 + 多原型打分） |
| P-34 | [TG-LLaVA](https://github.com/ATH-MaaS/TG-LLaVA/tree/0009eb8) | 多模态理解 | main@`0009eb8` | 2025-01-14 | Apache 文本 | 33 / 25 | AAAI 2025，文本引导视觉编码器 |
| P-35 | [TransBench](https://github.com/ATH-MaaS/TransBench/tree/747bd45) | 基准/评测 | main@`747bd45` | 2025-05-29 | 无 LICENSE 文件 | 5 / 0 | 行业导向多语言翻译评测基准 |
| P-36 | [UNIC-Adapter](https://github.com/ATH-MaaS/UNIC-Adapter/tree/1c8462d) | 图像生成/可控 | main@`1c8462d` | 2025-07-10 | MIT | 98 / 11 | CVPR 2025，统一图像指令适配器 |
| P-37 | [Wings](https://github.com/ATH-MaaS/Wings/tree/5dec325) | 多模态理解 | main@`5dec325` | 2024-12-28 | Apache 文本 | 45 / 21 | NeurIPS 2024，避免纯文本遗忘的多模态 LLM |

> 注：`P-11` 的目录名即长名 `Guided_Editing_for_Adaptive_Recycling_Search`，正文统一简称为 GEARS；`P-17` 的 commit 为 `4f99998`。

## 补充信源（非仓库、用于外部对照）

| 编号 | 信源 | 用途 | 证据级别 |
|---|---|---|---|
| X-01 | <https://github.com/ATH-MaaS> | 组织公开仓库列表（采集为 37 个） | 页面快照 |
| X-02 | <https://github.com/AIDC-AI/Pixelle-Video> | 旧组织名与仓库地址重定向关系（见已有束 [pixelle-video](../../../products/pixelle-video/index.md)） | 既有束已核 |
| X-03 | 各仓库 README 内标注的 arXiv / Hugging Face / 会议信息 | 论文与权重入口，正文标注为“作者自述/仓库标注” | 自述，未独立复现 |

## 关联

- 事实编号与统计：[facts.md](facts.md)
- 核验与勘误：[verification.md](verification.md)
- 返回：[信源索引](index.md) · [知识包首页](../index.md)