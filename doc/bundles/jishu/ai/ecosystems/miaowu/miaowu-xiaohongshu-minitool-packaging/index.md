---
okf_version: "0.2"
type: bundle
title: "用 Meoo 打包并发布小红书小工具指南：静态 ZIP → Builder Hub 上传五步链"
description: 以微信公众号「秒悟Meoo」2026-11-15 邀测教程文《（邀测中～）用 Meoo 一键发布小红书小工具！》为唯一事实源，拆出「形态闸 → 打包入口 → 打包位置二选一 → ZIP 与生成材料 → 小红书创作服务平台上传送审 → 审核通过后挂载」五步链；源文四项硬约束（PC/移动端兼容、仅静态网页、ZIP ≤ 10 MB、运行时暂不支持外部服务与数据库）经小红书小工具开发者文档交叉核验；现行 Meoo 官方文档（取证 2026-12-16）已改为点选直发路线，本束为前代打包路线记录（flagged）
tags: [meoo, miaowu, xiaohongshu, minitool, packaging, zip, builder-hub, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T15:00:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T15:40:00+08:00"
status: flagged
stale_after: "2027-05-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/PFuhblOZMXxInsk3Y3Hpuw
    title: "（邀测中～）用 Meoo 一键发布小红书小工具！（微信公众号「秒悟Meoo」，2026-11-15）"
  - id: S2
    resource: https://docs.meoo.com/features/xiaohongshu-mini-tool
    title: "小红书小工具创作与发布 - Meoo 官方文档（取证 2026-12-16）"
  - id: S3
    resource: https://miniapp-sandbox.xiaohongshu.com/minitool/doc
    title: "小红书小工具开发者文档（运行环境与 Builder Hub 入口，取证 2026-12-16）"
  - id: S4
    resource: ../miaowu-xiaohongshu-minitool-guide/index.md
    title: "同库知识包 · 秒悟 Meoo 创作并发布「小红书小工具」指南（2026-12-15）"
  - id: S5
    resource: ../miaowu-product-guide/index.md
    title: "同库知识包 · 秒悟 Meoo 产品功能全景指南"
---

# 用 Meoo 打包并发布小红书小工具指南：静态 ZIP → Builder Hub 上传五步链

> ⚠️ **时效与单源提示**：本束 `status: flagged`。事实源是 2026-11-15 的**邀测期**教程文（标题带「（邀测中～）」，文末要求后台留言「小红书小工具」开通测试权限，F-011、F-048）。取证 2026-12-16 的 Meoo 官方文档（`S2`）**已不再记载打包 ZIP 路径**，改为「绑定账号 → 完善发布信息 → 扫码预览 → 送审 → 审核五态 → 更新」的点选直发路线；同库 2026-12-15 的 [miaowu-xiaohongshu-minitool-guide](../miaowu-xiaohongshu-minitool-guide/index.md) 记录的就是后一代路线（T-007）。**请在沿用前先核对该路径当前是否仍可用**；源文单源项（10 MB 上限、打包方式二选一、「生成材料」、邀测方式）均标 ⚠️。
>
> **类型**：操作指南 + 路线对照（guide）——`concepts/` 讲五步操作链与硬约束，`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：源文只有点击步骤与一段自然语言示例提示词，无可独立运行的命令/代码/实测记录，两问可复现性判定见 [knowledge-map.md](references/knowledge-map.md) §4。
> **主源**：`S1`（公众号「秒悟Meoo」2026-11-15 08:11 UTC+8 发布，`ct=1794701460`，1,336 字符 / 33 段 / 20 图 / 0 链接）。
> **交叉核验**：`S2` 印证字段规格与现行路线已改为直发；`S3` 印证受限沙箱纯 Web、页面不能直接请求外部服务、Builder Hub → 小工具入口；`S4` 用于路线代际对照。

## 1. 这篇文章回答什么问题

源文回答「**已经用 Meoo 做了一个应用，怎么把它变成能挂在小红书笔记里的小工具**」：先给四条打包前约束（F-014–F-017），再按五节走完流程——① 点「发布至小红书」（首次先完成应用发布；F-019–F-021）；② 选择打包位置（在当前应用打包 / 复制应用并打包，F-024–F-031）；③ 从 ZIP 卡片下载压缩包，可选「生成材料」（F-032–F-035）；④ 到 PC 端小红书创作服务平台「Builder Hub」→「小工具」→「上传并部署代码」，填名称/简介/图标/封面/权限，扫码预览后提交审核（F-036–F-045）；⑤ 审核通过后发笔记挂载，卡片「用一用」进入（F-046–F-047）。

## 2. 本束章节结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 源文讲什么？五步链怎么走？ | F-013–F-048；T-001 | [00 概览](concepts/00-overview.md) |
| ② 准备与硬约束 | 打包前要确认哪四件事？ | F-014–F-017；`S3`；T-002 | [01 准备与硬约束](concepts/01-prepare-and-constraints.md) |
| ③ Meoo 打包 | 入口怎么点？打包位置怎么选？拿什么产物？ | F-019–F-035；T-003、T-004、T-008 | [02 从 Meoo 打包](concepts/02-package-from-meoo.md) |
| ④ 上传与送审 | 小红书侧去哪上传？填什么？怎么预览送审？ | F-036–F-045；`S2`；T-005 | [03 小红书上传与送审](concepts/03-upload-in-builder-hub.md) |
| ⑤ 挂载与邀测 | 审核通过后怎么挂？口径差异与路线代际？ | F-045–F-048；`S2`、`S4`；T-006、T-007、T-010 | [04 挂载与邀测](concepts/04-mount-and-beta.md) |
| ⑥ 落地 | 从头到尾逐项打勾什么？ | T-009 | [05 上线清单](concepts/05-adoption-checklist.md) |

方法层另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「打包交接发布」）、[references/knowledge-map.md](references/knowledge-map.md)（三层地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **「一键发布」是两段交接**：Meoo 负责把应用适配并打包成静态 ZIP（F-028–F-035），上传、填字段、扫码预览与送审发生在小红书创作服务平台（F-037–F-044）。
2. **能不能打包由形态闸决定**：静态网页、PC/移动端都预览过、ZIP ≤ 10 MB、运行时不能调外部服务或使用数据库（F-014–F-017）。
3. **路线有时效**：本文是 2026-11-15 邀测期的打包路线；现行官方文档已换为点选直发路线——沿用前先核对（T-006、T-007、T-010）。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断能不能照做 | 本页 → [04 挂载与邀测](concepts/04-mount-and-beta.md) §3–§5 | 一页路线与口径判断 |
| 手上已有应用想打包 | [01 准备与硬约束](concepts/01-prepare-and-constraints.md) → [02 从 Meoo 打包](concepts/02-package-from-meoo.md) | 形态闸通过 + ZIP 与材料 |
| 卡在小红书后台上传/送审 | [03 小红书上传与送审](concepts/03-upload-in-builder-hub.md) → [05 上线清单](concepts/05-adoption-checklist.md) | 字段表 + 十项核对 |
| 想知道为什么这样设计 | [insights.md](insights.md) → [patterns.md](patterns.md) | 五条洞察 + 一个可迁移模式 |
| 事实出处与可信度 | [references/source-ledger.md](references/source-ledger.md) → [references/verification.md](references/verification.md) | 48 条事实 + 18 项核验 |

## 5. 与同组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-xiaohongshu-minitool-guide](../miaowu-xiaohongshu-minitool-guide/index.md) | 2026-12-15 教程文：点选直发六步链、《捕梦网》规格提示词、宿主能力边界 | **路线代际对照**：对方是后一代直发路线；本束是前一代打包上传路线 |
| [miaowu-treasure-tool-awards](../miaowu-treasure-tool-awards/index.md) | 宝藏小工具大赏活动规则与投稿 | 本束不涉及活动条款 |
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 平台功能全景 | 上游事实源 |
| [miaowu-cloud-readiness](../miaowu-cloud-readiness/index.md) | 云服务自测与上线就绪 | 「运行时不能调用外部服务或使用数据库」的相邻约束 |
| 本束 `miaowu-xiaohongshu-minitool-packaging` | 已有应用 → 静态 ZIP → Builder Hub 上传送审 → 审核通过后挂载 | 记录前代打包路线与四项形态硬约束 |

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

- **路线已被换代**：取证 2026-12-16 的 `S2` 不记载打包 ZIP 路线（核验项 9 ⚠️）；沿用前先看当前界面与官方文档。
- **多项为源文单源**：10 MB ZIP 上限（核验项 7）、打包方式二选一（核验项 10）、「生成材料」（核验项 11）、邀测与留言开通（核验项 17）、示例提示词未实跑（核验项 18）均标 ⚠️。
- **字段规格参考自 `S2`**：名称/简介 ≤ 14 字、图标 1:1 ≤ 5 MB、封面 3:4 ≤ 10 MB 出自 Meoo 官方文档发布信息表；小红书创作服务平台上传页字段以当前页面为准。
- **「用一用」入口文案**：仅源文出现（F-013、F-047），未在官方文档逐字查到（核验项 16 ⚠️）。
- **利益相关**：源文为平台方官方公众号教程且文末引导留言，无广告标注（F-008、F-048）。
- **复核优先项**：7、9、10、11、17（见 [verification.md](references/verification.md)）；`stale_after: 2027-05-15`。
