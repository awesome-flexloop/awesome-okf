---
type: concept
title: "05 证据分层与边界：哪些被仓库印证、哪些是作者自述或路线图"
description: "把本束 20 项 P0 核验结论分三层呈现——仓库文档/API 可独立印证、作者自述或看板/手册口径差异、不可核验或不可达项；逐项给出证据、评级与复核动作，并说明本束为何标 status: flagged"
tags: [brainos, verification, evidence-layers, flagged, single-source, boundary]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T15:00:00+08:00"
status: flagged
stale_after: "2027-06-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg
    title: 我的“1号位第二大脑”系统，正式开源（微信公众号「黄有璨」，2026-12-16 13:54）
  - id: S2
    resource: https://github.com/youcan-huang/brainos
    title: youcan-huang/brainos · GitHub 开源仓库文档与模板（取证 2026-12-16）
  - id: S3
    resource: https://api.github.com/repos/youcan-huang/brainos
    title: GitHub API 仓库元数据快照（取证 2026-12-16）
  - id: S4
    resource: https://mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ
    title: 上一篇微信文章链接（返回「名誉保护投诉指引」，not-collected）
---

# 05 证据分层与边界：哪些被仓库印证、哪些是作者自述或路线图

> 本束 `status: flagged`。判断依据不是「文章写得像不像真的」，而是每一条主张能落到哪一层证据：
> **L1 仓库/API 可独立印证**（README、docs、templates、prompts 或 GitHub API 可回查）；
> **L2 作者单源自述**（只在文章或仓库 README 出现，无第三方/实测对照）；
> **L3 路线图或设计态**（仓库明写「研发中」「规范设计」或仅有架构文档，当前 1.0 不提供开箱能力）；
> **L4 不可达**（链接失效或需加企微领取）。

## 1. 核验总览：20 项 P0（9 ✅ / 10 ⚠️ / 1 ❌）

明细表见 [references/verification.md](../references/verification.md)。按层级归纳：

### L1 可独立印证（✅，9 项）

| # | 核验项 | 证据 |
|:--:|---|---|
| 1 | 仓库存在、公开、默认分支 `main` | `S3` API；`S2` 可访问 |
| 2 | 许可证 Apache-2.0 | `S3` license.spdx_id；`S2` LICENSE 与 README「开源协议」 |
| 3 | 仓库创建时间早于文章发布 | `S3` `created_at=2026-12-15T11:32:19Z`；文章 `ct=1797400448` = 2026-12-16 13:54 UTC+8 |
| 4 | 仓库描述与开源定位一致 | `S3` description「Personal Context OS: A Local-First, Human-in-the-Loop Second Brain Base for AI Agents」 |
| 5 | 四层架构与「开源下三层」 | `S2` README「系统极简架构（本次开源完整覆盖底下的『原始素材层 + 核心底座 + 协议中枢』）」 |
| 6 | 归属四分法 + 逐字原话 🔒 | `S2` AGENTS 四；architecture §4.2；prompts/06 G6 |
| 7 | 三级隐私隔离 | `S2` AGENTS 五；architecture §4.2（public/internal/private） |
| 8 | G1–G8 八项门禁齐全 | `S2` prompts/06 §二（G1 状态…G8 唯一 ID） |
| 9 | 六类卡片 + 十类切片路由 + 字数底线 | `S2` card-schema-spec 一；prompts/06 G2 |

### L2 单源自述 / 口径差异（⚠️，10 项）

| # | 核验项 | 现状与差异 | 处置 |
|:--:|---|---|---|
| 10 | 每周体检条目数 | 源文 3 项（积压/认知空白/高频盲区）；`prompts/06` §1.2 列 3 项；QUICKSTART 指令⑤列 4 项（多「长期未用高价值卡」） | 按并集执行；本束标注差异 |
| 11 | 「每天自动整理群聊/私聊/AI 工作记录」 | README 明写当前开源为纯 Markdown 通用基座；Go 单二进制内核 + MCP + Web 控制台「正在独立研发打磨中」；自动采集调度见于 architecture.md 与 prompts/06 的设计/规则 | 标为**路线图能力**，不写成开箱功能 |
| 12 | 「100% 本地纯 Markdown、不绑定软件」 | 当前基座确为纯 Markdown（README）；但路线图含程序化内核与 MCP | 当前成立，未来形态待观察 |
| 13 | 「数据永远留在硬盘、不上传第三方」 | 仓库只有 Markdown/提示词/说明，无运行代码可做行为审计；属 README 设计声明 | 标为设计声明，非已审计事实 |
| 14 | PDF 手册获取路径 | 源文「加企业微信领取」；仓库 `docs/BrainOS-本地上手操作手册.pdf`（5,396,218 字节）已公开可直接下载；2026-12-16 完整克隆复核 pypdf 实测 **8 页 = 封面 + 七章**（人机分工与自动建库 / 旧资料导出·老库体检与旧 Skill 嫁接 / 冷启动建档与表达风格指纹 / 3 阶渐进导入与 A/B 对照 / 6 维量化评估与日常 3 条核心指令 / 全局接入所有 AI 工具 / 可选看板） | 两套口径并存；不强制加企微；页数已实测 |
| 15 | 「5 分钟搭出本地 127.0.0.1 看板」 | `docs/web-console-spec.md` 存在（7,518 字节，双皮肤 + 六大视图规范）；无实测记录 | 标为未实测作者口径 |
| 17 | 「参考 Hermes」「参考卡帕西 LLM WIKI 思路」 | 源文单方说明，未给出处链接；完整克隆全仓库 md/json 检索无相关关键词命中 | 单源标注，不当作已证实的技术谱系 |
| 18 | 上一篇微信文章链接 | 返回「名誉保护投诉指引」页（微信公众平台，ct=1606465434 = 2020-11-27），正文不可达 | `not-collected`，不臆测其内容 |
| 19 | 作者履历（《运营之光》、14 年+创业、三节课估值 30 亿+） | 仅见于仓库 README「About Us」单源 | 单源标注，未做第三方核验 |
| 20 | 「GPT-6.3 发布」时点背景 | 源文提及，未在本任务核验（与主线架构无因果） | 单源标注，不作为论据 |

### L4 不可核验（❌，1 项）

| # | 核验项 | 结论 |
|:--:|---|---|
| 16 | 「省至少一半维护管理时间、放大 3–5 倍价值」 | 无对照组、无测量口径、无样本量；作者自述，**不得当作基准引用** |

## 2. 三类关键边界（使用前必读）

1. **基座 ≠ 全套自动化**：1.0 覆盖原始素材层 + 核心底座 + 协议中枢；应用层工作流（内容创作、小红书图文、不出镜口播、私域运营）与程序化内核在路线图中（F-031、F-053–F-055，`S2` README「开源边界说明」「版本形态说明」）。
2. **设计声明 ≠ 行为审计**：数据留在本硬盘、不上传第三方、100% 本地纯 Markdown 都是仓库文档声明；本任务只读仓库，未做代码行为审计（仓库本身也无运行代码）。
3. **单条经验 ≠ 普遍效果**：「省一半维护时间」「放大 3–5 倍价值」「5 分钟搭看板」「A/B 合格参考线」都是作者给出的经验值或建议阈值，不是经过对照实验的行业结论（核验项 15、16；`S2` QUICKSTART 五-3 表中「常见基准」亦未给样本来源）。

> **为什么仍值得收进知识库？** 架构分层、归属四分法、逐字原话锁、隐私三级、G1–G8 门禁、三阶喂料与 A/B 六维**都是可逐条对照文档核验的设计**；把「哪些可核验、哪些是自述、哪些是路线图」分开，就能在借它的结构时不被成效数字带偏。

### 二次复核（2026-12-16 · 完整本地克隆）

在 GitHub `origin/main` 完整克隆（快照 `883f5064`，83 个文件）上补查了首轮未展开的内容：**`prompts/02`–`04` 的 P0–P16 提示词全集**（含 P5 逐字稿原话核对 `locateQuote`、P6 查重归并、K-1 150 字同题盲测与 K-3 改稿增量进化、P15 一页弹药简报、P16 方案预审官与 A/B/C 答疑守卫）、**`docs/mcp-rest-contract.md` 的 14 个标准 MCP/REST 接口**（只读 5 + 答疑守卫 1 + HITL 4 + 采集/运维 4）、**`docs/web-console-spec.md` 的双皮肤六大视图**、**`demo-vault` 的 6 张示范卡 + 1 张坏卡夹具**，并用 pypdf 实测 PDF 为 **8 页（封面 + 七章）**。评级与计数**未变**（9 ✅ / 10 ⚠️ / 1 ❌ = 20）；`status` 仍为 `flagged`。明细见 [verification.md](../references/verification.md) §4 与 [source-ledger.md](../references/source-ledger.md) §5。

## 3. 复核触发条件

- 仓库发布程序化内核 / MCP / Web 控制台公测（核验项 11、12、15 需重评）；
- PDF 手册与 QUICKSTART 内容发生版本更新（核验项 10、14 需同步）；
- README「About Us」或作者公开资料更新（核验项 19）；
- 上一篇微信文章链接恢复或文章重新发布（核验项 18）；
- 任何复现实验得出对照组数据（核验项 16 可升级）；
- 快照时效：`stale_after: 2027-06-15`；GitHub 元数据（stars/forks）仅代表 2026-12-16 快照。
