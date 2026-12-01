---
type: reference
title: "P0 核验、洞察台账与四视角对抗审查（MoLT 教程）"
description: "核心声明核验结果、四条口径差异裁决、三条四元组洞察 I-1～I-3、V 门 7 条意见（采纳 6 条）与 G1～G4 质量门自检记录"
tags: [verification, p0, adversarial-review, insight, g1-g4, errata, chain-log, okf-wiki]
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:40:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-01T12:00:00+08:00"
status: stable
stale_after: 2027-06-01
---

# P0 核验、洞察台账与四视角对抗审查

> **编排链路**：场景4 知识沉淀，`depth=deep`，`R→I→E→V→A→C`（含 A 原子拆页、V 强制四视角）。
> **核验方式**：以 S2 论文 PDF 全文与 S3 官方摘要为唯一一手基准，逐条回查 S4～S7 转述；S1 只提供元信息。信源分层与抓取记录见 [source-manifest.md](source-manifest.md)。

---

## 一、编排执行日志（CMD-LOG 摘要）

| 步骤 | 事件 | 内容 |
|------|------|------|
| S0 | `CMD_START` | `session=sc-20261201-molt-okf-wiki`，scenario=knowledge，depth=deep |
| S1 | `SCENARIO_DETECTED` | 命中「创作文档 + 深度研究 + 全面洞察学习」→ 场景4 知识沉淀；**非复盘**（事未发生，不做复盘） |
| S2 | `CHAIN_SELECTED` | `R→I→E→V→A→C`；G1/G2/G3/V/G4 五门 |
| R | `CONCEPT_COMPLETED` | F-001～F-056 共 56 条事实，六组分层登记 → G1 |
| I | `CONCEPT_COMPLETED` | I-1～I-3 三条四元组洞察 → G2 |
| E | `CONCEPT_COMPLETED` | 模式「接口先于算子」L1 → G3 |
| V | `CONCEPT_COMPLETED` | 四视角 7 条意见 / 采纳 6 条 → V 门 |
| A | `CONCEPT_COMPLETED` | 拆为 8 概念页 + 2 演练 + 3 参考页 + 首页 + log（每页 500–5000 字符） |
| C | `GATE_DEFERRED` | 索引 / toctree / 编码门在工作区全绿；资产基线为提交后判门；git 提交因 3 个并发 WIP 未进 HEAD 而延后（见 §七） |

## 二、核心声明核验总览（8 个 P0 集群）

| # | F 编号 | 声明集群 | 权威来源 | 结果 | 处置 |
|---|--------|----------|----------|------|------|
| 1 | F-009～F-016 | 论文编号、提交日期、六位作者、三单位、代码地址 | S2、S3 | ✅ | 写入 [00 篇](../concepts/00-fact-card-and-glossary.md) 事实卡 |
| 2 | F-018～F-022 | 残差循环两堵墙、Table 1 前人坐标 | S2 §1/§2 | ✅ | 写入 [01 篇](../concepts/01-two-walls-and-lineage.md) |
| 3 | F-024～F-025 | MoLA 单一 softmax、无跨循环门控、QK Norm + RoPE | S2 §3.2 | ✅ | 写入 [02 篇](../concepts/02-mola-kv-memory.md) |
| 4 | F-026～F-036 | 三形态接口、Loop Forcing、MoL / MoL-Hybrid、U-MoLT 解耦 | S2 §3.1～§3.5 | ✅ | 写入 [03 篇](../concepts/03-three-variants.md)、[04 篇](../concepts/04-loop-forcing-and-decoding.md) |
| 5 | F-037～F-041 | 400B 预训练质量数字与算力账 | S2 Fig.2 / S4 | ✅ | 写入 [05 篇](../concepts/05-numbers-and-ledger.md)，五列并列 |
| 6 | F-044～F-047 | Qwen 续训与 H20 延迟表 | S2 §4 / Fig.2(b) / S4 | ✅ | 逐格抄成表格，条件写全 |
| 7 | F-049～F-055 | 规模局限、开放问题、三段式设想 | S2 §5 / S5 | ✅ | 一手与二手分层登记于 [06 篇](../concepts/06-limits-and-boundary.md) |
| 8 | F-001～F-008、F-056 | 公众号正文可达性、同源判定 | S1 抓取记录 / S4 | ⚠️ | **正文不可得**；同源标 `flagged` 推断，不升格为事实 |

**判定**：8 个集群中 ✅ 7 / ⚠️ 1 / ❌ 0。技术核心声明无被证伪项 → bundle 状态 `stable`；第 8 项以显式降级完整披露，并配 `stale_after: 2027-06-01` 与 [log.md](../log.md) 复核要点。

## 三、口径差异裁决（4 条）与未核验项（5 条）

四条裁决 **E-1**（PPL vs CE 并列）、**E-2**（标题归因 vs 三单位）、**E-3**（正文不可得 vs 同源推断）、**E-4**（词元效率 vs 端到端提速），五类未核验项 **U-1～U-5**，完整表格见 [06 篇](../concepts/06-limits-and-boundary.md) §三、§四。

## 四、I 阶段三条四元组洞察（G2）

### I-1：瓶颈在接口，不在算子

| 四元组 | 内容 |
|--------|------|
| 陈述 | 表达力稀释与推理串行这两堵墙共享同一个根：循环之间默认传「上一轮最终状态」且包含当前位置自身 |
| 证据 | F-018、F-019、F-022、F-027、F-030 |
| 反常识 | 默认把优化目标设为「哪些层循环 / 循环几次 / 怎么省 FLOPs」，LPT 与 PLT 的解码遍历仍是 `N` 或 `N (overlapped)` |
| 行动 | 读循环架构先画跨循环信息流图，写出传递物与依赖范围，再谈算子与轮次 |

### I-2：词元效率不等于算力效率

| 四元组 | 内容 |
|--------|------|
| 陈述 | 1.7× 验证 CE 词元效率与 2.01× FLOPs、1.99× 墙钟时间、+34% 峰值显存同时成立 |
| 证据 | F-040、F-041 |
| 反常识 | 常见读法把「1.7× 词元效率」压缩成「训练快 1.7 倍」，把代价三列整体抹掉 |
| 行动 | 任何效率声明都拆成输入词元 / FLOPs / 墙钟 / 显存 / 延迟五列，缺列标「未报告」 |

### I-3：解耦记忆与读出是第二次杠杆

| 四元组 | 内容 |
|--------|------|
| 陈述 | 把「构建记忆」与「读出预测」物理拆到编码器与纯交叉解码器，单遍解码才在质量几乎不损的前提下把延迟拉回非循环模型 |
| 证据 | F-035、F-036、F-043、F-046、F-053 |
| 反常识 | 默认认为深层既要向词表坍缩、又要当高保真记忆是自然的；消融显示让解码器自混一遍反而抬高 CE 0.014–0.021 |
| 行动 | 设计复用架构时检查同一份输出是否承担互斥目标，若是则拆开；含线性循环层的骨干需另判 |

三条洞察维度独立（**问题归因 / 度量口径 / 架构解耦**），无重叠；每条均引用 F 编号并指向具体行为。

## 五、V 门四视角对抗审查（7 条意见 / 采纳 6 条）

| 视角 | # | 攻击意见 | 处置 |
|------|---|----------|------|
| 🔴 魔鬼代言人 | V-1 | 公众号正文根本没抓到，若把 S4 中文解读称作「原文全文」，等于用二手冒充一手 | ✅ **采纳**：束首页首条边界块、[source-manifest.md](source-manifest.md) 七步抓取记录、E-3、U-3；全束改用「论文 PDF 为一手基准」措辞 |
| 🔴 魔鬼代言人 | V-2 | 「1.7×」若不点明账列，读者会当成端到端提速，与 F-041 直接矛盾 | ✅ **采纳**：[05 篇](../concepts/05-numbers-and-ledger.md) 增设五列账表、E-4、[00 篇](../concepts/00-fact-card-and-glossary.md)「不是什么」清单 |
| 🔴 魔鬼代言人 | V-3 | F-048 的 PPL 变化与 CE 变化量纲不同，写成一句「几乎无损」是口径合并 | ✅ **采纳**：E-1 并列登记、[04 篇](../concepts/04-loop-forcing-and-decoding.md) 与 [演练 02](../examples/02-number-ledger-drill.md) 均标「待回原表核验」，删除强结论 |
| 🟢 新人 | V-4 | KV、loop residual、embedding restart、strict prefix、cross-only decoder 一次出现，入门读者无法跟上 | ✅ **采纳**：[00 篇](../concepts/00-fact-card-and-glossary.md) 加 11 条术语表、[02 篇](../concepts/02-mola-kv-memory.md) 先讲「KV 原本干什么」、[01 篇](../concepts/01-two-walls-and-lineage.md) 加 t 位置四步最小例子 |
| 🟠 老板 | V-5 | GLM-5.4 属厂商自述，写进「路线对比」会用它给论文结论背书；另为一条公众号建十余个文件，投入产出比存疑 | ✅ **部分采纳**：F-023 隔离到 [01 篇](../concepts/01-two-walls-and-lineage.md)「同期背景（隔离层）」、[演练 02](../examples/02-number-ledger-drill.md) 追加检查表；ROI 质疑留存（本库同族束已有先例，边际成本可控） |
| 🔵 未来 | V-6 | 论文是 v1 预印本、代码写明「将发布」，一年后结论很可能变 | ✅ **采纳**：全束 `stale_after: 2027-06-01`、[log.md](../log.md) 列复核要点、[00 篇](../concepts/00-fact-card-and-glossary.md) 加预印本边界 |
| 🟠 老板 | V-7 | 标题写「字节跳动」，论文是三单位合作，照抄标题会造成归因错误 | ✅ **采纳**：E-2、事实卡列全作者与单位、全束统一写「合作团队提出」 |

**回归对抗**：V-1～V-4、V-6、V-7 落实后复跑口径检查——正文每条结论句均可指回 F 编号或显式标注「推断 / 二手 / 未核验」；E-1～E-4 均有裁决；U-1～U-5 清单非空且无一句替原论文补答案；边界块位于首页且为三条以上。四条检验标准全部满足。

## 六、质量门自检记录

| 门 | 检查项 | 结果 |
|----|--------|------|
| G1 | 事实 ≥20 条、连续编号、无因果词、可追溯、跨文档计数一致 | ✅ 56 条（F-001～F-056）；首页 / concepts 索引 / facts / verification / log 五处口径同为 56 |
| G2 | 洞察 ≥3 条、四元组完整、维度独立、引用事实编号 | ✅ I-1～I-3，见本页 §四 |
| G3 | 模式名 4–8 字、适用/不适用边界、3–7 步、≥3 反模式、检验标准、跨领域迁移、成熟度标注 | ✅ [07 篇](../concepts/07-transferable-pattern.md)：「接口先于算子」6 字、5 步、4 反模式、5 条检验、2 个跨领域推演、L1 单案例标注、`id` 唯一 |
| G4 | 单一职责、可独立验证、预提交门禁、Conventional Commits | ⚠️ 文件集单一主题、限定路径门禁全绿，且交付复核时**全量 toctree 与计数五面对账均已转绿**；**git 提交因 3 个并发 WIP 未进 HEAD 而延后**，见 §七 |
| V | 4 视角全覆盖、意见 ≥5 条、采纳 ≥2 条并实际改写 | ✅ 7 条 / 采纳 6 条（含 1 条部分采纳），改写位置逐条登记于 §五 |

## 七、门禁基线说明（先测后判）

**动手前实测基线**：

- `check-bundles-index.py` ✅ **绿**：9 域 / 65 组 / **759 束**，frontmatter、计数行、节标题、分组表、toctree 五面一致；
- `check-toctrees.py` ⚠️ **存量红 9 处**，全部位于当时未提交的 `jishu/ai/models/seed-audio-1-5/`（8 个不可达内容文件 + 缺根 `index.md`）。该目录属**他方并发 WIP**，父仓另有对应 `.trae/specs/seed-audio-1-5-okf-wiki/`；本会话按「不代改他方 WIP」纪律未触碰。
- 关键口径：该 WIP 因缺 `index.md` 且不计入 `bundle_subs`，**未被 `check-bundles-index.py` 计入束数**，故本束入库后树计数为 760。

**并发纪律**：只点名提交本束与手写索引增量；自动生成的全量索引不入库；共享计数文件按「HEAD + 仅本束增量」写入，不刷入他方 WIP。

### 交付复测与续接复核（2026-12-01 实测）

| 门 | 命令 | 结果 | 归因 |
|----|------|------|------|
| 计数五面对账 | `check-bundles-index.py` | ✅ `EXIT=0`：9 域 / 65 组 / **762 束**，frontmatter、计数行、节标题、分组表、toctree 五面一致 | 首轮绿为 761；并发 WIP 作者自行对齐后树真值 762 |
| toctree 限定本束 | `check-toctrees.py <bundle>/index.md` | ✅ `EXIT=0`：零断链、全部内容文档可达 | — |
| toctree 全量 | `check-toctrees.py` | ✅ **续接复核 `EXIT=0`** | 首轮 13 处红全部位于并发 WIP `sheke/industry/skillpay-skill-monetization/`（12 个不可达 + 缺根 `index.md`），对方补齐后消解；动手前基线 9 处位于 `seed-audio-1-5/`，同样由对方补齐消解。**涉及本束者始终为 0** |
| UTF-8 | `check-utf8.py` | ✅ `EXIT=0`：13771 个文件 | — |
| 资产基线 | `check-asset-baseline.py` | ⚠️ **提交后判门**，工作区红属预期 | 残差随并发写入实时增长 `+277915 → +298435 → +299708`。同刻快照闭合：工作区 `doc/bundles` 下 13749 个 md 共 105974132 B − CRLF 归一 521730 B − HEAD 105152694 B = **+299708**，与门禁残差**差额 0**；内容侧为 50 个未跟踪 WIP md（297019 B，其中本束 18 个 / 95872 B）与 9 个共享索引增量，归一侧为 3439 个存量 CRLF 文件。非行尾归一失效 |
| Python 红线 | `pytest tests/unit/test_no_future_annotations.py` | ⚠️ 系统 python 与项目 `.venv` 均未安装 pytest，未运行 | 本束**不含任何 `.py` 文件**（0 个），该门与本次变更无关 |
| 机械自检 | 本束自建脚本 | ✅ 18 文件均为 LF 无 BOM；内联链接与 toctree 条目**双解析 0 失败**；F-001～F-056 连续；首页 / concepts 索引 / facts / verification / log 五处口径同为 56；10 篇原子页 1859–3442 字符 | 索引页与事实台账按同族先例惯例豁免页长门 |

> **并发动态补记与消解**：本束同步完成后，`check-bundles-index.py` 五面对账曾绿于树真值 761 / 563 / 319；随后第三个并发 WIP `skillpay-skill-monetization/` 补齐根 `index.md` 并被计入目录树，树真值变为 762，一度出现 `sheke/ · 97 → 98` 的三处计数漂移。按 `check-bundles-index.py` 模块文档「本地若混入他会话未提交 WIP，差异信息按『谁添加谁对账』处理」原则，本会话**未追改**共享索引。续接复核时该漂移已由 WIP 作者自行对齐：当前真值 **762 / 563 / 319 / practice 36 / 34 / sheke 98**，五面对账与全量 toctree 均为 `EXIT=0`，本束 `+1` 完整保留。

**G4 判定：门禁已全绿，git 提交延后，不虚报通过。** 三个 WIP 在结构上已完整、工作区门禁全部转绿，但 HEAD 仍停在 `8a13a329`、三个目录均未跟踪且共享计数文件被多方修改。按「全量生成的索引不随知识包入库」「不代改他方 WIP」「提交前重验 HEAD」三条纪律，本会话只落地文件与手写索引增量，**不代提交**；否则单独提交本束会让提交态出现「HEAD 声明 759 束 / 树 760 束」的计数红。同族先例 `apple-health-ai-usage-study` 的 verification.md 采用同一处置。

**并发收口步骤**（三方 WIP 都进 HEAD 后执行）：

1. `git status` 与 `git log -1` 确认 HEAD 稳定、三方 WIP 已各自提交；
2. 以新 HEAD 重跑 `check-bundles-index.py` 与 `check-toctrees.py`，按目录树真值重建五面计数；
3. 点名提交本束文件集 + `practice/index.md`（禁用 `git add .`）；
4. 另起一枚「重建索引」提交单独处理共享计数文件；
5. 在提交态复跑 `check-asset-baseline.py`，残差应归零（本门须在提交后判）。
