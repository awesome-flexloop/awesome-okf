---
type: reference
title: references 索引
description: miaowu-online-exhibition-guide 束参考层导航——信源台账与 F/T 清单、知识地图与四元组洞察、22 项 P0 核验与死链记录
tags: [meoo, miaowu, online-exhibition, exhibition, interaction-design, reference-index]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T16:30:00+08:00"
status: draft
stale_after: "2027-06-07"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/wTuHWQN6G7NiTIrU02X86w
    title: 用 Meoo 做一座线上展厅：可看、可听、还可互动！（微信公众号「秒悟Meoo」，2026-12-07）
---

# references/ 索引

本目录回答三类问题：**这条内容从哪来**（台账）、**为什么这样解释**（知识地图）、**能不能信**（核验）。

| 文档 | 回答的问题 | 关键内容 |
|---|---|---|
| [source-ledger.md](source-ledger.md) | 这条内容从哪来？是事实还是推断？ | S1–S13 信源台账、F-001–F-053 编号事实（10 条页面事实 + 43 条源文主张）、T-001–T-012 构造物、8 项放弃核验清单、6 条口径提醒 |
| [knowledge-map.md](knowledge-map.md) | 为什么这样解释？哪些能迁移？ | 三层知识地图、5 条四元组洞察（I1–I5）、4 条脱平台迁移实践（M1–M4）、`examples/` 两问可复现性判定（结论为否）、边界问题 |
| [verification.md](verification.md) | 能不能信？哪些能实测、哪些只是源文说的？ | 22 项 P0 核验（14✅ / 7⚠️ / 1❌）、结论 5 条、复核触发条件；含作品链接实测（南浔 200 / 云上茶席 404 / 湖州三跳 200）与 JS 构件文本命中记录 |

## 使用顺序建议

1. 先读 [verification.md](verification.md) 的「结论」五条与「分布小结」——一分钟知道哪层能信、哪个链接已失联；
2. 需要引用具体说法时，到 [source-ledger.md](source-ledger.md) 查 `F` 编号与状态；
3. 想把「素材职责分层 + 三层导览 + 可拆声部」用到别的主题时，读 [knowledge-map.md](knowledge-map.md) §3 的四条实践与 [../patterns.md](../patterns.md)。

## 事实 / 方法的分界

| 标识 | 出处 | 可信度 | 允许的用法 |
|---|---|---|---|
| `F-001`–`F-010` | 源文页面 | 可机械复核 | 可直接引用为「页面如此呈现」 |
| `F-011`–`F-053` | 源文主张 | 平台方案例文；部分经 `S2`–`S12` 交叉印证 | 引用时注明来源；涉及课堂数字保留「源文自述」限定 |
| `T-001`–`T-012` | 本束推断 | 编者构造，无外部验证 | 当思考工具与模板，不作权威依据 |
| `S2`、`S4`、`S5` | 作品页 / 赛事页 | 一手物证（页面可访问时） | 可引用为「页面现有构件/文本」，不等于完整体验评价 |
| `S7`–`S12` | 政府、非遗名录、出版物、期刊、政府网站 | 独立于平台方 | 可引用为文化背景与教师身份核验，不覆盖课堂细节 |

```{toctree}
:hidden:
:maxdepth: 2

source-ledger
knowledge-map
verification
```
