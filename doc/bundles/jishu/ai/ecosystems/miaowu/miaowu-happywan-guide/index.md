---
okf_version: "0.2"
type: bundle
title: "秒悟 Meoo 接入 HappyWan 视频模型：双入口速查、五档模型看板与单源公告核验"
description: "以微信公众号「秒悟Meoo」2026-12-08 公告文《HappyWan 全球首发接入 Meoo，一次生成一个故事！》为唯一事实源，拆出三段结构：公告说了什么（双入口、45 秒 / 70 参考 / 多语言 / 精准编辑）、截图里能看到什么（五档视频模型与档位标签、1080P/9:16/27 秒默认参数、应用内对话改造示例）、哪些说法能信（更新日志印证能力、模型页与定价页未同步、活动 2026-12-14 已过期）；所有量化能力为平台方单源口径，status: flagged"
tags: [meoo, miaowu, happywan, video-generation, model-launch, announcement, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T12:30:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T12:45:00+08:00"
status: flagged
stale_after: "2027-06-08"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/campQ_Dg374pUvJKRc6JdA
    title: HappyWan 全球首发接入 Meoo，一次生成一个故事！（微信公众号「秒悟Meoo」，2026-12-08）
  - id: S2
    resource: https://docs.meoo.com/changelog
    title: 秒悟更新日志 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S4
    resource: https://docs.meoo.com/features/asset-center
    title: Meoo 素材中心 - Meoo 官方文档
  - id: S5
    resource: https://docs.meoo.com/pricing
    title: 订阅套餐&积分说明 - Meoo 官方文档
  - id: S6
    resource: ../miaowu-product-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 产品功能全景指南
  - id: S7
    resource: ../miaowu-vibe-video-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 知识短片（Vibe 视频）制作指南
---

# 秒悟 Meoo 接入 HappyWan 视频模型：双入口速查、五档模型看板与单源公告核验

> ⚠️ **厂商公告与单源数据提示**：本束 `status: flagged`。源文是平台方官方公众号「秒悟Meoo」发布的产品公告（文末带转发/投稿活动，F-007、F-012）。核心量化能力——「最长 45 秒」「最多 70 个参考素材」「全球首发」——均为**平台方单源口径**：官方更新日志可印证 45 秒与「时段与画面级精准编辑」等能力，但「70 个参考素材」「全球首发」仅见源文，无第三方评测或样片可复核（核验项 9、11 ❌）；官方模型页与定价页在取证日（2026-12-16）**尚未收录 HappyWan**（核验项 7、8 ⚠️）。
>
> **类型**：公告解读 + 入口速查（announcement analysis / usage guide）——`concepts/` 给公告事实、入口步骤、截图信息与边界清单，`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：源文只给入口描述与截图，没有可独立运行的命令、代码或实跑记录，两问可复现性判定均为否（见 [knowledge-map.md](references/knowledge-map.md) §5）。
> **主源**：`S1`（公众号「秒悟Meoo」`gh_56db2b150d94`，2026-12-08 18:29 发布，文本层约 427 字符 / 15 个文本行 / 4 图）。
> **口径边界**：官方更新日志（`S2`）印证「HappyWan / HappyWan-Prime 两条模型」「45 秒一次性直出」「时段与画面级精准编辑」「数十种语言和方言」及两条使用路径；官方模型页（`S3`）与定价页（`S5`）取证日未出现 HappyWan，价格与积分倍率**无官方数字**；截图中只有「较贵 / 超贵」档位标签（F-009）。

## 1. 这篇公告回答什么问题

公告只有三件事（F-006）：

- **上新**：HappyWan 接入 Meoo，应用创作与素材制作都能用（F-014）；
- **能力**：单次最长 45 秒视频、最多 70 个参考素材、多语言、精准编辑（F-015–F-018）；
- **怎么体验**：两条入口（F-019–F-020），另附转发/投稿抽奖（F-021–F-023）。

它没有回答：价格/积分、HappyWan 与 HappyWan Prime 的区别、真实样片与失败率（F-013、F-026）。**本条最值得记住的是「公告身份」**：它是厂商发布口径，能用于「去哪找、怎么开」，不能用于「效果有多好、值多少钱」。

## 2. 三篇概念的结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 公告速览 | 公告说了什么？来源与时点是什么？ | F-001–F-013 | [00 一页概览](concepts/00-overview.md) |
| ② 能力与模型 | 宣称哪些能力？截图里能看到什么模型？ | F-009–F-010、F-014–F-019；T-002–T-003；`S2`–`S5` | [01 能力与模型看板](concepts/01-capabilities-and-models.md) |
| ③ 双入口怎么走 | 两条入口分别怎么操作？参数怎么设？ | F-009–F-011、F-019–F-020；T-005、T-009 | [02 两条入口与操作](concepts/02-how-to-use.md) |
| ④ 可信度与边界 | 哪些已印证、哪些单源、哪些缺失？ | F-012–F-013、F-025–F-027；T-004、T-006 | [03 可信度与边界](concepts/03-claims-and-boundaries.md) |
| ⑤ 采用清单 | 试用前该确认什么？能引用到哪一层？ | T-001–T-010 | [04 采用清单](concepts/04-adoption-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「发布公告三验」）、[references/knowledge-map.md](references/knowledge-map.md)（三层知识地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **更新日志是最快的印证面，但产品页会滞后**：`S2` 更新日志在 2026/12/8 当天记录了 HappyWan 与 HappyWan-Prime 及两条使用路径（核验项 5、6 ✅）；`S3` 模型页仍只列 Wan 3.0 Video / Prime 与 HappyHorse 1.1，`S5` 定价页没有 HappyWan 计费行（核验项 7、8 ⚠️）。
2. **有效信息一半在截图里**：文字层只有 427 字符，但 UI 截图给出了 5 个视频模型选项与「较贵 / 超贵」档位，以及 `1080P / 9:16 / 27秒` 默认设置（F-008–F-010）；对话截图给出了「在应用构建环节直说用 HappyWan」的示例（F-011）。
3. **单源数字不当基准**：「45 秒」在公告与更新日志口径一致，但仍是厂商方口径；「70 个参考素材」「全球首发」仅源文有（核验项 9、11 ❌）；活动截止 2026-12-14，取证日 2026-12-16 已过期（核验项 17）。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得试 | 本页 → [03 可信度与边界](concepts/03-claims-and-boundaries.md) | 一页可信度判断 |
| 想马上试一下 | [01 能力与模型看板](concepts/01-capabilities-and-models.md) → [02 两条入口与操作](concepts/02-how-to-use.md) | 双入口步骤 + 模型选择表 |
| 要给团队写选型说明 | [03 可信度与边界](concepts/03-claims-and-boundaries.md) → [verification.md](references/verification.md) | 可引用/待实测分层表 |
| 要写自己的公告/教程 | [patterns.md](patterns.md) → [insights.md](insights.md) | 可迁移模式与五条洞察 |
| 准备试用并记录 | [04 采用清单](concepts/04-adoption-checklist.md) | 10 项采用清单 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方文档功能全景 | **上游事实源**：平台功能口径以它为准；本束补「HappyWan 公告」这一增量事件 |
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 用代码动画做知识短片与片头片尾 | 同属视频创作：它讲「网页应用 + 提示词契约」，本束讲「素材制作/应用构建里选 HappyWan 视频模型」 |
| [miaowu-software-delivery-case](../miaowu-software-delivery-case/index.md) | 用 Meoo 改造交付分工 | 不重叠：本束只讲视频模型上线与入口 |
| [miaowu-anxun-zhiyan-case](../miaowu-anxun-zhiyan-case/index.md) | 安全巡检闭环案例 | 不重叠：不涉及业务系统与法规 |
| 本束 `miaowu-happywan-guide` | HappyWan 接入 Meoo 的公告解读与双入口速查 | 把「发布公告」拆成可核验事实、截图证据与使用边界 |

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

- **核心量化能力为厂商单源**：「最长 45 秒」「最多 70 个参考素材」「复杂动作/打斗/真实感」「全球首发」均无第三方评测或可复核样片（核验项 9–11、14）→ `status: flagged`。
- **产品页滞后**：取证日 2026-12-16，`S3` 模型页与 `S5` 定价页均未出现 HappyWan / HappyWan-Prime（核验项 7、8 ⚠️）；「HappyWan Prime = 高速版、能力与标准版对齐」来自 `S2` 更新日志，截图中只能看到其「超贵」档位标签。
- **价格与积分不透明**：全文与官方定价页均无 HappyWan 积分扣减行；截图仅显示「较贵 / 超贵」（F-009、F-013）。
- **无样片与实测**：源文未给演示视频链接、生成耗时、成功率或对比数据（F-013）。
- **活动已过期**：转发/投稿抽奖截止 2026-12-14；取证日 2026-12-16 已过期（F-012、F-024）。
- **截图示例项目未具名**：对话截图中的「一隅咖啡」预览与项目文件只出现在截图中（F-011），无法复核原始项目与提示词。
- **利益相关**：平台方官方公众号发布，文末带转发投稿活动引流（F-007、F-012）。
- **复核触发**：`S3` 模型页收录 HappyWan 参数、`S5` 定价页补 HappyWan 积分行、官方发布样片或第三方评测时，重跑核验项 7–11、14、16、18；`stale_after: 2027-06-08`（源文发布后 6 个月）。
