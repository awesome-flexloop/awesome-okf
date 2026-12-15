---
type: reference
title: references 索引
description: miaowu-ai-support 束参考层导航——信源台账与 F/T 清单、知识地图与四元组洞察、18 项 P0 核验记录
tags: [meoo, miaowu, ai-customer-service, reference-index]
generated:
  by: seven-concepts-cmd
  at: "2026-12-15T17:30:00+08:00"
status: draft
stale_after: "2027-06-02"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/Ou_lshw1j-m59yKsPZKucA
    title: Meoo 上线 AI 智能客服！（微信公众号「秒悟Meoo」，2026-12-02）
---

# references/ 索引

本目录回答三类问题：**这条内容从哪来**（台账）、**为什么这样解释**（知识地图）、**能不能信**（核验）。

| 文档 | 回答的问题 | 关键内容 |
|---|---|---|
| [source-ledger.md](source-ledger.md) | 这条内容从哪来？是事实还是推断？ | S1–S8 信源台账、F-001–F-038 编号事实（8 条页面事实 + 30 条源文主张）、T-001–T-012 构造物、6 项放弃核验清单、4 条口径提醒 |
| [knowledge-map.md](knowledge-map.md) | 为什么这样解释？哪些能迁移？ | 三层知识地图、5 条四元组洞察（I1–I5）、4 条脱平台迁移实践（M1–M4）、`examples/` 两问可复现性判定（结论为否） |
| [verification.md](verification.md) | 能不能信？哪里只能当厂商口径？ | 18 项 P0 核验（可访问性／三要素／双名／三入口／截图能力／工单链路／五类报错与 FAQ 对账／术语分裂／零量化／标注完整性）、结论五条、复核触发条件 |

## 使用顺序建议

1. 先读 [verification.md](verification.md) 的「结论」五条——一分钟知道本束哪层能信、哪层只能当单源；
2. 需要引用具体说法时，到 [source-ledger.md](source-ledger.md) 查 `F` 编号与状态；
3. 想把这套提问方法用到别的平台时，读 [knowledge-map.md](knowledge-map.md) §4 的四条实践。

## 事实 / 方法的分界

| 标识 | 出处 | 可信度 | 允许的用法 |
|---|---|---|---|
| `F-001`–`F-008` | 源文页面 | 可机械复核 | 可直接引用为「公告如此写」 |
| `F-009`–`F-038` | 源文主张 | 厂商单源；部分经 `S2` 交叉印证 | 引用时注明「平台方口径」，并核对 verification.md 的对应项 |
| `T-001`–`T-012` | 本束推断 | 编者判断，无外部验证 | 当思考工具与模板，不作权威依据 |
| `S6`–`S8` | 第三方媒体 | 独立第三方（仅覆盖平台身份） | 可直接引用为平台归属与发布时间的背书 |

```{toctree}
:hidden:
:maxdepth: 2

source-ledger
knowledge-map
verification
```
