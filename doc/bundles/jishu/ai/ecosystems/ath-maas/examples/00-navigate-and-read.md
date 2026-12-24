---
type: Example
title: 示例一：拿到 37 个仓库后，如何按任务定位并固定快照
description: 一条只读导航路径：用决策树选簇、用 git 固定到本包登记的 commit、按仓库形态决定读 README / docs / 源码的深度。
tags: [ath-maas, 导航, git, 快照固定, 示例]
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

# 示例一：按任务定位仓库并固定快照

**目标**：面对一个 37 个仓库的组织，不迷路、不漂移——先选对仓库，再固定到本包登记的 commit。

> 本页命令均为只读导航命令，可在任意安装 git 的机器上对 GitHub 官方仓库执行；本包编写时使用 2026-12-23 的本地快照，**未重新执行 clone**。命令里的 `<repo>` 与 commit 来自[信源台账](../references/source-inventory.md)。

## 第 1 步：按问题选簇

```mermaid
flowchart TD
    Q{"你想解决什么？"}
    Q -->|"理解图像/视频，或统一模型"| A["Ovis 主线<br>Ovis → Ovis2.5 → Ovis-U1"]
    Q -->|"多模态向量检索"| B["Ovis-VL-Embedding / Ovis-Omni-Embedding"]
    Q -->|"文生图更快 / 更对齐 / 更可控"| C["Meissonic · CHATS · Diffusion-SDPO · TeEFusion · UNIC-Adapter"]
    Q -->|"图片文字写错 / 要验证"| D["PixText → TextVerifier"]
    Q -->|"视频生成质量增强"| E["GEARS"]
    Q -->|"推理 / DeepResearch / 工具评测"| F["Marco-o1 / Marco-DeepResearch / complex-mcp"]
    Q -->|"多语言 / 翻译 / 语音"| G["Marco-LLM / Marco-MT / Marco-Voice / TransBench"]
    Q -->|"做 AIGC 应用或工作流"| H["Pixelle-MCP / Studio / Video / ComfyUI-Copilot"]
```

选定簇后，在[信源台账](../references/source-inventory.md)里找到仓库编号 P-xx，记下 **commit hash**。

## 第 2 步：克隆并固定到快照 commit

```powershell
# 示例：Ovis（P-21，main@e1916bf）
git clone git@github.com:ATH-MaaS/Ovis.git
git -C Ovis checkout e1916bf

# 验证工作树与登记一致
git -C Ovis rev-parse --short HEAD   # 期望 e1916bf
git -C Ovis status --short           # 期望为空
```

> 若没有配置 SSH，可把 `git@github.com:ATH-MaaS/Ovis.git` 换成 `https://github.com/ATH-MaaS/Ovis.git`。所有 37 个仓库的 `origin` 在快照时都是 SSH 形式。[F-005]

## 第 3 步：按仓库形态决定“读多深”

| 形态 | 识别特征 | 先读什么 | 示例仓库 |
|---|---|---|---|
| 研究工程仓 | 有 README + 训练/推理代码，常带 `docs/` | README 的“方法 + 运行命令”→ `docs/` 技术报告 → 核心 `modeling_*.py` | Ovis、Ovis-U1、PixText、TextVerifier |
| 应用工程仓 | 有前端 + 后端 + 工作流/技能目录 | README 架构图 → 启动命令 → 目录分层 | Pixelle-MCP、Pixelle-Studio、ComfyUI-Copilot |
| 模型卡仓 | 只有 README + 权重链接（≤2 文件） | README 的初始化方式、维度、打分公式 → Hugging Face 模型页 | Ovis-Omni-Embedding、Ovis-VL-Embedding |
| 清单仓 | 只有 Markdown + 图片 | 直接当论文索引检索 | 三个 Awesome |
| fork / 空仓 | fork 标注 / 无提交 | 记录即可，不纳入主路径 | AutoGPTQ、flashinfer / BridgeEdit、ProgressOPD |

[F-003、F-004、F-010、F-036、F-039]

## 第 4 步：核实一个“数量类”声明（可选）

读组织级教程时，比较稳妥的做法是**自己重算一次关键计数**，并明确口径：

```powershell
# 仓库数
(Get-ChildItem . -Directory | Measure-Object).Count            # 37

# 有提交 vs 空仓
Get-ChildItem . -Directory | ForEach-Object {
  $n = (git -C $_.FullName ls-files | Measure-Object).Count
  "{0}`t{1}" -f $_.Name, $n
}
```

> 注意：Windows PowerShell 里 `git ls-files` 文本输出遇非 ASCII 路径会被 git 加引号，统计 `.py` 数量时建议用 `git ls-files -z` 或直接按 NUL 分隔解析；否则会少 2 个（详见[核验记录](../references/verification.md)）。

## 常见坑

- **别把分支当版本**：`main` / `master` 会前进，文档验证的是 commit。[F-006]
- **别把 fork 当原创**：`AutoGPTQ`、`flashinfer` 是 fork，上游分别是 `AutoGPTQ/AutoGPTQ`、`flashinfer-ai/flashinfer`。[F-004]
- **`Marco-Voice` 在 Windows 下少 5 个文件**：含冒号目录无法检出，属预期现象（`skip-worktree`）。[F-019]
- **空仓不是故障**：`BridgeEdit`、`ProgressOPD` 在快照时上游无提交。[F-003]

## 相关概念

- [能力地图与分类学](../concepts/01-taxonomy-map.md)
- [示例二：最小运行路径](01-run-upstream-samples.md)
- [信源台账](../references/source-inventory.md)