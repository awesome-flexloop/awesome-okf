---
type: reference
title: references 索引
description: miaowu-anxun-zhiyan-case 束参考层导航——信源台账与 F/T 清单、知识地图与四元组洞察、22 项 P0 核验与勘误记录
tags: [meoo, miaowu, safety-inspection, miniprogram, hazard, reference-index]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:30:00+08:00"
status: draft
stale_after: "2027-06-09"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/BiyfsvbK7fcQ0tTEyKzBHA
    title: 告别「群聊式」问题反馈：高铁技师用 Meoo 搭建「智能工单」！（微信公众号「秒悟Meoo」，2026-12-09）
---

# references/ 索引

本目录回答三类问题：**这条内容从哪来**（台账）、**为什么这样解释**（知识地图）、**能不能信**（核验）。

| 文档 | 回答的问题 | 关键内容 |
|---|---|---|
| [source-ledger.md](source-ledger.md) | 这条内容从哪来？是事实还是推断？ | S1–S15 信源台账、F-001–F-061 编号事实（10 条页面事实 + 51 条源文主张）、T-001–T-010 构造物、7 项放弃核验清单、5 条口径提醒 |
| [knowledge-map.md](knowledge-map.md) | 为什么这样解释？哪些能迁移？ | 三层知识地图、5 条四元组洞察（I1–I5）、4 条脱平台迁移实践（M1–M4）、`examples/` 两问可复现性判定（结论为否） |
| [verification.md](verification.md) | 能不能信？哪层是官方口径、哪层是厂商自述？ | 22 项 P0 核验（可访问性／三要素／体量结构／F 忠实度／施工背景与主体／法规标准与条款位置／平台能力／核心成效数字／示例置信度／防线做法／厂商属性／披露完整度）、勘误两条、结论五条、复核触发条件 |

## 使用顺序建议

1. 先读 [verification.md](verification.md) 的「结论」五条与「勘误」——一分钟知道本束哪层能信、哪层只能当单源、哪条引用写错了；
2. 需要引用具体说法时，到 [source-ledger.md](source-ledger.md) 查 `F` 编号与状态；
3. 想把这套「条款锚定 + 人工防线 + 闭环台账」用到别的现场/行业时，读 [knowledge-map.md](knowledge-map.md) §3 的四条实践与 [../patterns.md](../patterns.md)。

## 事实 / 方法的分界

| 标识 | 出处 | 可信度 | 允许的用法 |
|---|---|---|---|
| `F-001`–`F-010` | 源文页面 | 可机械复核 | 可直接引用为「页面如此呈现」 |
| `F-011`–`F-061` | 源文主张 | 厂商/使用者自述；部分经 `S2`–`S12` 交叉印证 | 引用时注明「厂商自述」，并核对 verification.md 对应项 |
| `T-001`–`T-010` | 本束推断 | 编者构造，无外部验证 | 当思考工具与模板，不作权威依据 |
| `S4`–`S12`、`S15` | 政府/标准/企业档案/第三方条文页 | 独立于平台方 | 可直接引用为背景、标准与条文位置核验，不覆盖案例数字 |

```{toctree}
:hidden:
:maxdepth: 2

source-ledger
knowledge-map
verification
```
