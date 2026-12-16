---
okf_version: "0.2"
type: bundle
title: "Meoo 宝藏小工具大赏：双轨评奖、三步参与与授权边界"
description: 以微信公众号「秒悟Meoo」2026-12-14 公告文《「Meoo 宝藏小工具大赏」火热进行中，参与比赛赢大疆 Pocket、拍立得！》为唯一主源（正文 213 字符 + 1080×10269 长海报），拆出活动时间轴、双轨奖项与奖品、三步参与（创建小工具 → 授权提审 → 发笔记挂载）、官方 FAQ 8 条与投稿授权边界；官方活动页与 Meoo 官方文档逐条交叉印证，2026-12-15 独立媒体报道证实合作与活动存在；活动强时效（投稿截至 2027-01-10）
tags: [meoo, miaowu, xiaohongshu, mini-tool, contest, awards, activity-guide]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:30:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T12:00:00+08:00"
status: stable
stale_after: "2027-01-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/MV4YLiY8iiPBW5kHhdNepw
    title: 「Meoo 宝藏小工具大赏」火热进行中，参与比赛赢大疆 Pocket、拍立得！（微信公众号「秒悟Meoo」，2026-12-14）
  - id: S2
    resource: https://docs.meoo.com/features/xiaohongshu-mini-tool
    title: 小红书小工具创作与发布 - Meoo 官方文档
  - id: S3
    resource: https://meoogemtool.events.meoo.com/?meoofrom=xhstool_offcial
    title: Meoo 宝藏小工具大赏 - 官方活动落地页
  - id: S4
    resource: https://finance.sina.com.cn/roll/2026-12-15/doc-inkeezzp2082943.shtml
    title: 阿里云Meoo和小红书科技薯合作，支持一键创作并发布「小工具」（新浪财经，2026-12-15）
  - id: S5
    resource: http://news.qq.com/rain/a/20261215A0CAVD00
    title: 阿里云Meoo与小红书科技薯合作 支持一键创作发布小工具（腾讯新闻，2026-12-15）
  - id: S6
    resource: http://www.100ec.cn/detail--6666874.html
    title: 阿里云Meoo联手小红书上线「小工具」创作 一句话生成可交互内容并直发变现（网经社，2026-12-15）
  - id: S7
    resource: https://www.qcc.com/crun/80d83c3f0c2a940428f8e4f333543732.html
    title: 通义云启（杭州）信息技术有限公司 - 企查查
---

# Meoo 宝藏小工具大赏：双轨评奖、三步参与与授权边界

> ⏰ **强时效提示**：本束描述的是 **2027-01-10 截止** 的现行活动，全部规则只对本次「Meoo 宝藏小工具大赏」有效；`stale_after: 2027-01-16`（获奖公布 2027-01-15 之后）。过期后仅作「平台活动如何设计双轨激励」的历史样本。
>
> **规则可信度**：`status: stable`（24 项 P0 核验：✅ 10 / ⚠️ 14 / ❌ 0）。活动存在与主时间区间有 3 家独立媒体（S4–S6）与官方活动页（S3）共同证实；**评审期、奖品、话题标签与 FAQ 条款属于官方单源**（S1 海报 + S3 活动页一致，无第三方覆盖），引用时请注明「官方海报/活动页」。详见 [verification.md](references/verification.md)。
>
> **类型**：活动规则解读 + 参与流程（activity guide）——`concepts/` 给规则、流程与清单，`references/` 给事实出处与核验记录；**不设 `examples/`**：源文只有活动公告与平台 UI 路径，没有命令、配置、代码或实测输入输出（判定见 [knowledge-map.md](references/knowledge-map.md) §3）。
> **主源**：`S1`（公众号「秒悟Meoo」`gh_56db2b150d94`，2026-12-14 16:59 发布，正文 213 字符 / 6 段 / 2 图，核心内容在 1080 × 10269 长海报）。

## 1. 这篇文章回答什么问题

源文是一则活动公告：用 Meoo 做一个小工具（「小红书小工具」），发布并授权提审通过后，在小红书发笔记挂载它，带指定话题并 `@Meoo`，即可参加「Meoo 宝藏小工具大赏」（F-007、F-015–F-018、F-022）。

- **奖怎么评**：宝藏工具奖 Top5 看创意、美学表现与体验完成度；社媒热度奖 Top10 看单篇笔记互动量（点赞 + 收藏 + 评论）（F-011、F-012、F-024）。
- **奖品是什么**：第 1 名大疆 Osmo Pocket 4、第 2–5 名富士拍立得、前 10 名 vorryell 线条小狗充电线（F-013）。
- **什么时候**：投稿即日起至 2027-01-10；评审 01-11—01-13；公布 01-15；公布后 15 个工作日内寄出（F-008–F-010、F-014）。
- **什么算有效**：笔记必须**真实挂载**本人原创且可正常体验的小工具，截图或正文链接不算（F-022）。

## 2. 五段结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 速览 | 这是什么活动、几步、值不值得参加？ | F-001–F-010、F-043–F-049 | [00 概览](concepts/00-overview.md) |
| ② 奖项与奖品 | 两条轨道怎么评、重复投稿怎么算？ | F-011–F-014、F-022–F-026、F-032 | [01 奖项与奖品](concepts/01-awards-and-prizes.md) |
| ③ 三步参与 | 怎么在 Meoo 做小工具、提审、挂到笔记？ | F-015–F-021、F-035–F-042 | [02 三步参与](concepts/02-three-steps.md) |
| ④ 时间与审核 | 怎么倒排？审核状态怎么处置？ | F-008–F-010、F-014、F-027–F-028 | [03 时间与审核](concepts/03-timeline-and-review.md) |
| ⑤ FAQ 与清单 | 有效参赛条件、授权边界与逐项自检 | F-022–F-031、F-051–F-054 | [04 FAQ 与边界](concepts/04-faq-and-boundaries.md)、[05 参赛清单](concepts/05-entry-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5 / M1–M4）、[patterns.md](patterns.md)（模式「双轨活动投稿」）。

## 3. 三句话先记住

1. **活动是双轨的**：质量轨看工具本身，热度轨看单篇笔记互动；同一篇笔记可以同时拿两个奖，但每个奖项对同一工具只给一次机会（F-011、F-012、F-024、F-025）。
2. **有效参赛是「已发布 + 已挂载」**：不是转发、不是截图、不是正文链接；截止前没通过审核就不能参赛（F-022、F-027、F-040）。
3. **投稿即授权二次传播**：保留署名、著作权归作者，但投稿前就要接受（F-029）；源文没给评审权重、评委或获奖概率（F-032）。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 只想快速判断要不要参加 | 本页 → [00 概览](concepts/00-overview.md) | 一页速览 |
| 想冲质量奖 | [01 奖项与奖品](concepts/01-awards-and-prizes.md) → [02 三步参与](concepts/02-three-steps.md) | 奖项口径 + 发布准备表 |
| 想冲热度奖 | [01 奖项与奖品](concepts/01-awards-and-prizes.md) → [04 FAQ 与边界](concepts/04-faq-and-boundaries.md) | 有效参赛五要件 + 反模式 |
| 担心赶不上截止 | [03 时间与审核](concepts/03-timeline-and-review.md) | 审核缓冲倒排清单 |
| 准备投稿前自检 | [05 参赛清单](concepts/05-entry-checklist.md) | 逐项勾选清单 |
| 想复用到其他平台活动 | [patterns.md](patterns.md) → [knowledge-map.md](references/knowledge-map.md) | 可迁移模式与边界 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方文档功能全景 | **上游平台能力**：Meoo 平台能力以它为准 |
| [miaowu-bounty-plaza](../miaowu-bounty-plaza/index.md) | 赏金广场 / 共创类激励 | 相邻激励形态：它讲赏金任务，本束讲双轨评奖活动 |
| [miaowu-miniprogram-publish-guide](../miaowu-miniprogram-publish-guide/index.md) | 微信小程序发布指南 | 相邻发布渠道：本束讲「小红书小工具」发布与挂载 |
| [miaowu-dual-miniprogram](../miaowu-dual-miniprogram/index.md) | 微信 + 支付宝双端小程序 | 相邻发布渠道：本束不涉及双端小程序 |
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 平台教程类内容 | 相邻教程形态：本束是活动规则驱动 |
| [miaowu-xiaohongshu-minitool-guide](../miaowu-xiaohongshu-minitool-guide/index.md) | 小红书小工具创作并发布指南 | 同主题相邻束：它讲「怎么创作并发布」，本束讲「活动规则与参赛合规」 |
| [miaowu-anxun-zhiyan-case](../miaowu-anxun-zhiyan-case/index.md) | 安全巡检案例 | 写法参照：同源「官方公告 + 独立核验」写法 |
| 本束 `miaowu-treasure-tool-awards` | Meoo 宝藏小工具大赏 | 把活动公告拆成规则表、流程卡、时间轴、FAQ 与参赛清单 |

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

- **时效强**：全部规则绑定本次大赏（投稿截止 2027-01-10，公布 2027-01-15）；`stale_after: 2027-01-16`。
- **官方单源条款**：评审期、公布日、奖品、话题标签、重复投稿/同质化规则、授权条款均为官方海报 + 活动页一致，无第三方来源（核验项 5–10、12、15–18 ⚠️）。
- **转发福利为正文单源**：朋友圈 24 小时、30 位抽奖、12-18 截止仅见 `S1` 正文，与评奖无关（F-030、F-031）。
- **源文缺失项**：评审权重/评委/同分规则（F-032）、奖品型号/个税/收货方式（F-052）、违规刷量判定（F-053）、话题页与投稿上限（F-051）、报名表单（F-054）。
- **变现口径非官方公告**：小红书小工具变现与站内付费体系仅见媒体报道（F-047），不构成收益承诺。
- **时态与复核**：`stale_after: 2027-01-16`；复核优先项 4–10、12、15–18（见 [verification.md](references/verification.md)）。
