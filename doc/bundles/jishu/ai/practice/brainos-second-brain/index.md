---
okf_version: "0.2"
type: bundle
title: "黄有璨 BrainOS「1 号位第二大脑」开源：四层架构、协议中枢四机制与本地优先上下文基座"
description: "以微信公众号「黄有璨」2026-12-16 开源文《我的“1号位第二大脑”系统，正式开源》为唯一事实源，拆出四层架构与开源边界（原始素材层/核心底座/协议中枢/应用层，1.0 覆盖下三层）、协议中枢四机制（三类资产·归属四分法与逐字原话锁·自我档案与核心认知·跨宿主调用）、七个一级空间与读写边界，并用 GitHub 仓库 youcan-huang/brainos 的 README/docs/templates/prompts 交叉核验；「每天自动整理」「省一半维护时间放大 3-5 倍」等表述按作者自述与路线图能力降级（flagged）"
tags: [brainos, second-brain, personal-context-os, local-first, markdown, ai-os, knowledge-base, provenance, human-in-the-loop, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T15:00:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T15:10:00+08:00"
status: flagged
stale_after: "2027-06-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg
    title: 我的“1号位第二大脑”系统，正式开源（微信公众号「黄有璨」，2026-12-16 13:54）
  - id: S2
    resource: https://github.com/youcan-huang/brainos
    title: youcan-huang/brainos · GitHub 开源仓库（README / docs / templates / prompts，取证 2026-12-16）
  - id: S3
    resource: https://api.github.com/repos/youcan-huang/brainos
    title: GitHub API 仓库元数据快照（Apache-2.0 / created 2026-12-15T11:32:19Z / stars 10 / forks 8，取证 2026-12-16）
  - id: S4
    resource: https://mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ
    title: 上一篇《打算把我折腾了大半年的“第二大脑系统”，尝试开源》（链接返回「名誉保护投诉指引」，not-collected）
  - id: S5
    resource: https://ip.lhbl.com.cn/alliance/
    title: 一号位的 AI 工作系统 · AI + 超级 OPC/OPT 联盟（官网，抓取 2026-12-17）
  - id: S6
    resource: https://ip.lhbl.com.cn/alliance/alliance-starter-20261214.zip
    title: 第二大脑起步包（免费下载，ZIP 6,082,662 字节，Last-Modified 2026-12-14）
---

# 黄有璨 BrainOS「1 号位第二大脑」开源：四层架构、协议中枢四机制与本地优先上下文基座

> ⚠️ **作者自述与单源提示**：本束 `status: flagged`。源文是个人号开源公告（原创，无广告标注；文末引导扫码加企业微信领手册与入群，F-009、F-056），大量能力与成效是**作者自述**：「知识卡片规则能省至少一半维护时间、放大 3–5 倍价值」（F-037）无对照组数据，核验项 16 记 ❌；「每天自动整理群聊/私聊/AI 工作记录」（F-022）对应的是**路线图中的程序化内核与采集调度规则**，当前开源 1.0 自述为「非程序化版本」（F-053），核验项 11 记 ⚠️；「8 页 PDF 手册」文章说加企微领取，仓库 `docs/` 已可直接下载（核验项 14 ⚠️）。
>
> **类型**：开源项目解读 + 架构/方法教程（project guide / knowledge analysis）——`concepts/` 讲架构、四机制、治理门禁与上手路线，`references/` 给事实出处、P0 核验与知识地图；**不设 `examples/`**：本基座是纯 Markdown 目录 + 提示词规范，无可独立运行的代码，仓库自带脚手架需本地 AI 执行，两问可复现性判定见 [knowledge-map.md](references/knowledge-map.md) §5。
> **主源**：`S1`（公众号「黄有璨」2026-12-16 13:54 发布，ct=1797400448，正文约 7,822 字符 / 137 段 / 12 图）。
> **交叉核验**：`S2` 仓库 README、`docs/architecture.md`、`docs/QUICKSTART.md`、`templates/card-schema-spec.md`、`templates/empty-vault/AGENTS.md`、`prompts/05`、`prompts/06` 印证四层架构、归属四分法、G1–G8 门禁、七个空间与上手流程；`S3` 印证仓库公开性、Apache-2.0 与创建时间。
> **口径边界**：源文的「自动采集/自动整理/自动回写」属**完整系统能力描述**（architecture.md 的确定性内核 + prompts/06 的采集规则），当前开源 1.0 明示为非程序化版本；「参考 Hermes」「参考卡帕西 LLM WIKI 思路」是作者单方说明（核验项 17 ⚠️）；上一篇微信文章链接现返回投诉指引页（F-011，核验项 18 ⚠️）。全部复核于 2026-12-16，`stale_after: 2027-06-15`。

## 1. 这篇文章回答什么问题

源文回答「**作者折腾了一年的第二大脑系统开源了什么、为什么开源、怎么用**」：先给出开源动因与三个理由（F-013–F-019）；再用五条「接入体感」展示系统能做什么——每日整理「批奏折」、最懂你的 AI、个人上下文中枢、每周自动体检、内容自动生产与 AI 分身（F-020–F-029）；随后介绍 BrainOS 1.0 的**四层架构**与**协议中枢四机制**（F-030–F-045）；接着给出上手五步与本地看板路径（F-046–F-048）；最后用两个「分水岭」阐述「生产力归模型、生产资料属于自己」的判断（F-049–F-052）与版本形态声明（F-053–F-057）。

## 2. 本束章节结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 文章在讲什么？四层架构与开源边界是什么？ | F-001–F-019、F-030–F-032；T-001 | [00 概览](concepts/00-overview.md) |
| ② 四层架构 | 四层怎么分？下三层覆盖什么？七个空间怎么读写？ | F-030–F-032、F-045；T-001–T-002 | [01 四层架构与七个空间](concepts/01-architecture-and-spaces.md) |
| ③ 协议中枢四机制 | 三类资产、归属四分法、自我档案、跨宿主调用怎么做？ | F-033–F-045；T-003–T-004、T-010 | [02 协议中枢四机制](concepts/02-four-mechanisms.md) |
| ④ 治理门禁 | 归属/可信度/隐私怎么锁？G1–G8 查什么？去 AI 味怎么拦？ | `S2`（AGENTS/门禁规范/card-schema）；T-004–T-008 | [03 治理门禁与溯源](concepts/03-governance-and-provenance.md) |
| ⑤ 上手与验收 | 五步怎么走？三阶喂料与 A/B 六维怎么验？每周体检查什么？ | `S2`（QUICKSTART/architecture）；T-009–T-012 | [04 上手路线与验收](concepts/04-adoption-and-validation.md) |
| ⑥ 证据与边界 | 哪些是官方文档印证、哪些是作者自述/路线图能力？ | `S2`/`S3`；核验项 1–20 | [05 证据分层与边界](concepts/05-boundaries-and-verification.md) |
| ⑦ 官网与仓库 | `ip.lhbl.com.cn/alliance/` 与 `docs/` 是什么关系？免费/付费怎么分？ | F-058–F-075；T-013；`S2`、`S5`、`S6` | [06 官网与仓库文档的关系](concepts/06-alliance-site-vs-docs.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「上下文资产基座」）、[references/knowledge-map.md](references/knowledge-map.md)（三层知识地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **它卖的不是笔记软件，而是「AI 调用前的契约」**。七个空间里 `01-核心中枢/`、`02-战略库/` 默认只读，`03-知识卡片库/` 受控写入；`AGENTS.md` 规定每次任务必读什么、按场景加读什么（`S2`，T-002、T-010）——存量知识库缺的常常不是检索，而是「什么时候必须读哪一份」。
2. **防胡编靠字段与门禁，不靠提示词自觉**。归属四分法（自己 / 引自他人 / 推自他人 / 他人）+ `trust: 原话 🔒`（非摘要正文逐字核对）+ 三级隐私（public / internal / private）+ G1–G8 确定性门禁 + 人审 2 分钟拍板（F-038–F-041，`S2`，T-004–T-007）。
3. **1.0 是纯 Markdown 基座，不是开箱即用的自动化程序**。仓库明写当前开源的是「原始素材层 + 核心底座 + 协议中枢」；Go 单二进制内核、MCP、Web 控制台在路线图中（F-053、F-054、F-031，`S2`，核验项 11 ⚠️）。「每天自动整理」「每月自动做两门课」是完整系统/上层工作流的目标态，**别当成装上就有**。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得搭 | 本页 → [05 证据分层与边界](concepts/05-boundaries-and-verification.md) | 一页可信度与边界判断 |
| 想照着搭一套 | [00 概览](concepts/00-overview.md) → [01 四层架构与七个空间](concepts/01-architecture-and-spaces.md) → [04 上手路线与验收](concepts/04-adoption-and-validation.md) | 落点清单 + 五步路线 + A/B 验收表 |
| 想让 AI 不串台、不胡编 | [02 协议中枢四机制](concepts/02-four-mechanisms.md) → [03 治理门禁与溯源](concepts/03-governance-and-provenance.md) | 归属/可信度/隐私矩阵 + G1–G8 清单 |
| 已有 Obsidian/Notion 老库 | [04 上手路线与验收](concepts/04-adoption-and-validation.md) | 三阶喂料 + 六维指标 + 回滚边界 |
| 想复用到别处 | [patterns.md](patterns.md) → [insights.md](insights.md) | 可迁移模式 + 五条机制洞察 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [planning-with-files](../planning-with-files/index.md) | Manus 式 3-File Pattern 文件外存 + Hooks | 同属「上下文外置」，对象是 Agent 任务过程文件；本束对象是个人长期上下文资产基座 |
| [context-optimization](../context-optimization/index.md) | 上下文窗口压缩与 Token 成本 | 同属上下文工程，关注窗口与费用；本束关注真源、归属、门禁与跨宿主共享 |
| [ub-mode-coding-discipline](../ub-mode-coding-discipline/index.md) | 用可打分的检查约束 AI 编码纪律 | 同属「把纪律做成可机检规则」；本束的 G1–G8 面向知识卡而非代码 |
| [dsh-pet-raising-tutorial](../dsh-pet-raising-tutorial/index.md) | 把 DSH 接进 IM 放养 | 同属「个人 Agent 工作流」，不涉及知识资产的归属与门禁 |
| [ai-engineering-methodology](../ai-engineering-methodology/index.md) | AI 工程方法论谱系 | 方法论总览；本束是可落地的个人上下文基座实例 |
| 本束 `brainos-second-brain` | BrainOS 开源公告 + 四层架构 + 协议中枢四机制 + 治理门禁 + 上手验收 | 把「第二大脑/AI OS」拆成可核验事实、架构层、机制层与迁移实践 |

## 6. 文档结构

```{toctree}
:maxdepth: 2

concepts/index
insights
patterns
references/index
log
```

## 7. 已知边界

- **成效数字为作者自述**：「省至少一半维护时间、放大 3–5 倍价值」（F-037）无对照组与测量口径 → 核验项 16 ❌；本束不做效果承诺。
- **自动化能力分属路线图**：当前开源 1.0 为非程序化纯 Markdown 基座；六源采集、定时守护、MCP/REST、Web 控制台在 `docs/architecture.md` 与 `prompts/06` 中为设计与规则（F-053、F-054，核验项 11、12 ⚠️）。
- **数据本地性的可验证边界**：仓库仅含 Markdown/提示词/说明，无运行代码可做行为审计；「不上传第三方」为 README 设计声明（核验项 13 ⚠️）。
- **PDF 手册获取路径两套口径**：文章「加企微领取」（F-056）与仓库 `docs/BrainOS-本地上手操作手册.pdf`（5,396,218 字节）直接下载并存（核验项 14 ⚠️）；2026-12-16 完整克隆复核用 pypdf 实测为 **8 页 = 封面 + 七章**，「8 页图文」属实。
- **本地看板 5 分钟未实测**：`docs/web-console-spec.md` 存在，但「5 分钟搭好」为作者口径（F-048，核验项 15 ⚠️）。
- **引用来源单源**：Hermes、卡帕西 LLM WIKI、作者履历、「GPT-6.3 发布」均未在本束做第三方核验（核验项 17、19、20 ⚠️）。
- **上一篇链接不可达**：内链返回「名誉保护投诉指引」页（F-011，核验项 18 ⚠️），上一篇内容未纳入。
- **二次复核（2026-12-16 · 完整本地克隆）**：在 `origin/main` 完整克隆（快照 `883f5064`，83 文件）上补核 `prompts/02–04` 的 P0–P16 提示词全集、`docs/mcp-rest-contract.md` 的 14 个标准接口、`docs/web-console-spec.md` 双皮肤六大视图、`demo-vault` 6 张示范卡；PDF 实测 8 页；**核验计数不变（9✅ / 10⚠️ / 1❌ = 20）、F/T 编号不动、状态仍为 `flagged`**（见 [verification.md](references/verification.md) §4）。
- **复核优先项**：11、12、14、16（见 [verification.md](references/verification.md)）；`stale_after: 2027-06-15`。
- **官网与仓库的关系（2026-12-17 补录）**：`https://ip.lhbl.com.cn/alliance/` 是 BrainOS 的**官方网站与商业化入口**（免费起步包 → ¥999 年度社群 → 线下课），仓库 `docs/` 是**开源基座与规范真源**，二者同属黄有璨与 AI + 超级 OPC/OPT 联盟；免费起步包明写**不含自动采集/自动回流**（这些与 13 项应用层 Skill 属付费社群权益，公开仓库不可核验）；入门样例为四层精简版（非仓库 01–07 七空间），页面数字为自述/带假设测算；关系核验 6 项独立计数，见 [concepts/06](concepts/06-alliance-site-vs-docs.md) 与 [verification.md](references/verification.md) §5。
