---
type: Reference
title: 知识地图：三层拆分、五条洞察、构造物与可复现性判定
description: 本束知识组织的地图——概念层（6 篇）→ 洞察层（5 条四元组）→ 模式层（2 个 L1-draft）；并列 12 条构造物 T 编号、可复现性两问判定（不设 examples/）与读者路径
tags: [meoo, miaowu, remix-video, knowledge-map, insight, pattern]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:30:00+08:00"
status: draft
stale_after: "2027-05-30"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/6nI1_G1sgkxHWz3PoYjtPA
    title: 用 Meoo 二创爆火短视频！（附提示词）（微信公众号「秒悟Meoo」，2026-11-30）
---

# 知识地图

## 1. 三层知识拆分

```
事实层  references/source-ledger.md        F-001–F-047（页面事实 10 + 源文主张 37）
洞察层  insights.md                         I1–I5（四元组：现象/根因/影响/行动/反常识）
模式层  patterns.md                         2 个 L1-draft 模式（参考绑定四件套 / 单变量叠加迭代）
概念层  concepts/                           6 篇教程 + 索引
```

| 概念文档 | 回答的问题 | 主要依据 |
|---|---|---|
| [00-overview.md](../concepts/00-overview.md) | 这篇文章讲了什么、最小可执行路径是什么 | F-011–F-047 |
| [01-two-remix-formats.md](../concepts/01-two-remix-formats.md) | 两种二创范式（动作跟跳/换装 vs 动作模仿/转场）怎么选、术语是什么 | F-014–F-046 |
| [02-reference-binding.md](../concepts/02-reference-binding.md) | 参考图/参考视频/背景图/音频各自负责什么、绑定时要注意什么 | F-015、F-017、F-025、F-033、F-035 |
| [03-prompt-anatomy.md](../concepts/03-prompt-anatomy.md) | 提示词的五段骨架、四防负向清单、分时段脚本怎么写 | F-019–F-020、F-034–F-046 |
| [04-iteration-and-finishing.md](../concepts/04-iteration-and-finishing.md) | 单变量叠加怎么迭代、背景图怎么生、后期怎么收尾 | F-016、F-018、F-021–F-026 |
| [05-boundaries-and-checklist.md](../concepts/05-boundaries-and-checklist.md) | 证据边界、成本与时效、素材授权、落地清单 | F-006、F-009–F-010、F-047、S2–S4 |

## 2. 五条四元组洞察（I1–I5）

> 完整表格见 [insights.md](../insights.md)，与本节同源。

| 编号 | 洞察一句话 | 反常识点 | 证据 |
|---|---|---|---|
| I1 | 参考素材不是附件而是分工：角色图定身份、参考视频定动作与节奏、背景图定空间 | 决定二创成败的不是提示词更像「咒语」，而是每份参考各管一件事 | F-015、F-017、F-025、F-033、F-035 |
| I2 | 二创的返工成本由「一次叠加几个变量」决定：演示本身是单变量叠加（动作 → 背景 → 换装） | 作者嘴上建议「一开始一起传」，手上却是分三步逐层叠加；单变量更好定位问题 | F-015、F-016、F-021、F-023–F-025 |
| I3 | 分时段脚本把生成的不确定性变成可逐项验收的条款 | 最强的不是「保证不崩」，而是把 6 秒拆成 7 段、每段写明「只做什么」与「不做什么」 | F-034–F-045 |
| I4 | 负向清单（四防）是这类提示词的真正专业度所在 | 写得好的不是正面描述「可爱」，而是列出「避免滑步、肢体拉长、身体变形、穿模或多余肢体」 | F-020、F-025、F-036、F-045 |
| I5 | 证据缺口要先说清：成片、成本、素材都没有独立出处或未提供 | 「爆火」「爆款」是标题修辞，全文 0 处成本 / 模型 / 流量数据，参考图与参考视频未附 | F-006、F-009–F-010、F-013、F-028、F-047 |

## 3. 构造物清单（T-001–T-012）

构造物为编者从源文归纳的方法工具（不是源文原句），逐条挂 F 依据。完整描述见 [source-ledger.md](source-ledger.md) §4，正文落在 [concepts/01](../concepts/01-two-remix-formats.md)–[concepts/05](../concepts/05-boundaries-and-checklist.md)。

## 4. 与同组束的分工

| 束 | 主题 | 与本束边界 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 平台功能全景（含 `08-asset-center`） | 只讲平台能力是什么；本束讲“用这些能力做二创的方法与提示词写法” |
| [miaowu-meoo-practice-cases](../miaowu-meoo-practice-cases/index.md) | 实训案例（应用搭建） | 面向上手的应用搭建；本束面向内容运营的素材生成 |
| 本束 `miaowu-remix-video-guide` | 热门短视频二创（参考绑定 + 提示词） | 只覆盖单篇教程文给出的两个范式与 5 段提示词 |

## 5. 可复现性两问判定

| 问题 | 判定 | 依据 |
|---|---|---|
| Q1：是否有读者可照做的安装/配置/代码/调用/实测流程？ | 部分有 | 有 UI 路径（`素材制作`→`图片生成/视频生成→全能参考`）与 5 段提示词；无代码、无 API、无模型名与参数表 |
| Q2：这些流程是否经作者实测、具备可复现性（有版本、有输入输出、有步骤顺序）？ | 否 | 未给模型 / 分辨率 / 版本、参考素材（小 Me 全身图、狼爪舞视频、蘑菇屋素材）与失败统计；提示词含错别字与冲突条款；成片以 GIF / 内嵌视频展示、无抽帧验收记录 |

结论：**不设 `examples/`**（两问任一为否即不设，避免伪示例）。

## 6. 读者路径

1. 只想快速判断能不能用 → [00-overview.md](../concepts/00-overview.md) 的三句话与最小路径；
2. 要动手做一条 → [01](../concepts/01-two-remix-formats.md) 选范式 → [02](../concepts/02-reference-binding.md) 备参考 → [03](../concepts/03-prompt-anatomy.md) 写提示词 → [04](../concepts/04-iteration-and-finishing.md) 迭代与收尾；
3. 要复用或对外引用 → [05](../concepts/05-boundaries-and-checklist.md) 看证据边界与清单，先过 [verification.md](verification.md) §2 的勘误表。
