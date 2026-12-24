---
type: Reference
title: ATH-MaaS 组织事实登记（F-001～F-112）
description: 对 ATH-MaaS 组织 37 个公开仓库快照的唯一编号事实台账：组织画像、集群归属、代码结构、论文与自述数字，全部来自 README 与目录实测。
tags: [ath-maas, 事实台账, 组织画像, 计数断言, 证据层级]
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
    resource: source-inventory.md
  - id: org
    resource: https://github.com/ATH-MaaS
---

# ATH-MaaS 组织事实登记

唯一事实台账，编号 F-001～F-112，共 112 条。正文中的 F 编号均回指本表；来源键 P-xx 对应[信源台账](source-inventory.md)的仓库编号。**证据级别**分为：

- `实测`：本次快照对仓库目录 / `git ls-files` / 源码 Grep 的直接计数；
- `README 自述`：仓库 README / 论文摘要里的宣称，未独立复现；
- `仓库标注`：README 中的 arXiv 号、HF 模型名、会议名等元数据，未另行核对论文原文。

> 本表只记录“代码与文档里写了什么、目录里有什么”，解释与评价放在 concepts 的洞察章节。

## A. 组织与快照（F-001～F-021）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-001 | GitHub 组织名为 `ATH-MaaS`，旧名 `AIDC-AI`；组织本地说明将其写为「Alibaba Token Hub 的 Model-as-a-Service 团队」 | 仓库外说明 / 既有束互证 |
| F-002 | 2026-12-23 的组织快照列出 37 个公开仓库 | 实测（GitHub API 列表，采集日） |
| F-003 | 37 个目录中 35 个有提交，2 个为空仓：`BridgeEdit`、`ProgressOPD` | 实测（git ls-files 为空） |
| F-004 | `AutoGPTQ`、`flashinfer` 是 fork，上游分别为 `AutoGPTQ/AutoGPTQ`、`flashinfer-ai/flashinfer` | 仓库外说明 / 仓库描述 |
| F-005 | 37 个仓库的 `origin` 均为 `git@github.com:ATH-MaaS/<repo>.git` | 实测 |
| F-006 | 快照时默认分支：34 个 `main`，3 个 `master`（`Marco-MT`、`Ovis-Omni-Embedding`、`Ovis-VL-Embedding`） | 实测 |
| F-007 | 37 仓 `git ls-files` 合计 6,059 个受跟踪文件 | 实测 |
| F-008 | 磁盘可见文件 6,049 个（排除 `.git`，含隐藏文件）；与受跟踪 6,059 的差额 10 = Marco-Voice 5 个 skip-worktree 路径 + flashinfer 5 个 submodule gitlink | 实测（独立脚本复核） |
| F-009 | 受跟踪 `.py` 文件 2,653 个 | 实测 |
| F-010 | 34 个仓库有 `README.md`；缺 README 的 3 个为 `BridgeEdit`、`Marco-Longspeech`、`ProgressOPD` | 实测 |
| F-011 | 9 个仓库含 `docs/` 目录：AutoGPTQ、flashinfer、Ovis、Ovis-Image、Ovis-U1、Pixelle-MCP、Pixelle-Video、PixText、TextVerifier | 实测 |
| F-012 | 4 个仓库含 `tests/` 目录：AutoGPTQ、complex-mcp、flashinfer、PixText | 实测 |
| F-013 | 10 个仓库根目录无 `LICENSE*` 文件：Awesome-Agentic-Visual-Creation、Awesome-Unified-Multimodal-Models、BridgeEdit、GEARS、Marco-LLM、Marco-MT、Ovis-Omni-Embedding、Ovis-VL-Embedding、ProgressOPD、TransBench | 实测 |
| F-014 | 27 个仓库根目录含 `LICENSE*` 文件：21 个文本含 `Apache License`，5 个含 `MIT License`（AutoGPTQ、ComfyUI-Copilot、complex-mcp、Pixelle-MCP、UNIC-Adapter），1 个为 CC BY-NC 4.0（TeEFusion） | 实测 |
| F-015 | 29 个仓库 README 含 `arxiv.org` 链接 | 实测 |
| F-016 | 24 个仓库 README 含 `huggingface.co` 链接 | 实测 |
| F-017 | 35 个有提交仓库的末次提交日期范围：最早 2024-11-04（AutoGPTQ），最晚 2026-12-04（Marco-DeepResearch） | 实测 |
| F-018 | 按末次提交年份：2024 年 4 个、2025 年 11 个、2026 年 20 个 | 实测 |
| F-019 | `Marco-Voice` 有 5 个上游路径含冒号目录，Windows 无法检出；其余 1,511 个受跟踪文件已检出，这 5 个路径标记为 `skip-worktree`（`git ls-files -v` 可见 `S` 前缀） | 实测 |
| F-020 | `Marco-Longspeech` 仓库仅 1 个受跟踪文件（LICENSE，Apache 文本），无 README 与源码 | 实测 |
| F-021 | `Pixelle-Video` 已有独立知识包 `jishu/ai/products/pixelle-video`；该包记载旧组织名 `AIDC-AI` 可重定向到 `ATH-MaaS` | 既有束（只读引用） |

## B. 多模态理解与嵌入（F-022～F-045）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-022 | Ovis README 新闻条目：Ovis1.0 于 24/06/14 发布 | 仓库标注 |
| F-023 | Ovis README 新闻条目：Ovis2（1/2/4/8/16/34B）于 25/01/26 发布；25/03/25 宣布量化版本 | 仓库标注 |
| F-024 | Ovis2.5-2B / 9B 于 25/08/15 发布；README 列出的特性含 native-resolution visual perception、thinking mode，以及 STEM、图表分析、grounding、视频理解 | README 自述 |
| F-025 | Ovis2.5 模型表：2B = `siglip2-so400m-patch16-512` 视觉塔 + `Qwen3-1.7B` 语言模型；9B = 同一视觉塔 + `Qwen3-8B` | 仓库标注 |
| F-026 | Ovis 技术报告标注为 arXiv 2508.11737 | 仓库标注 |
| F-027 | `Ovis/ovis/model/modeling_ovis.py` 定义 4 个类：`VisualEmbedding`、`VisualTokenizer`、`OvisPreTrainedModel`、`Ovis` | 实测（Grep `^class`） |
| F-028 | `Ovis/ovis/model/` 目录另有 `configuration_ovis.py`、`conversation_formatter.py`；`vit/` 子目录含 `configuration_siglip2_navit.py`、`modeling_siglip2_navit.py` | 实测 |
| F-029 | Ovis README 写明测试环境：Python 3.10、Torch 2.4.0、Transformers 4.51.3、DeepSpeed 0.15.4 | README 自述 |
| F-030 | Ovis-U1 是 3B 统一模型，覆盖多模态理解、文生图与图像编辑；技术报告标注 arXiv 2506.23044；README 新闻列出 Ovis-U1-3B 于 2025-06-28 发布 | README 自述 / 仓库标注 |
| F-031 | Ovis-U1 README 写明其结构含 diffusion-based visual decoder（MMDiT）与 bidirectional token refiner | README 自述 |
| F-032 | Ovis-U1 README 自述分数：OpenCompass 69.6、DPG-Bench 83.72、ImgEdit-Bench 4.00；根目录 5 个测试脚本 `test_img_to_txt.py`、`test_multi_img_to_txt.py`、`test_txt_to_img.py`、`test_img_edit.py`、`test_txt_to_txt.py` | README 自述 / 实测文件名 |
| F-033 | Ovis-Image 是基于 Ovis-U1 的 7B 文生图模型，README 写明其针对高质量文字渲染优化；技术报告标注 arXiv 2511.22982 | README 自述 / 仓库标注 |
| F-034 | Ovis-Image README 自述文本渲染质量可与 20B 级 Qwen-Image 相比、在文字中心场景竞争 GPT4o，并写明可在单张高端 GPU 运行 | README 自述 |
| F-035 | Ovis-Image README 列出其已被 vllm-omni、stable-diffusion.cpp、diffusers（PR 12740）、ComfyUI（PR 11030）接入；`diffusers>=0.36.0` 提供 `OvisImagePipeline` | README 自述 |
| F-036 | `Ovis-Omni-Embedding` 仓库仅 2 个受跟踪文件（README 与 logo）；权重位于 Hugging Face `ATH-MaaS/Ovis-Omni-Embedding-3B`；技术报告 arXiv 2609.25165 | 实测 / 仓库标注 |
| F-037 | Ovis-Omni-Embedding-3B 为 3B 全模态嵌入模型，由 `Qwen2.5-Omni-3B` 初始化；移除 Talker 与语言模型头，取最后一个非 padding token 的 final hidden state 作为检索向量；输入覆盖文本、图像、视觉文档、视频、音频与交错多模态 | README 自述 |
| F-038 | Ovis-Omni-Embedding README 自述 MMEB-v3（190 个数据集）overall 58.46，比最强对照基线高 5.19 分 | README 自述 |
| F-039 | `Ovis-VL-Embedding` 仓库仅 2 个受跟踪文件；发布 9B（由 `Qwen3.5-9B` 初始化，向量维度 4096）与 2B（由 `Qwen3.5-2B` 初始化，维度 2048）两档；不加模态投影头；覆盖文本、图像、视觉文档、视频，不含音频 | 实测 / README 自述 |
| F-040 | Ovis-VL-Embedding README 自述 MMEB 全部 78 个数据集：9B 81.13、2B 77.46 | README 自述 |
| F-041 | Parrot 为 ICML 2025 论文（arXiv 2406.02539），方法是文本引导的视觉 token 对齐与 MoE 多语言对齐；发布 MMMB 基准，README 写明其含 6 种语言、15 个类别、12,000 道题 | 仓库标注 / README 自述 |
| F-042 | `Parrot/parrot/` 含 `model`、`train`、`deploy`、`utils` 子目录，以及 `parap_qwen2`、`moe_model`、`multimodal_encoder`（clip / siglip）等模块目录 | 实测（目录列表） |
| F-043 | TG-LLaVA 为 AAAI 2025 论文（arXiv 2409.09564），基于 LLaVA-1.5，使用可学习 latent embeddings 把文本指令桥接到视觉编码器，并加入高分辨率局部 patch 辅助信息 | 仓库标注 / README 自述 |
| F-044 | Wings 为 NeurIPS 2024 论文（arXiv 2406.03496），主题为多模态 LLM 避免 text-only forgetting；发布 Hugging Face 模型 `AIDC-AI/Wings-Qwen1_5-8B` | 仓库标注 / README 自述 |
| F-045 | Omni-View 为 ICLR 2026 论文（arXiv 2511.07222），由 understanding model、texture module、geometry module 组成，采用两阶段训练，README 自述 VSI-Bench 得分 55.4 | 仓库标注 / README 自述 |

## C. 图像 / 视频生成、偏好对齐与文字渲染（F-046～F-067）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-046 | Meissonic 为 arXiv 2410.08261 的文本到图像基座，采用 non-autoregressive（NAT）架构，生成 1024×1024 图像，README 自述可在 8GB 显存消费级显卡运行 | 仓库标注 / README 自述 |
| F-047 | Meissonic README 给出的推理命令为 `python inference.py --input_text "..." --output_dir ./output` | README 摘录 |
| F-048 | CHATS 为 ICML 2025 论文（arXiv 2502.12579），将人类偏好对齐与 classifier-free guidance 统一，含 proxy-prompt sampling；发布 Hugging Face `AIDC-AI/CHATS`（SDXL）与 `AIDC-AI/CHATS-SD1d5` | 仓库标注 / README 自述 |
| F-049 | Diffusion-SDPO 为 arXiv 2511.03317 的插拔式偏好对齐训练规则：按 winner 与 loser 输出空间梯度对齐程度给 loser 分支计算自适应缩放，README 自述每个更新在理论上不增加 winner 的一阶 loss；可嵌入 Diffusion-DPO、DSPO、DMPO；checkpoint 由 SD1.5 或 SDXL 初始化 | README 自述 / 仓库标注 |
| F-050 | TeEFusion 为 ICCV 2025 论文（arXiv 2507.18192），把 CFG 蒸馏进文本嵌入，学生模型单次前向模拟教师的复杂采样，README 自述最高 6× 推理加速；仓库许可证为 CC BY-NC 4.0（唯一非 Apache/MIT 许可） | 仓库标注 / README 自述 / 实测 |
| F-051 | UNIC-Adapter 为 CVPR 2025 论文（arXiv 2412.18928），统一图像指令适配器；发布 `sd3_medium_adapter.pth`、`sd3.5_medium_adapter.pth`、`flux_adapter.pth` 三个权重 | 仓库标注 / README 自述 |
| F-052 | UNIC-Adapter 的 configs 示例名包含 `pixel_level`、`style`、`subject_wo_bg`、`subject_w_bg`、`editing`、`understand` | 实测（configs 列表） |
| F-053 | PixText 为 arXiv 2610.18284 的场景文本精修方法（像素空间分组图像生成）；发布 Hugging Face 模型 `ATH-MaaS/PixText`、数据集 `ATH-MaaS/TextRefinementBench`，并提供 ComfyUI registry 节点 | 仓库标注 / README 自述 |
| F-054 | PixText 发布两个模型：PixText-Teacher（25-step Euler）与 PixText-MeanFlow（4-step interval Euler）；README 写明 MeanFlow 无需额外 text encoder、OCR 模型、VAE 或 teacher | README 自述 |
| F-055 | TextVerifier 为 arXiv 2610.19551 的中文渲染错误验证器；发布 Hugging Face 模型 `ATH-MaaS/TextVerifier-CJK-CLIP` 与数据集 `ATH-MaaS/TextRenderBench-ZH` | 仓库标注 / README 自述 |
| F-056 | TextVerifier README 给出打分公式：`error_score = 1 - max_j cos(image_embedding, prototypes[char, j])`，`pred_render_error = error_score > threshold`；每个支持字符有 10 个学习得到的视觉原型；阈值随原型资源发布；未覆盖字符标为 `unscored` | README 自述 |
| F-057 | `TextVerifier/textverifier/` 含 `evaluate.py`、`ids_dictionary.py`、`inference.py`、`model.py`、`verify_release.py`、`__init__.py` | 实测 |
| F-058 | GEARS 为 SIGGRAPH Asia 2026 & TOG 论文（arXiv 2608.29322），做视频扩散的测试时扩展：Stage-Aware Scheduler 决定修什么/何时修/哪些候选保留或丢弃；Candidate Recycler 从关键帧与多维 reward 反馈诊断可恢复失败，生成候选特定修复 prompt，并用 manifold-aware latent SDEdit 修复 | 仓库标注 / README 自述 |
| F-059 | GEARS README 列出的依赖含 Wan2.1 checkpoint（如 `Wan2.1-T2V-1.3B` 或 `Wan2.1-T2V-14B`）、VideoReward / VideoAlign、VBench；提供 `run_wan_gears_vbench.sh` | README 自述 |
| F-060 | M3Bench README 写明本仓库是 OmniEvalKit 的 frequently updated version（上游 `Now-Join-Us/OmniEvalKit`），论文 arXiv 2412.06693；目录含 `data`、`dataloaders`、`evals`、`models` | README 自述 / 实测 |
| F-061 | Awesome-Agentic-Visual-Creation：4 个受跟踪文件（README 403 行 + 图片），README 含 253 处 `arxiv.org` 链接，顶部标注 Survey 为 `preprints.org/manuscript/202609.0682` | 实测 / 仓库标注 |
| F-062 | Awesome-Multi-Image-Generation：README 397 行，含 168 处 `arxiv.org` 与 107 处 `github.com` 链接；仓库含 Apache 文本 LICENSE | 实测 |
| F-063 | Awesome-Unified-Multimodal-Models：README 388 行，含 221 处 `arxiv.org` 与 141 处 `github.com` 链接 | 实测 |
| F-064 | 三个 Awesome 仓库均无 Python 文件（`git ls-files '*.py'` 为 0），内容形态为 Markdown 清单 + 图片资源 | 实测 |
| F-065 | Ovis 仓库 `docs/` 下有 `Ovis2_5_Tech_Report.pdf`、`OvisOCR2_Tech_Report.pdf`、`Ovis25_arch.png`、`ovis_logo.png` | 实测 |
| F-066 | TeEFusion 仓库仅 8 个受跟踪文件、3 个 `.py` 文件，形态为最小参考实现 | 实测 |
| F-067 | `Ovis-Image` 共 26 个受跟踪文件、15 个 `.py`；`ovis_image/model/` 下含 `ovis/` 子目录与 `autoencoder.py`、`args.py`、`hf_embedder.py`、`layers.py`、`model.py`、`ops.py`、`tokenizer.py` | 实测 |

## D. 推理 / Agent、多语言、语音与评测（F-068～F-094）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-068 | Marco-o1 README 徽章标 Version 2.0.0；原始论文 arXiv 2411.14405；仓库含 `src/v1`、`src/v2`、`src/v3`、`src/DEPO`、`src/tools` | 仓库标注 / 实测 |
| F-069 | Marco-o1 2025-02-09 新闻：提出 EDPO（Difficulty-Estimated Policy Optimization），基于在线数据难度选择器；摘要称平均提升 2.4% | README 自述 |
| F-070 | Marco-o1 新闻：《A State-Transition Framework for Efficient LLM Reasoning》（arXiv 2602.01198）被 ICLR 2026 接收 | 仓库标注 |
| F-071 | Marco-DeepResearch 的子目录 `Marco-DeepResearch-Family/` 下含 6 个项目：DeepWideSearch、HSCodeComp、Marco-Agent-DeepResearch、Search2Skill、Table-as-Search、UMEM | 实测 |
| F-072 | Marco-DeepResearch 技术报告 arXiv 2603.28376；HSCodeComp arXiv 2510.19631（README 称获 ACL 2026 Best Resource Paper）；DeepWideSearch arXiv 2510.20168；Search2Skill 于 2026-12 新闻中被 AAAI 2027 接收；UMEM 为 ICML 2026；Table-as-Search 为 ACL 2026 Findings | 仓库标注 |
| F-073 | HSCodeComp 页自述：10 位 HS code 准确率上 Marco Agent 65.0%，人类专家 95.0%，GPT-5 系 agent 46.8%，Agentorchestra 41.3%，Claude Sonnet 4 11.9% | README 自述（未复现） |
| F-074 | DeepWideSearch 自述：平均 414 个信息单元、平均 4.21 步推理深度；A-MapReduce 达 79.09% Core Entity Accuracy、51.78% Column F1、4.43% Success Rate | README 自述（未复现） |
| F-075 | Search2Skill 自述：经 rubric-based RL 训练，比直接推理高 +8.3%–9.3% | README 自述（未复现） |
| F-076 | complex-mcp 为 ICML 2026 论文 ComplexMCP（arXiv 2605.10787）；README 自述 “over 300 tools across 7 stateful sandboxes” | 仓库标注 / README 自述 |
| F-077 | complex-mcp 顶层目录含 `benchmark/`、`client/`、`config/`（`general.yaml`、`light.yaml`）、`docker/`、`servers/`、`software/`、`tests/` | 实测 |
| F-078 | complex-mcp 的 `servers/` 有 8 个目录：chem、crypto、graphs、lang、math、osint、time、unit；`software/` 有 7 个 `Light*` 沙箱：LightFlight、LightNews、LightShop、LightStock、LightSystem、LightTalk、LightWeather（另有 `utils`） | 实测 |
| F-079 | complex-mcp 全仓 `@(mcp|app|server).tool` 装饰器共 330 处（原始匹配计数，含测试 / 定义之外的可能重复，不是“去重工具名数”）；与 README “over 300 tools” 一致 | 实测（脚本计数） |
| F-080 | complex-mcp README 命令：`docker build -t complexmcp:latest .`；`docker run -d --name complexmcp ... -p 8000-8007:8000-8007 ... -p 9000-9006:9000-9006 ...`；`python run_benchmark.py --tool-config config/general.yaml --model [model]` | README 摘录 |
| F-081 | Marco-LLM 子项目：CulturAll（14 语言 / 51 地区 / 16 主题 / 2,610 样本）、DetectRL-X（8 语言 / 6 域 / 4 商用 LLM / 8 评估维度，ACL 2026）、Marco-Bench-MIF（30 语言，ACL 2025，自述机器翻译低估模型 7–22%）、Marco-MoE | README 自述 / 实测目录 |
| F-082 | Marco-MoE 从 `Qwen3-0.6B-Base` 经 Drop-Upcycling 升级为稀疏 MoE；Base 发布 Marco-Nano-Base（8B 总参 / 0.6B 激活 / 7.5% / 29 语）、Marco-Mini-Base（17.3B / 0.86B / 5% / 29 语）、Marco-Mini-Global-Base（64 语）；Instruct 版自述 75.5（英文均分）与 71.0（文化/区域）；预训练语料 5.1T tokens、四阶段课程 | README 自述 |
| F-083 | Marco-MT 为 WMT2025 General MT 任务提交；README 自述在 13 个语言方向上获 12 枚奖牌（6 金 4 银 2 铜），EN→ZH 排名第 1；子目录 `MMPO/` 对应 ACL 2026 Main 论文 M²PO（Multi-Perspective Multi-Pair Preference Optimization） | README 自述 |
| F-084 | Marco-MT 仓库根目录无 LICENSE 文件（见 F-013） | 实测 |
| F-085 | Marco-Voice 为 arXiv 2508.02038 的统一语音合成框架，覆盖 voice cloning、emotion control 与跨语言合成；方法含 speaker–emotion 解耦的 in-batch contrastive learning 与 rotational emotional embedding | 仓库标注 / README 自述 |
| F-086 | Marco-Voice README 的 CSEMOTIONS 数据集说明：约 10.2 小时普通话语音、6 位母语专业说话人；情绪展示章节列出 7 类：Neutral、Happy、Sad、Angry、Fearful、Surprise、Playfulness | README 自述 |
| F-087 | Marco-Voice 目录含 `Dataset`、`Evaluation`、`Models`、`Test_set`、`Training`、`Utils`、`third_party`、`tools`；受跟踪文件 1,516 个、`.py` 578 个（全组织第一） | 实测 |
| F-088 | TransBench 为面向工业应用的多语言翻译评测体系，覆盖 16+ 语言，三维度：General（BLEU）、E-Commerce（E-MOS）、Cultural Localization（Accuracy）；数据含 E-Commerce、Customer Service、Cultural Adaptation、Stress Testing | README 自述 |
| F-089 | TransBench 作者单位标注为 Alibaba International Digital Commerce 与 Beijing Language and Culture University；仓库根目录无 LICENSE 文件，README 徽章标注 CC BY 4.0 | README 自述 / 实测 |
| F-090 | TransBench 仓库仅 5 个受跟踪文件、0 个 `.py` 文件（Markdown 与数据说明形态） | 实测 |
| F-091 | Marco-Longspeech 仅有 LICENSE（见 F-020），README 不存在 | 实测 |
| F-092 | complex-mcp 含 `tests/` 目录（F-012 四仓之一） | 实测 |
| F-093 | M3Bench / OmniEvalKit 受跟踪文件 84 个、`.py` 73 个 | 实测 |
| F-094 | complex-mcp 受跟踪文件 97 个、`.py` 57 个 | 实测 |

## E. Pixelle 应用栈与 ComfyUI 生态（F-095～F-106）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-095 | Pixelle-MCP 许可证为 MIT；2025-09-03 从三服务重构为统一应用、增加 CLI 并发布到 PyPI 包 `pixelle` | README 自述 / 实测许可 |
| F-096 | Pixelle-MCP 于 2025-08-12 集成 LiteLLM（多模型接入 Gemini、DeepSeek、Claude、Qwen 等）；2025-09-29 增加 RunningHub 云端 ComfyUI 支持 | README 自述 |
| F-097 | Pixelle-MCP 支持本地 ComfyUI 与 RunningHub 云端两种执行模式；提供 Workflow-as-MCP Tool 的零代码方案，自动把工作流转换为 MCP 工具；统一架构整合 MCP server、Web 界面与文件服务 | README 自述 |
| F-098 | Pixelle-MCP `pixelle/` 包目录含 api、cli、comfyui、manager、middleware、tools、upload、web、utils；`workflows/` 含 22 个 JSON 工作流 | 实测 |
| F-099 | Pixelle-MCP README 启动方式：`uvx pixelle@latest`、`pip install -U pixelle && pixelle`、`uv run pixelle`、`docker compose up -d` | README 摘录 |
| F-100 | Pixelle-Studio 许可证为 Apache 文本；定位为零代码 AI 文件处理 Agent 工作台，用自然语言描述 SOP 生成 Skills；README 自述三层 failover + WebSocket 心跳、渐进式 Skill 加载节省 90%+ tokens；技术栈 Next.js 16 与 Python 3.10+ | README 自述 / 实测许可 |
| F-101 | Pixelle-Studio `backend/skills/default` 内置 8 个 Skill：amap、deep-research、docx、exa-search、pdf、pptx、social-media-video、xlsx | 实测 |
| F-102 | Pixelle-Studio `backend/app/` 含 auth、config、context、database、evaluation、execution、llm、orchestrator、routes、skills、tool_search、tools 等模块；另有 `agent.py`、`subagent.py`、`mcp_aggregator.py`、`mcp_client.py`、`skills_manager.py`、`prompt_builder.py`；前端为 Next.js 的 app/components/context/hooks/lib/types/utils | 实测（目录列表） |
| F-103 | Pixelle-Video 许可证为 Apache 文本，定位 AI 全自动短视频引擎；已有独立知识包 `jishu/ai/products/pixelle-video`（见 F-021），本包不重复其细节 | 实测 / 既有束 |
| F-104 | 三个 Pixelle 仓库的末次提交日期：Pixelle-MCP 2025-12-17、Pixelle-Studio 2026-02-27、Pixelle-Video 2026-06-14 | 实测 |
| F-105 | ComfyUI-Copilot 许可证 MIT；ACL 2025 demo 论文（`aclanthology.org/2025.acl-demo.61`）；v2.0.0 于 2025-08-14 公告定位为 Workflow Development Coworker | README 自述 / 实测许可 |
| F-106 | ComfyUI-Copilot v2.0.0 README 列 6 项核心功能：工作流生成（3 个库内推荐 + 1 个 AI 生成）、一键 Debug、工作流改写、参数调优（GenLab）、节点推荐、节点查询 | README 自述 |

## F. 结构统计与交叉（F-107～F-112）

| 编号 | 客观记录 | 证据级别 |
|---|---|---|
| F-107 | ComfyUI-Copilot README 公告：API 服务已暂停；Agent 相关能力需在设置页自填 API Key 与 Base URL | README 自述（时效敏感） |
| F-108 | ComfyUI-Copilot 受跟踪文件 246 个，其中 `.py` 32 个；含前端 `ui`（`.tsx` / `.ts`）与后端 Python 代码 | 实测 |
| F-109 | 同时含 `docs/` 与 `tests/` 的仓库 3 个：AutoGPTQ、flashinfer、PixText；仅含 `tests/` 不含 `docs/` 的 1 个：complex-mcp；仅含 `docs/` 不含 `tests/` 的 6 个：Ovis、Ovis-Image、Ovis-U1、Pixelle-MCP、Pixelle-Video、TextVerifier | 实测 |
| F-110 | `Ovis-Omni-Embedding` 与 `Ovis-VL-Embedding` 末次提交同为 2026-09-28，且都只有 2 个受跟踪文件、共用技术报告 arXiv 2609.25165 | 实测 / 仓库标注 |
| F-111 | `Ovis/ovis/serve/` 含 `infer_basic_demo.py`、`infer_think_demo.py`、`web_ui.py`；README 给出 `python ovis/serve/web_ui.py --model-path AIDC-AI/Ovis2.5-9B --port 8001` | 实测 / README 摘录 |
| F-112 | `Ovis/ovis/train/` 含 `arguments.py`、`callback.py`、`train.py`、`dataset/` | 实测 |

> 事实表中的“未复现”“自述”不是对错判定的替代：数字来自作者公开材料，读者引用时应保留出处与口径（尤其 benchmark 分数、加速倍数与 star 数不进入本包结论）。

## 关联

- 仓库级台账：[source-inventory.md](source-inventory.md)
- 核验与勘误：[verification.md](verification.md)
- 返回：[信源索引](index.md) · [知识包首页](../index.md)