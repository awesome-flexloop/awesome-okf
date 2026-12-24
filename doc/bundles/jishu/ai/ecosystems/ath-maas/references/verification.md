---
type: Reference
title: ATH-MaaS 组织包核验记录与口径说明
description: 对数量断言、许可归属、benchmark 自述数字、信源稳定性与时效边界做独立复核的记录，含原始匹配与去重口径差异。
tags: [ath-maas, 核验记录, 计数断言, 统计口径, 证据边界]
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
    resource: facts.md
  - id: inventory
    resource: source-inventory.md
---

# 核验记录与口径说明

本包是“组织级全景教程”，事实来源是 2026-12-23 的 37 个仓库快照。核心风险不是单条 API 是否存在，而是**数量、归属与自述数字**。下面逐项写明 R 阶段首次统计与 V 阶段独立复核的口径与结果。

## 1. 计数断言复核（R 脚本 → V 独立重算）

V 阶段用 Python（`os` / `subprocess` / `re`）重算全部计数，与 R 阶段的 PowerShell / `Select-String` 结果逐项比对：

| 断言 | R 阶段 | V 独立重算 | 结论 |
|---|---:|---:|---|
| 仓库目录数 | 37 | 37 | 一致 |
| 有提交 / 空仓 | 35 / 2 | 35 / 2（`BridgeEdit`、`ProgressOPD`） | 一致 |
| `git ls-files` 受跟踪文件合计 | 6,059 | 6,059（`git ls-files -z` 为基准） | 一致 |
| `.py` 受跟踪文件 | 2,653 | 2,653（`-z` NUL 分隔） | 一致（见下方口径说明） |
| 磁盘可见文件（不含 `.git`） | 6,049 | 6,049（`os.walk` 排除 `.git`） | 一致 |
| 有 README 的仓库 | 34（缺 3） | 34（缺 3） | 一致 |
| 有 `docs/` 的仓库 | 9 | 9 | 一致 |
| 有 `tests/` 的仓库 | 4 | 4 | 一致 |
| 根目录无 `LICENSE*` 的仓库 | 10 | 10 | 一致 |
| 含 `Apache License` 的 LICENSE 文件 | 21 | 21 | 一致 |
| 含 `MIT License` 的 LICENSE 文件 | 5 | 5 | 一致 |
| 其他许可（TeEFusion） | 1（CC BY-NC 4.0） | 1 | 一致 |
| README 含 `arxiv.org` 的仓库 | 29 | 29 | 一致 |
| README 含 `huggingface.co` 的仓库 | 24 | 24 | 一致 |
| 默认分支 `main` / `master` | 34 / 3 | 34 / 3 | 一致 |
| complex-mcp `@(mcp\|app\|server).tool` 装饰器 | 330 | 330 | 一致 |
| Pixelle-MCP `workflows/*.json` | 22 | 22 | 一致 |
| Pixelle-Studio `backend/skills/default` 子目录 | 8 | 8 | 一致 |
| Ovis `modeling_ovis.py` 顶层类 | 4 | 4（`VisualEmbedding`、`VisualTokenizer`、`OvisPreTrainedModel`、`Ovis`） | 一致 |

### 口径差异与陷阱

1. **`.py` 计数 2,651 vs 2,653**：V 阶段第一次用 Python 读取 `git ls-files` 文本输出并 `endswith(".py")`，得到 2,651；改用 `git ls-files -z`（NUL 分隔）得到 2,653。差 2 来自含非 ASCII 字符的路径被 git 加了引号，末尾是 `py"` 而非 `py`。事实表采用 **2,653**（`-z` 口径，对应受跟踪 `.py` 文件数），与 PowerShell `git ls-files '*.py'` 的 2,653 一致。
2. **受跟踪 6,059 vs 磁盘 6,049**：差额 10 恰好由 `Marco-Voice` 5 个 `skip-worktree` 路径（Windows 冒号目录无法检出）与 `flashinfer` 5 个 submodule gitlink（`3rdparty/*` 为索引条目而非工作区文件）构成。两者口径不同，正文分开写，不混用；磁盘数初版 PowerShell 计为 6,050，经 `os.walk` 逐仓复算修正为 6,049（差 1 来自 PowerShell 过滤规则把某个隐藏目录内文件计入）。
3. **complex-mcp “330 工具”是原始匹配数**：`grep '@(mcp|app|server).tool'` 统计的是装饰器出现次数，不等于去重后的工具名数，也不排除测试或重复定义。因此正文写“330 处装饰器匹配，与 README ‘over 300 tools across 7 stateful sandboxes’ 一致”，不写“330 个工具”。
4. **许可归属按仓库根文件判定**：10 个仓库根目录没有 `LICENSE*` 文件，不等于“没有许可”——其中 README 徽章仍可能标注许可证（如 TransBench 徽章写 CC BY 4.0、Marco-LLM 徽章写 Apache 2.0）。事实表只记录“根目录无 LICENSE 文件”，不推断法律状态。
5. **`Marco-Voice` 文件数**：受跟踪 1,516，其中 5 个冒号路径在 Windows 无法检出，磁盘上为 1,511 个。事实表 F-019 两者并列。

## 2. 归属与命名核验

| 对象 | 核验动作 | 结论与写法 |
|---|---|---|
| 组织名 `ATH-MaaS` | 37 个仓库 `git remote -v` 的 origin 全部指向 `ATH-MaaS`；README 内徽章与链接仍大量写旧名 `AIDC-AI` | 正文用 `ATH-MaaS`，说明旧名 `AIDC-AI`；Hugging Face 仓库名保留 `AIDC-AI/...` 原样 |
| “Alibaba Token Hub 的 Model-as-a-Service 团队” | 来自组织本地说明与已有 `pixelle-video` 束；本次未抓取官方组织页面 | 正文标为“组织说明/既有束记载”，不写成独立核实事实 |
| `AutoGPTQ` / `flashinfer` | 仓库描述含 fork 标注，上游名称来自说明 | 正文标 fork；其代码能力不归功于 ATH-MaaS |
| `M3Bench` | README 明示仓库是 `Now-Join-Us/OmniEvalKit` 的 frequently updated version | 正文说明上游关系，避免把 OmniEvalKit 全量算成组织原创 |
| `Marco-Longspeech` | 只有 LICENSE，无 README/源码 | 正文标注为“占位仓库/仅许可证”，不猜测项目内容 |

## 3. Benchmark 与成效数字（README 自述，未复现）

本包不运行任何模型、不下载权重，因此以下数字全部是**作者自述**，正文以“自述/README 写明”限定，不进入洞察结论的论据核心：

| 对象 | 自述数字 | 处理方式 |
|---|---|---|
| HSCodeComp | 人类专家 95.0% vs Marco Agent 65.0% Top-1 vs GPT-5 系 46.8% | 标注自述与同页口径差异（摘要行写 46.8% 为“best AI”，后文 46.8% 指 GPT-5 系 agent） |
| DeepWideSearch | 414 平均信息单元、4.21 平均推理深度；A-MapReduce 79.09% CEA | 只作“任务规模指标”示例，不外推为行业基准 |
| Search2Skill | +8.3%–9.3% | 标注“自述、特定基线” |
| Ovis-U1 | OpenCompass 69.6、DPG-Bench 83.72、ImgEdit-Bench 4.00 | 标注自述与提交时点 |
| Ovis-VL-Embedding | MMEB 78 数据集：81.13 / 77.46 | 标注自述 |
| Ovis-Omni-Embedding | MMEB-v3 190 数据集：58.46（+5.19） | 标注自述 |
| Ovis-Image | “可比 20B 级 Qwen-Image、竞争 GPT4o” | 标注为作者定位性表述，不是评测结论 |
| TeEFusion | 最高 6× 推理加速 | 标注“最高、特定设置” |
| Omni-View | VSI-Bench 55.4 | 标注自述 |
| Meissonic | 8GB 显存可运行 | 标注自述；未实测 |
| Pixelle-Studio | 渐进式加载节省 90%+ tokens | 标注 README 自述 |
| 星标数、下载量 | 未采集 | 全文不引用任何 star 数 |

## 4. 信源稳定性（G0）

- 源仓库位于本机不纳入版本控制的实验区（操练场），按 AGENTS 约定**不作为长期信源路径**；本包正文与 references 不出现任何本地实验区路径或 `file:///` 地址。
- 所有引用改为 **GitHub origin URL + 短 commit hash**（见 [source-inventory.md](source-inventory.md)），commit hash 不可变，满足可追溯；需要复现时 `git clone` 后 checkout 到对应 hash。
- 本包没有把该组织迁入 `vendor/` 子模块；若未来需要长期跟踪，应按 SpecWeave 依赖治理流程走 `vendor/` 或独立仓库引用，而不是依赖本机临时目录。
- 由于是“快照型”事实（37 个仓库、分支、日期、许可文件），`stale_after` 设为 2027-06-30；超过该日期应重新抓取组织仓库列表复核。

## 5. 时效敏感与未验证项

| 项 | 状态 | 说明 |
|---|---|---|
| ComfyUI-Copilot API 服务 | 时效敏感 | README 顶部公告“API service has been suspended”，需自填 API Key / Base URL；未来可能恢复或改版 |
| 组织仓库数量 | 时效敏感 | 2026-12-23 为 37 个；新增/归档后会变化 |
| 仓库许可证 | 快照 | 按 2026-12-23 根目录 LICENSE 文件判定；不构成法律意见 |
| 外部链接可达性 | 未逐一在线检查 | 外链指向 GitHub / arXiv / Hugging Face，仅做文本登记 |
| 示例命令 | 未实机执行 | 见 examples，全部摘自 README，标注“未在本包内实跑” |
| 模型权重 | 未下载 | 所有性能数字均未独立复现 |

## 6. 与父索引的同步

- 新增 1 个组织级 anchor bundle，`jishu/ai/ecosystems` 134→135 束，`jishu/ai` 345→346 束，`jishu` 594→595 束，全库 803→804 束；分组 65、域 9 不变。
- 同步文件：`doc/bundles/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/index.md`、`README.md`，以及 `doc/_search/okf-userdict.txt` 检索词表。
- 具体命令与结果记录在 [log.md](../log.md)。

## 关联

- 事实台账：[facts.md](facts.md)
- 仓库台账：[source-inventory.md](source-inventory.md)
- 返回：[信源索引](index.md) · [知识包首页](../index.md)