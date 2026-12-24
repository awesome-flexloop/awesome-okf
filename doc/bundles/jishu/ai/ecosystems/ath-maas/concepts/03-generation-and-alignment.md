---
type: Concept
title: 生成、对齐与文字渲染：图像/视频生成的五层工具箱
description: 把 ATH-MaaS 的图像/视频生成仓库拆成五层——基座、偏好对齐、推理加速、可控适配、文字质量与视频扩展，并给出各方法的直观差异。
tags: [meissonic, chats, diffusion-sdpo, teefusion, unic-adapter, pixtext, textverifier, gears, 偏好对齐, 文字渲染]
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

# 生成、对齐与文字渲染

生成方向的 9 个仓库（Meissonic、CHATS、Diffusion-SDPO、TeEFusion、UNIC-Adapter、Ovis-Image、PixText、TextVerifier、GEARS）看似分散，其实可以按**训练/推理流水线的位置**排成五层。本页给出分层图、每个方法的“一句话本质”和选型建议。

## 五层工具箱

```mermaid
flowchart TB
    L0["第五层：视频测试时扩展<br>GEARS"]
    L1["第四层：文字渲染质量<br>生成：Ovis-Image ｜ 精修：PixText ｜ 验证：TextVerifier"]
    L2["第三层：可控生成适配器<br>UNIC-Adapter"]
    L3["第二层：偏好对齐与推理加速<br>CHATS · Diffusion-SDPO · TeEFusion"]
    L4["第一层：生成基座<br>Meissonic（NAT）"]
    L4 --> L3 --> L2 --> L1 --> L0
```

> 分层是本包的教学归纳，不是仓库自带的架构声明。

## 第一层：Meissonic，NAT 基座

| 项 | 内容 |
|---|---|
| 论文 | arXiv 2410.08261 |
| 架构 | non-autoregressive（NAT）文本到图像 |
| 分辨率 | 1024×1024 |
| 硬件自述 | 最低 8GB 显存消费级显卡可跑 |
| 推理命令（README） | `python inference.py --input_text "..." --output_dir ./output` |
| 仓库规模 | 11 个受跟踪文件、7 个 `.py` |

[F-046、F-047]

**本质**：把“自回归逐 token 生成”换成非自回归的并行解码路线，用更少显存代价做到 1024²。仓库很薄（11 个文件），更像“模型推理参考实现”。

## 第二层：让生成更“对齐”或更快

### CHATS：把偏好对齐与 CFG 统一

- ICML 2025，arXiv 2502.12579。[F-048]
- 统一 human preference alignment 与 classifier-free guidance，同时建模 preferred / dispreferred 两个分布，并用 **proxy-prompt sampling** 提升文图对齐、保真度与美学一致性。[F-048]
- 发布两个 HF 权重：`AIDC-AI/CHATS`（SDXL）与 `AIDC-AI/CHATS-SD1d5`（SD1.5）。[F-048]

### Diffusion-SDPO：给 loser 分支加“安全阀”

```mermaid
flowchart LR
    W["winner 样本"] --> GW["输出空间梯度 g_w"]
    L["loser 样本"] --> GL["输出空间梯度 g_l"]
    GW --> S["按对齐程度计算<br>loser 分支自适应缩放"]
    GL --> S
    S --> U["更新：理论上不增加<br>winner loss 的一阶项"]
```

- arXiv 2511.03317，插拔式训练规则。[F-049]
- 关键句：计算 loser 分支的自适应缩放，使每次更新**理论上不增加 winner loss 的一阶项**；可嵌入 Diffusion-DPO、DSPO、DMPO；checkpoint 从 SD1.5 / SDXL 初始化。[F-049]
- **读者注意**：“不增加一阶项”是论文推导结论，README 自述“negligible overhead”，均未在本包复现。

### TeEFusion：把 CFG 蒸馏进文本嵌入

- ICCV 2025，arXiv 2507.18192。[F-050]
- 做法：把 classifier-free guidance 直接混进文本嵌入（`w` 条件嵌入与 null 嵌入的线性组合），让学生模型**单次前向**模拟教师的复杂采样。[F-050]
- 自述最高 6× 推理加速。[F-050]
- **许可证要单独看**：仓库唯一的 CC BY-NC 4.0（Attribution-NonCommercial），不是 Apache/MIT；商用前必须确认。[F-050、F-014]
- 仅 8 个文件、3 个 `.py`，是最小参考实现。[F-066]

### 三者怎么选

| 需求 | 选谁 | 为什么 |
|---|---|---|
| 既想保留 CFG 效果又想省采样步数 | TeEFusion | 把引导蒸馏进 embedding，单次前向 |
| 想要偏好对齐但担心“越对齐越崩画质” | Diffusion-SDPO | 对 loser 分支加保护，可嵌入现有 DPO 变体 |
| 想在 SDXL/SD1.5 上直接得到对齐权重的完整方案 | CHATS | 有公开 SDXL 与 SD1.5 权重 |

## 第三层：UNIC-Adapter，可控生成适配器

- CVPR 2025，arXiv 2412.18928，统一图像指令适配器。[F-051]
- 三个权重：`sd3_medium_adapter.pth`、`sd3.5_medium_adapter.pth`、`flux_adapter.pth`。[F-051]
- 配置示例名直接暴露了它覆盖的任务面：`pixel_level`、`style`、`subject_wo_bg`、`subject_w_bg`、`editing`、`understand`。[F-052]

> **怎么理解“适配器”**：基座模型不变，在 SD3 / SD3.5 / FLUX 上外挂一个多模态 Transformer 适配器，把文本/图像指令转成可控条件。它与第二层不是替代关系——可以“基座 + 对齐训练 + 适配器”叠加。

## 第四层：文字渲染质量链

```mermaid
flowchart LR
    Gen["生成好图<br>Ovis-Image（7B 文字渲染）"] --> Fix["修错字<br>PixText（给框 + 目标文本）"]
    Fix --> Verify["判对错<br>TextVerifier（逐字 error_score）"]
    Verify -->|"不合格"| Fix
```

### PixText：只重画该重画的地方

- arXiv 2610.18284，场景文本精修（像素空间分组图像生成）。[F-053]
- 输入：一张图 + 需要修改文字的框 + 目标文本；输出为改好文字后的图。
- 两个模型：`PixText-Teacher`（25-step Euler）与 `PixText-MeanFlow`（4-step interval Euler）；README 写明 MeanFlow 运行**无需**额外 text encoder、OCR 模型、VAE 或 teacher。[F-054]
- 配套：HF 模型 `ATH-MaaS/PixText`、数据集 `ATH-MaaS/TextRefinementBench`、ComfyUI registry 节点。[F-053]
- 仓库形态：174 个文件、46 个 `.py`，含 `docs/` 与 `tests/`。[P-30、F-012]

### TextVerifier：给每个汉字学 10 个“正常字形原型”

```mermaid
flowchart LR
    IMG["字形裁剪图<br>ViT-L/16 图像塔"] --> IE["image_embedding"]
    CH["目标汉字<br>IDS 序列 → DeBERTa-v2 文本塔"] --> PR["该字的 10 个<br>learned visual prototypes"]
    IE --> SC["error_score = 1 - max_j cos(IE, prototype_j)"]
    PR --> SC
    SC --> TH{"error_score > threshold ?"}
    TH -->|"是"| ERR["pred_render_error = true"]
    TH -->|"否"| OK["通过"]
```

- arXiv 2610.19551；HF 模型 `ATH-MaaS/TextVerifier-CJK-CLIP`、数据集 `ATH-MaaS/TextRenderBench-ZH`。[F-055]
- 文本塔读的是字符的 **IDS（表意文字描述序列）**而不是单字符 token，因此带有笔画/部件结构信息。[F-056]
- 每个支持字符有 **10 个**学习得到的视觉原型；`error_score = 1 - max_j cos(image_embedding, prototypes[char, j])`，`pred_render_error = error_score > threshold`。[F-056]
- 阈值随原型资源一起发布并随预测回显；**未覆盖的字符标为 `unscored`**，不会硬猜。[F-056]
- 代码：`textverifier/` 下 `evaluate.py`、`ids_dictionary.py`、`inference.py`、`model.py`、`verify_release.py`。[F-057]

> **设计洞察**：TextVerifier 不是“识别文字对不对”（OCR 比对），而是“比较字形是否像这个字的正常写法”。这解释了为什么它对字体、书法风格、颜色和背景不敏感，而对结构缺失/错笔敏感——这是 README 的主张，本包未实测。

### 文字渲染三件套对照

| 环节 | 仓库 | 输入 | 输出 | 关键设计 |
|---|---|---|---|---|
| 生成 | Ovis-Image（见 [02](02-multimodal-understanding.md)） | 文本 prompt | 带文字的图 | 7B、基于 Ovis-U1 |
| 精修 | PixText | 图 + 文字框 + 目标文本 | 修好的图 | 像素空间分组生成；MeanFlow 4 步 |
| 验证 | TextVerifier | 图 + 目标字符 | `error_score` / 是否错误 | IDS + 10 原型 + 阈值 |

## 第五层：GEARS，视频扩散的测试时扩展

- SIGGRAPH Asia 2026 & TOG，arXiv 2608.29322。[F-058]
- 两个组件：
  - **Stage-Aware Scheduler**：决定“修什么、什么时候修、哪些候选保留/回收/丢弃”。[F-058]
  - **Candidate Recycler**：从关键帧与多维 reward 反馈诊断可恢复失败，生成候选特定修复 prompt，并通过 manifold-aware latent SDEdit 修复候选。[F-058]
- 依赖：Wan2.1 checkpoint（如 `Wan2.1-T2V-1.3B` / `14B`）、VideoReward / VideoAlign、VBench；提供 `run_wan_gears_vbench.sh`。[F-059]

> GEARS 的思路与“采样更多次然后 rerank”不同：它把失败诊断成可修复的候选，再定向修，而不是只做筛选。属于“推理时算力换质量”的一支。

## 一张表选仓库

| 你的问题 | 先看 | 备选 |
|---|---|---|
| 想要低显存 1024² 文生图基座 | Meissonic | Ovis-Image（要文字渲染） |
| 想给扩散模型做偏好对齐 | Diffusion-SDPO | CHATS |
| 想减少采样步数/CFG 成本 | TeEFusion | — |
| 想做像素级/风格/主体/编辑的可控生成 | UNIC-Adapter | — |
| 图片里的字需要改 | PixText | — |
| 需要判断渲染出的汉字是否出错 | TextVerifier | — |
| 视频生成想提升质量 | GEARS | — |

## 边界与提醒

- 所有 benchmark 分数、加速倍数、显存要求均为 README 自述，未复现。[F-046、F-050、F-058]
- 许可差异：TeEFusion 为 CC BY-NC 4.0，其余多为 Apache / MIT；商用前逐仓核对。[F-014、F-050]
- 推理命令只是 README 摘录，未在本包内实跑，见 [示例](../examples/index.md)。

## 相关概念

- [多模态理解与嵌入](02-multimodal-understanding.md)
- [组织全景](00-org-overview.md)
- [工程模式与洞察](06-patterns-and-insights.md)
- [事实台账](../references/facts.md)