---
type: reference
title: 知识地图与复现性判定
description: 本束三层结构（54 条事实 / 5 条洞察 / 10 个构造物）与概念文档映射；回答 wechat-public-okf 的两问复现性判定（不设 examples/）；列出与同分组各束的分工及使用边界
tags: [meoo, miaowu, xiaohongshu, mini-tool, contest, knowledge-map]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:30:00+08:00"
status: draft
stale_after: "2027-01-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/MV4YLiY8iiPBW5kHhdNepw
    title: 「Meoo 宝藏小工具大赏」火热进行中，参与比赛赢大疆 Pocket、拍立得！（微信公众号「秒悟Meoo」，2026-12-14）
  - id: S3
    resource: https://meoogemtool.events.meoo.com/?meoofrom=xhstool_offcial
    title: Meoo 宝藏小工具大赏 - 官方活动落地页
---

# 知识地图与复现性判定

## 1. 三层结构

| 层 | 内容 | 规模 | 落点 |
|---|---|---|---|
| L1 事实层 | F-001–F-054（页面事实 11 / 源文主张 43）+ 8 个信源 S1–S8 | 54 条 | [source-ledger.md](source-ledger.md) |
| L1.5 核验层 | P0 核验 24 项（✅ 10 / ⚠️ 14 / ❌ 0） | 24 项 | [verification.md](verification.md) |
| L2 洞察与实践层 | 洞察 I1–I5 + 可迁移做法 M1–M4 + 迁移模式 1 条 | 5 + 4 + 1 | [insights.md](../insights.md)、[patterns.md](../patterns.md) |
| L3 构造层 | T-001–T-010（对照表 / 流程卡 / 时间轴 / 清单） | 10 个 | 概念文档与 `references/source-ledger.md` §4 |

## 2. 概念文档映射

| 概念文档 | 主要 F 编号 | 构造物 |
|---|---|---|
| [00-overview.md](../concepts/00-overview.md) | F-001–F-010、F-043–F-049 | 一页速览 |
| [01-awards-and-prizes.md](../concepts/01-awards-and-prizes.md) | F-011–F-014、F-022–F-026、F-032 | T-001、T-002 |
| [02-three-steps.md](../concepts/02-three-steps.md) | F-015–F-021、F-035–F-042 | T-003、T-007、T-008 |
| [03-timeline-and-review.md](../concepts/03-timeline-and-review.md) | F-008–F-010、F-014、F-027–F-028 | T-004、T-009 |
| [04-faq-and-boundaries.md](../concepts/04-faq-and-boundaries.md) | F-022–F-031、F-051–F-054 | T-005、T-006、T-010 |
| [05-entry-checklist.md](../concepts/05-entry-checklist.md) | 全束汇总 | T-005–T-010 |

## 3. 复现性判定（wechat-public-okf 两问）

| 问题 | 判定 | 依据 |
|---|---|---|
| ① 是否包含读者可照做的安装 / 配置 / 代码 / 调用 / 实测流程？ | 部分：有平台内操作步骤（创建小工具 → 绑定账号 → 完善信息 → 扫码预览 → 送审 → 发笔记挂载），但**没有安装、配置、代码或 API 调用** | `S2` 官方文档给出界面路径与字段限制；`S1` 海报 Step 01–03 为简化流程 |
| ② 这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？ | 否：`S1` 是活动公告，未提供作者实测记录、输入输出样例、链接示例或审核耗时数据；`S2` 给出步骤顺序与界面状态，但不是可自动验证的输入输出 | `F-032`、`F-052`、`F-054`；`S2` 审核五态 |

**结论**：两问任一为否 → **不设 `examples/`**。可照着做的部分以「流程卡 + 准备表 + 倒排清单」的形式写入 `concepts/`（T-003、T-007、T-009），不夸大为可复现代码教程。

## 4. 与同分组各束的分工

| 同组知识包 | 关系 | 说明 |
|---|---|---|
| [miaowu-product-guide](../../miaowu-product-guide/index.md) | 上游平台能力 | 平台全景与创建类型总览；本束只取「小工具」类型 |
| [miaowu-bounty-plaza](../../miaowu-bounty-plaza/index.md) | 相邻激励计划 | 赏金/共创类激励；本束是「创作赛事 + 双轨评奖」的另一种激励形态 |
| [miaowu-miniprogram-publish-guide](../../miaowu-miniprogram-publish-guide/index.md) | 相邻发布渠道 | 微信小程序发布链路；本束是小红书小工具发布链路 |
| [miaowu-dual-miniprogram](../../miaowu-dual-miniprogram/index.md) | 相邻发布渠道 | 微信 + 支付宝双端小程序；本束不涉及支付宝 |
| [miaowu-vibe-video-guide](../../miaowu-vibe-video-guide/index.md) | 相邻教程形态 | 以平台教程为主；本束是活动规则驱动 |
| [miaowu-xiaohongshu-minitool-guide](../../miaowu-xiaohongshu-minitool-guide/index.md) | 同主题相邻束 | 从另一篇教程文讲「小红书小工具创作并发布」（含《捕梦网》规格提示词与四阶段验收、flag 主题）；本束从活动公告讲「大赏规则与参赛合规」，两束按「做出来」vs「参赛评奖」分工 |
| [miaowu-anxun-zhiyan-case](../../miaowu-anxun-zhiyan-case/index.md) | 写法参照 | 同源「官方公告 + 独立核验」写法参照（不提供本束事实） |

## 5. 使用边界

- **时效强**：整束绑定本次大赏（投稿截止 2027-01-10、公布 2027-01-15）；`stale_after: 2027-01-16`，此后仅作「平台活动设计」历史样本。
- **不作获奖或收益承诺**：源文未给概率、往届数据或变现数据；`F-047` 的变现口径为媒体报道，未获小红书本方公告。
- **规则以官方为准**：引用奖品、评审、话题、FAQ 时注明出自 `S1` 海报 / `S3` 活动页，遇变更以官方最新页面为准。
- **发布细节以 `S2` 为准**：海报三步是简版；字段限制、审核五态与版本更新以官方文档 `S2` 为准。
