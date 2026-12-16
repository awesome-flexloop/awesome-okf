---
type: reference
title: "P0 核验：20 项主张的独立证据与评级（9 ✅ / 10 ⚠️ / 1 ❌）"
description: "brainos-second-brain 束的 P0 核验记录——对源文与仓库中的日期、数量、架构声明、门禁规范、性能/效果主张逐项独立取证；✅ 为 S2/S3 文档与 API 可直接印证，⚠️ 为作者单源自述/口径差异/路线图设计态，❌ 为无对照组不可核验；核验日为 2026-12-16，复核优先项 11/12/14/16"
tags: [brainos, second-brain, verification, flagged, single-source]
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

# P0 核验：20 项主张的独立证据与评级

> 核验日期：2026-12-16；核验口径：能回查仓库文件/API 的记 ✅；只能回查同源 README 或存在口径差异/设计态/未实测的记 ⚠️；无数据支撑的成效主张记 ❌。统计：**9 ✅ / 10 ⚠️ / 1 ❌ = 20 项**。

## 1. 逐项核验表

| # | 核验项 | 源文/仓库说法 | 独立证据与核查结果 | 评级 |
|:--:|---|---|---|:--:|
| 1 | 开源仓库真实存在且公开 | 源文给出 GitHub 地址（F-008） | `S3` API 返回公开仓库 `youcan-huang/brainos`，`default_branch=main`；`S2` 可访问 | ✅ |
| 2 | 开源协议为 Apache-2.0 | 源文称 100% 本地纯 Markdown（Apache-2.0 协议）（F-045） | `S3` `license.spdx_id=Apache-2.0`；仓库根有 LICENSE/NOTICE；README「开源协议」一致 | ✅ |
| 3 | 仓库创建早于文章发布 | 源文宣布正式开源（F-013、F-019） | `S3` `created_at=2026-12-15T11:32:19Z`、`pushed_at=2026-12-15T23:56:52Z`；文章 `ct=1797400448` = 2026-12-16 13:54 UTC+8（早约 26 小时） | ✅ |
| 4 | 仓库定位与「第二大脑基座」一致 | 源文称个人上下文管理中心 / 上下文引擎（F-014） | `S3` description：「Personal Context OS: A Local-First, Human-in-the-Loop Second Brain Base for AI Agents」；`S2` README 一致 | ✅ |
| 5 | 四层架构与「1.0 覆盖下三层」 | 源文 F-030、F-031 | `S2` README「系统极简架构」明写本次开源完整覆盖「原始素材层 + 核心底座 + 协议中枢」，附架构图与闭环图 | ✅ |
| 6 | 归属四分法与逐字原话 🔒 | 源文 F-038、F-039 | `S2` AGENTS 四、architecture §4.2、prompts/06 G6、card-schema-spec：`source_type` 四值、`trust` 三档、`🔒` 原话需非摘要正文逐字核对 | ✅ |
| 7 | 三级隐私隔离 | 源文未提，属仓库机制 | `S2` AGENTS 五、architecture §4.2：`public/internal/private`，`private` 永不入检索与外部 MCP，`internal` 默认不可引用 | ✅ |
| 8 | G1–G8 八项门禁齐全 | 源文称踩坑机制（F-033） | `S2` prompts/06 §二：G1 状态、G2 字数、G3 标题、G4 原话一致、G5 金句零孤岛、G6 归属隐私矩阵、G7 去 AI 味、G8 唯一 ID/零断链；返回码 0 才放行 | ✅ |
| 9 | 六类卡片 + 十类切片路由 + 字数底线 | 源文 F-034、F-037（卡片分类与形态规则） | `S2` card-schema-spec §一、prompts/06 G2：frameworks/concepts/cases/expressions/questions/values 及字数底线 220/220/180/60/160/140 | ✅ |
| 10 | 每周体检项目数 | 源文「最关键的 3 件事」（F-027） | `S2` prompts/06 §1.2 列 3 项（积压 / 未核原话 / 检索缺口）+ 认知留白单列；QUICKSTART 指令⑤列 4 项（多「长期未用高价值卡」）→ 轻微口径差异 | ⚠️ |
| 11 | 「每天自动整理群聊/私聊/所有 AI agent 工作记录」 | 源文体验①（F-022）、自动采集（F-043） | `S2` README「版本形态说明」：当前公开的是纯 Markdown 通用基座，Go 单二进制内核/Web 控制台/MCP「正在独立研发打磨中」；采集调度见 architecture.md 设计与 prompts/06 规则 → 属**路线图能力/需自建调度**；文章 Section 06 亦自述 1.0 非程序化（F-053） | ⚠️ |
| 12 | 「100% 本地纯 Markdown、不绑定任何软件」 | 源文 F-045 | `S2` README 与 QUICKSTART 印证当前基座确为纯 Markdown；但 README 同页说明后续程序化内核计划（Go 单二进制 + MCP）→ 当前成立、未来形态待观察 | ⚠️ |
| 13 | 「数据永远留在硬盘、不上传第三方」 | 源文 F-045 | 仓库仅含 Markdown/提示词/说明，无运行代码可做行为审计；该声明属 README 设计意图 | ⚠️ |
| 14 | 「8 页图文 PDF 手册」与获取路径 | 源文「加企业微信领取」（F-046、F-056） | `S2`/`S3` 仓库树显示 `docs/BrainOS-本地上手操作手册.pdf`（5,396,218 字节）、README 称「8 页精装图文」；2026-12-16 完整本地克隆复核用 pypdf 实测为 **8 页**（封面 + 七章：人机分工与自动建库 / 旧资料导出·老库体检与旧 Skill 嫁接 / 冷启动建档与个人表达风格指纹 / 3 阶渐进导入与 A/B 对照测试提示词 / 6 维量化评估指标与日常 3 条核心指令 / 全局接入电脑里所有 AI 工具 / 可选进阶：图形化前端参考界面与自建看板）；**仓库已可直接下载**，与「加企微领取」并存 → 获取口径差异 | ⚠️ |
| 15 | 「5 分钟搭出只跑本机 127.0.0.1 的可视化看板」 | 源文 F-048 | `S2` 存在 `docs/web-console-spec.md`（7,518 字节，双皮肤「暖纸书房 / 夜间黑金」+ 六大视图规范：系统总览 / 待确认收件箱 / 重点与项目 / 核心认知 / 知识库与备料 / 连接与技能）；本任务未实测搭建耗时 | ⚠️ |
| 16 | 「省至少一半维护时间、放大 3–5 倍价值」 | 源文 F-037 | 无对照组、无样本量、无测量口径；作者自述，**不得当基准引用** | ❌ |
| 17 | 「参考 Hermes」「参考卡帕西 LLM WIKI 思路」 | 源文 F-035、F-036 | 仅源文单方说明，未给出处/链接；本次未做独立溯源；完整克隆全仓库 md/json 检索无 `Hermes` / `卡帕西` / `Karpathy` 命中 | ⚠️ |
| 18 | 上一篇微信文章链接可达性 | 源文提及上一篇（F-012）并给出内链 | 实测返回「名誉保护投诉指引」页（微信公众平台，`ct=1606465434` → 2020-11-27）；正文不可达 → `not-collected` | ⚠️ |
| 19 | 作者履历（《运营之光》、14 年+创业、三节课估值 30 亿+） | 源文末署名 + 仓库 README「About Us」 | 仅同源单方描述，未做第三方核验 | ⚠️ |
| 20 | 「GPT-6.3 发布」时点背景 | 源文 F-049 | 本次未对该外部时点做独立核验；与主线架构无因果，不作为论据 | ⚠️ |

## 2. 统计与结论

| 评级 | 数量 | 条目 |
|:--:|:--:|---|
| ✅ 可独立印证 | 9 | 1、2、3、4、5、6、7、8、9 |
| ⚠️ 单源/口径差异/设计态 | 10 | 10、11、12、13、14、15、17、18、19、20 |
| ❌ 不可核验 | 1 | 16 |

- **结论**：本束 `status: flagged`。核心架构与治理机制（四层、四机制、归属、隐私、G1–G8、卡片规范）可由同作者开源仓库文档直接印证；**效果数字、自动化程度、数据本地性、获取路径**存在作者自述、路线图或口径差异，须按边界使用（见 [05 证据分层与边界](../concepts/05-boundaries-and-verification.md)）。
- **复核优先级**：11（程序化内核何时落地）、12（形态变化）、14（手册获取口径）、16（是否有对照数据）。

## 3. 失败清单（not-collected）

| 对象 | 失败信号 | 处置 | 下一步 |
|---|---|---|---|
| `S4` 上一篇微信文章 `_2kC-fXw7UjneZSrsC9CVQ` | 返回「名誉保护投诉指引」页（2020-11-27） | 记 `not-collected`，不据标题猜内容 | 链接恢复或重新发布后再采 |
| 手册 PDF 正文 | 首轮未解析；2026-12-16 完整本地克隆复核已用 pypdf 确认 8 页（封面 + 七章） | 已关闭，仅记录页数与章节主题，不复制原文 | 如需引用具体页内容再按需摘录 |
| 代码行为审计 | 仓库无运行代码（纯 Markdown/提示词） | 记不可审计 | 待程序化内核发布后复核 |

## 4. 复核记录（2026-12-16 · 完整本地克隆）

- **复核对象**：GitHub 仓库 `youcan-huang/brainos` 完整本地克隆（`origin/main` 快照 `883f5064`，2026-12-15 20:16 +08，共 83 个文件；文本文件与此前按需抓取内容在行尾归一后逐字一致）。
- **补齐核对范围**：`prompts/01`～`06` + `05-ai-flavor-rules.json`（P0–P16 提示词全集）；`docs/` 5 份文档（含 `mcp-rest-contract.md` 14 个标准 MCP/REST 接口、`web-console-spec.md` 六大视图）；`templates/empty-vault/` 全量模板与 `templates/demo-vault/` 6 张示范卡（frameworks 2、concepts 1、cases 1、questions 1、expressions 1）+ 坏卡夹具；`docs/BrainOS-本地上手操作手册.pdf` 8 页。
- **评级变化**：无。`✅ 9 / ⚠️ 10 / ❌ 1 = 20` 保持不变；项 14 的「8 页」得到实测印证，但「加企微领取 vs 仓库直接下载」的获取口径差异仍在，维持 ⚠️；项 15 未实测、项 16 无对照数据、项 17 仍单源；`status: flagged` 不变。
- **未引入新 F 编号**：复核补充事实记入 [source-ledger.md](source-ledger.md) §5，F-001–F-057 与 T-001–T-012 编号不动。
