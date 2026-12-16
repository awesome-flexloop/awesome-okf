---
okf_version: "0.2"
type: bundle
title: "用 Meoo 做一座线上展厅：三件湖州非遗作品的可看、可听、可互动设计"
description: 以微信公众号「秒悟Meoo」2026-12-07 公开文章《用 Meoo 做一座线上展厅：可看、可听、还可互动！》为唯一事实源，拆出三件湖州非遗题材作品（南浔古镇/云上茶席/湖州三跳）的交互设计与课堂来源：素材职责分工、三层导览（路线/内容/进度）、流程模拟与趣味测试、可拆声部、课赛结合；云上茶席链接取证日 404，课堂数字为单源自述，均显式标注
tags: [meoo, miaowu, online-exhibition, exhibition, interaction-design, intangible-heritage, nanxun, tea-culture, huzhou-santiao, case-study, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T16:30:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T17:00:00+08:00"
status: flagged
stale_after: "2027-06-07"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/wTuHWQN6G7NiTIrU02X86w
    title: 用 Meoo 做一座线上展厅：可看、可听、还可互动！（微信公众号「秒悟Meoo」，2026-12-07）
  - id: S2
    resource: https://u2qlhdm6siyf.meoo.fun/
    title: 南浔古镇水乡文化（在线交互网页，文章所列作品一）
  - id: S3
    resource: https://dypmueabazh9.meoo.info/experience
    title: 云上茶席（文章所列作品二，取证日返回 404）
  - id: S4
    resource: https://u7j35nvqtqkr.meoo.pub/
    title: 湖州三跳（在线交互网页，文章所列作品三）
  - id: S5
    resource: https://newtermcompetition.events.meoo.com/
    title: 全国高校 AI 应用创作大赛 · 获奖名单页
  - id: S6
    resource: https://finance.sina.com.cn/roll/2026-11-17/doc-iniyzhhi5466894.shtml
    title: 阿里云 Meoo 上线高校 AI 应用教学方案，将 AI 课落到应用实践（新浪财经，2026-11-17）
---
# 用 Meoo 做一座线上展厅：三件湖州非遗作品的可看、可听、可互动设计

> ⚠️ **单源与失效链接提示**：本束 `status: flagged`。① 源文是**平台方官方公众号「秒悟Meoo」**的案例式教程文，文末含留言抽奖与咨询引导（F-008、F-051–F-053），有利益相关性；② 三件作品中，**云上茶席的链接在 2026-12-16 返回 404**（核验项 6），其交互细节全部为「源文描述，未能复核」；③ 课堂数字（36 人 / 26 件投稿）与赛后进展（作品集 / 校内展厅 / 博物馆合作）均为**源文单源自述**（核验项 19、20）；④ 全文无 Meoo 价格、模型、耗时、访问量或教学效果数据。
>
> **实测现状**：南浔古镇（200，JS 包命中明信片/长卷/街景/地图）与湖州三跳（200，JS 包命中舞台/乐器/三跳板/抽掉；页面标题为默认占位 `meoo-app-name`）仍可访问；详见 [verification.md](references/verification.md)。
>
> **类型**：案例解读 + 设计迁移判据（analysis / case study）——`concepts/` 给事实、工具与迁移，`references/` 给事实出处与核验记录；**不设 `examples/`**：三件作品无公开源码/素材包、云上茶席已 404，两问可复现性判定为否（见 [knowledge-map.md](references/knowledge-map.md) §4）。
> **主源**：`S1`（公众号「秒悟Meoo」，2026-12-07 13:40 发布，约 1,500 字符 / 28 段 / 14 图）。

## 1. 这篇文章回答什么问题

手上的素材很朴素：照片、文字和几段录音（F-011–F-012）。源文用三件湖州非遗题材作品示范：怎样把它们做成**可以逛、可以听、可以动手体验的网页**（F-013），而不只是一页线上图文：

- **南浔古镇**：沿河街景管路线、宅院互动管内容、明信片与长卷管进度（F-017）；
- **云上茶席**：茶叶分类 + 流程模拟 + 「测测你的本命茶」+ 商品/活动/预约入口，像一个茶文化体验站（F-024–F-030）；
- **湖州三跳**：舞台上看得见的人物与乐器，观众加减声部、「抽掉三跳板」听同一段唱腔的差别（F-033–F-037）。

源文随后交代来源——这是湖州职业技术学院陈冉老师《信息可视化设计》课的作业，并给出课赛结合的建议：**先定学生要练的能力，再找能接住这份作业的比赛**（F-047）。

## 2. 五段结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 这篇讲了什么？值不值得读？ | F-001–F-053 | [00 概览](concepts/00-overview.md) |
| ② 三件作品 | 各做了什么交互？哪些能核？ | F-016–F-038 | [01 三件作品与交互手法](concepts/01-three-works-and-design-moves.md) |
| ③ 工具箱 | 我能借哪几招？ | T-001–T-008、T-011 | [02 交互构件工具箱](concepts/02-interaction-toolkit.md) |
| ④ 课堂 | 课赛结合怎么排？ | F-039–F-050、T-009–T-010 | [03 从课堂到展厅](concepts/03-classroom-to-exhibition.md) |
| ⑤ 迁移 | 落地前逐项检查什么？ | T-012 + 18 项清单 | [04 迁移清单](concepts/04-adoption-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「素材职责分层」）、[references/source-ledger.md](references/source-ledger.md)（S1–S13 · F-001–F-053 · T-001–T-012）。

## 3. 三句话先记住

1. **先给素材派职责，再画页面**：全景交代空间、局部图对照、短视频说明连续动作、录音保留人的声音（F-021）；交互按三层分——路线（场景导航）、内容（分层展开）、进度（收集与终点）（F-017、F-020、F-022）。
2. **「可听」不是配背景音乐**：湖州三跳把表演拆成可开关声部，让观众加减人物、抽掉三跳板，舞台变化与听觉变化一一对上（F-033–F-037）。
3. **课赛结合别倒着来**：先定能力，再找比赛；作业的终点是公开作品、作品集、回流的展厅（F-047–F-050）——但课堂数字是源文自述，引用须保留限定。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得读 | 本页 → [verification.md](references/verification.md) | 一页可信度判断（含死链与单源提示） |
| 想把本地文化素材做成线上展 | [01](concepts/01-three-works-and-design-moves.md) → [02](concepts/02-interaction-toolkit.md) → [04](concepts/04-adoption-checklist.md) | 素材职责表 + 三层导览 + 18 项检查 |
| 只想看「可听」怎么做 | [01 §3 湖州三跳](concepts/01-three-works-and-design-moves.md) → [insights.md](insights.md)（I-2） | 可拆声部设计表（T-005） |
| 是老师，想做课赛结合 | [03 从课堂到展厅](concepts/03-classroom-to-exhibition.md) | 六步流程（T-009）+ 作业规格五要素（T-010） |
| 想复用到其他主题 | [patterns.md](patterns.md) → [knowledge-map.md](references/knowledge-map.md) | 模式「素材职责分层」+ 迁移边界 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | Meoo 官方文档功能全景（网页应用四阶段、发布出链接等） | **上游事实源**：平台能力以它为准（F-032、F-045） |
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 用 Meoo 做知识短片（Vibe 视频）的提示词契约 | 同源 Meoo 教程；它管「视频/提示词」，本束管「展厅交互设计」 |
| [miaowu-software-delivery-case](../miaowu-software-delivery-case/index.md) | 用 Meoo 改造软件交付分工与人月 | 同源案例；它管交付组织，本束管文化展项交互 |
| [miaowu-anxun-zhiyan-case](../miaowu-anxun-zhiyan-case/index.md) | 高铁技师用 Meoo 搭安全巡检闭环 | 同源 Meoo 案例；它管安全巡检的条款与防线，本束管展示类交互 |
| 本束 `miaowu-online-exhibition-guide` | 三件湖州非遗题材线上展厅 | 把「素材职责分层 + 三层交互 + 课赛结合」拆成可核验事实与迁移边界 |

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

- **一个作品链接已失效**：云上茶席 `/experience`、根路径与 `/experience/` 取证日 404（核验项 6）；仅同子域曾获赛三等奖（路由 `/products`，核验项 7）；其交互细节全部「源文描述，未能复核」。
- **课堂数字单源**：36 人 / 26 件 / 线上作品集 / 校内展厅对接 / 博物馆合作均仅见 `S1`（核验项 19、20）。
- **页面标题占位**：湖州三跳 `<title>` 为默认 `meoo-app-name`（核验项 8）。
- **未做端到端交互实测**：南浔与三跳仅做页面可达与 JS 包文本命中，未逐项点击/试听（核验项 9、10）。
- **音源授权未核**：三跳页面 JS 写明音源「CCTV空中剧院《十二月花名赋》实录 · 戴育莲 演唱」，源文未提授权情况（核验项 10）。
- **厂商属性与活动过期**：官方公众号案例文 + 留言抽奖（12 月 14 日已截止）+ 咨询引导（F-052、F-053、核验项 21）。
- **数据缺口**：全文无 Meoo 价格、模型、耗时、访问量、转化率、教学效果数字（核验项 22）。
- **时态与复核**：`stale_after: 2027-06-07`（源文发布后 6 个月）；复核优先项 6、7、11、19、20（见 [verification.md](references/verification.md)）。
