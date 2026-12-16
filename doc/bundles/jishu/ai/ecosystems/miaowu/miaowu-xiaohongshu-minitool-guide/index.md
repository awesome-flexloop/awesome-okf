---
okf_version: "0.2"
type: bundle
title: "秒悟 Meoo 创作并发布「小红书小工具」指南：六步直发链与《捕梦网》规格提示词"
description: 以微信公众号「秒悟Meoo」2026-12-15 教程文《Meoo 支持创作并发布「小红书小工具」》为唯一事实源，拆出六步直发链（创建→授权与信息→真机预览→送审→查状态→更新/笔记挂载）、《捕梦网》七节规格提示词与四阶段验收、小红书小工具运行边界（受限沙箱纯 Web、window.xhs API、AI 内测配额）；操作细节经 Meoo 官方文档与小红书开发者文档交叉核验，「业内首个」与变现口径为阿里云单方口径（flagged）
tags: [meoo, miaowu, xiaohongshu, minitool, publish, generative-art, prompt, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T12:00:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T12:05:00+08:00"
status: flagged
stale_after: "2027-06-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/COfCXhoezrMLlqqAxoWJbA
    title: Meoo 支持创作并发布「小红书小工具」（微信公众号「秒悟Meoo」，2026-12-15）
  - id: S2
    resource: https://docs.meoo.com/features/xiaohongshu-mini-tool
    title: 小红书小工具创作与发布 - Meoo 官方文档
  - id: S3
    resource: https://prnews.techweb.com.cn/qiyenews/archives/425844.html
    title: 阿里云Meoo和小红书科技薯合作，支持一键创作并发布“小工具”（TechWeb，2026-12-15）
  - id: S4
    resource: https://www.163.com/dy/article/LE7I8TIH0511BTOQ.html
    title: 阿里云Meoo和小红书科技薯合作，支持一键创作并发布“小工具”（网易·科技快报网，同稿）
  - id: S5
    resource: https://miniapp-sandbox.xiaohongshu.com/minitool/doc
    title: 小红书小工具开发者文档（运行环境与 JS API）
  - id: S6
    resource: ../miaowu-product-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 产品功能全景指南
---

# 秒悟 Meoo 创作并发布「小红书小工具」指南：六步直发链与《捕梦网》规格提示词

> ⚠️ **厂商口径与单源提示**：本束 `status: flagged`。源文是平台方官方公众号「秒悟Meoo」的教程文（无署名、无广告标注，文末设活动引导，F-010、F-057）。其中「**业内首个**支持小红书小工具『点选直发』」（F-014）与媒体报道中的「**变现功能全量开放**」均为阿里云单方口径，多平台报道是同一新闻稿转载（核验项 7 唯一 ❌、项 11 ⚠️）。请把它们当**口径**而非行业事实；示例提示词《捕梦网》**未实跑**（核验项 16）。
>
> **类型**：操作指南 + 提示词方法解读（guide / method analysis）——`concepts/` 讲六步操作链与提示词规格，`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：源文只有自然语言示例提示词与界面点击步骤，无可独立运行的命令/代码/实测记录，两问可复现性判定均为否（见 [knowledge-map.md](references/knowledge-map.md) §5）。
> **主源**：`S1`（公众号「秒悟Meoo」2026-12-15 11:59 发布，6,794 字符 / 86 段 / 17 图）。
> **交叉核验**：`S2` Meoo 官方文档《小红书小工具创作与发布》印证操作链、发布信息字段、审核五态与更新步骤；`S5` 小红书小工具开发者文档印证运行环境、API 能力与 AI 配额；`S3`/`S4` 同稿媒体印证合作日期与活动期限。
> **口径边界**：源文按钮文案与官方文档不同（如「小红书账号」vs「绑定账号」、「已扫码并完成授权」vs「我已完成授权」），全束保留两套措辞并以实际页面为准（T-005）；源文「界面状态自查表」为截图，正文状态表采信官方文档 `S2`（T-003）；活动截止 **2027-01-10**（取证日未截止，细则以官方通知为准）。

## 1. 这篇文章回答什么问题

源文回答「**怎么在 Meoo 上做一个小工具并发到小红书**」：先讲 Meoo 的主张——不靠对话靠点选，四步（创建——授权——送审——查状态）完成发布（F-014、F-015）；再用《捕梦网》完整提示词演示在 Meoo 创作（F-017–F-047）；随后依次给出授权与核对信息（F-048、F-049）、真机预览（F-050）、送审并发布（F-051、F-052）、更新已发布小工具（F-053）、发布笔记挂载（F-054）、模板区（F-055）与「宝藏小工具大赏」活动（F-016、F-056、F-057）。

## 2. 本束章节结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 文章在讲什么？六步链怎么走？ | F-001–F-017、F-048–F-057；T-001 | [00 概览](concepts/00-overview.md) |
| ② 创作与提示词 | 怎么创建与迭代？《捕梦网》七节写了什么规格？ | F-017–F-047；T-006–T-011 | [01 创作与提示词](concepts/01-create-and-prompt.md) |
| ③ 授权与预览 | 怎么绑定账号？发布信息有哪些硬限制？真机预览查什么？ | F-048–F-050；T-002、T-005 | [02 授权、信息与真机预览](concepts/02-authorize-and-preview.md) |
| ④ 送审与更新 | 审核五态怎么处置？更新已发布小工具走哪几步？ | F-051–F-053；T-003、T-004 | [03 送审、状态与更新](concepts/03-submit-review-and-update.md) |
| ⑤ 挂载与边界 | 笔记怎么挂载？模板区/活动规则？能力边界与证据分层？ | F-014、F-015、F-054–F-057；T-012；`S2`、`S5` | [04 挂载、活动与边界](concepts/04-mount-activity-and-boundaries.md) |
| ⑥ 落地 | 从头到尾怎么走、逐项检查什么？ | T-001–T-012 | [05 上线清单](concepts/05-adoption-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「规格化生成艺术提示词」）、[references/knowledge-map.md](references/knowledge-map.md)（三层知识地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **上线是一串状态关，不是一次生成**。源文六节里四节在讲发布链（F-048–F-054）；官方文档给出审核五态处置表（`S2`，T-003）：驳回先看版本原因再改，改后重新预览再送审；更新要走设置新版本/确认关联/发布新版本（T-004）。
2. **发布信息与宿主边界是硬约束**。名称/简介各 ≤14 字、图标 1:1 ≤5MB、封面 3:4 ≤10MB、类目与权限要匹配（T-002，`S2`）；小工具运行在受限沙箱纯 Web 环境，资源必须入包、能力靠 `window.xhs` API、AI 内测配额每用户每天 100 次（`S5`，T-012）。
3. **长提示词是验收规格**。《捕梦网》把审美写成 45×30 点阵、2,625 约束、Verlet 参数、风场分段、鸟状态机与四阶段验收（F-018–F-046，T-006–T-011）；但它是**示例且未实跑**，别当已实测案例。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得读 | 本页 → [04 挂载、活动与边界](concepts/04-mount-activity-and-boundaries.md) | 一页可信度判断 |
| 想马上做一个小工具 | [01 创作与提示词](concepts/01-create-and-prompt.md) → [05 上线清单](concepts/05-adoption-checklist.md) | 创建流程 + 七段提示词骨架 + 清单 |
| 卡在授权 / 信息 / 审核 | [02 授权、信息与真机预览](concepts/02-authorize-and-preview.md) → [03 送审、状态与更新](concepts/03-submit-review-and-update.md) | 字段表 + 五态处置表 |
| 做完了想挂笔记 / 参赛 | [04 挂载、活动与边界](concepts/04-mount-activity-and-boundaries.md) | 挂载步骤 + 活动条款 + 合规自查 |
| 想复用到其他平台 / 作品 | [patterns.md](patterns.md) → [insights.md](insights.md) | 可迁移模式 + 五条机制洞察 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方文档功能全景 | **上游事实源**：平台能力以它为准 |
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 知识短片（Vibe 视频）分镜契约提示词 | 同属提示词方法，对象是代码动画视频；本束对象是单页生成艺术/小工具，且另含发布链 |
| [miaowu-miniprogram-publish-guide](../miaowu-miniprogram-publish-guide/index.md) | 微信小程序发布指南 | 同属发布指南，但平台与主体不同（微信小程序 vs 小红书小工具） |
| [miaowu-dual-miniprogram](../miaowu-dual-miniprogram/index.md) | 小程序双渠道复刻 | 本束不涉及小程序跨端与四账分账 |
| [miaowu-ai-support](../miaowu-ai-support/index.md) | AI 客服与工单升级 | 本束不涉及上线后求助 |
| [miaowu-software-delivery-case](../miaowu-software-delivery-case/index.md) | 软件交付提效 | 本束不涉及团队交付与人月 |
| 本束 `miaowu-xiaohongshu-minitool-guide` | 小红书小工具创作、发布、更新与挂载全流程 + 规格提示词 | 把「创作并发布小红书小工具」拆成可核验事实、操作链、提示词规格与能力边界 |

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

- **「业内首个」与变现口径不可独立核验**：媒体报道为同一新闻稿转载，无第三方排名/评测（核验项 7 ❌、11 ⚠️）→ `status: flagged`。
- **源文与官方文档存在版本差异**：按钮文案两套（T-005）；源文发布信息只提名称/简介/封面，官方文档另有字数、尺寸、类目、版本、权限要求（核验项 9 ⚠️）；源文状态表为截图，本束采信官方文档五态（核验项 10 ⚠️）。
- **首页模板区为源文单源**：Meoo 官方文档该页未提（核验项 14 ⚠️）。
- **示例提示词未实跑**：无模型版本、种子、成品链接与截图证据（F-011，核验项 16 ⚠️）；不设 `examples/`。
- **宿主能力为快照**：`S5` 的 API 清单、配额与模型下线公告取证于 2026-12-16，会随平台更新变化（核验项 12、13）。
- **活动细则不全**：截止 2027-01-10 尚未过期；评审规则、奖品数量与发奖时间未披露（核验项 15）。
- **利益相关**：平台方官方公众号发布，文末有奖品与「阅读原文」引流（F-010、F-057）。
- **复核优先项**：1、2、7、11（见 [verification.md](references/verification.md)）；`stale_after: 2027-06-15`。
