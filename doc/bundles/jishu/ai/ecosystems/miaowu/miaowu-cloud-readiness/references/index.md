---
type: reference
title: references 索引
description: miaowu-cloud-readiness 束参考层导航——信源台账与 F/T 清单、知识地图与四元组洞察、16 项 P0 核验记录
tags: [meoo, miaowu, cloud-services, launch-readiness, reference-index]
generated:
  by: seven-concepts-cmd
  at: "2026-12-15T00:00:00+08:00"
status: draft
stale_after: "2027-05-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/k6qreqXSJeun0S-ChR4JFg
    title: 应用能放心给别人用吗？上线前自测这 3 条！（微信公众号「秒悟Meoo」，2026-11-16）
---

# references/ 索引

本目录回答三类问题：**这条内容从哪来**（台账）、**为什么这样解释**（知识地图）、**能不能信**（核验）。

| 文档 | 回答的问题 | 关键内容 |
|---|---|---|
| [source-ledger.md](source-ledger.md) | 这条内容从哪来？是事实还是方法？ | S1–S6 信源台账、F-001–F-048 编号事实（7 条页面事实 + 41 条作者主张）、T-001–T-024 构造物、单源声明、8 项放弃核验清单、口径提醒 |
| [knowledge-map.md](knowledge-map.md) | 为什么这样解释？哪些能迁移？ | 三层知识地图（事实/机制/迁移）、6 条四元组洞察（I1–I6）、4 条可迁移实践（M1–M4）、`examples/` 两问可复现性判定 |
| [verification.md](verification.md) | 能不能信？哪里只能当厂商口径？ | 16 项 P0 核验（可访问性 / 三要素 / 逐条双读 / 时态 / OWASP 独立背书 / 平台能力可核验性 / 口径一致性 / 零量化确认 / 标注完整性 / 迁移边界）、结论、复核触发条件 |

## 使用顺序建议

1. 先读 [verification.md](verification.md) 的「结论」五条 —— 一分钟知道本束的可信度档位；
2. 需要引用具体说法时，到 [source-ledger.md](source-ledger.md) 查 `F` 编号与状态；
3. 想把方法迁移到别的平台时，读 [knowledge-map.md](knowledge-map.md) §4 的四条实践与「需自行验证」列。

## 事实 / 方法的分界

| 标识 | 出处 | 可信度 | 允许的用法 |
|---|---|---|---|
| `F-001`–`F-048` | 源文 | 页面事实可核；作者主张单源 | 引用时注明「平台方口径」 |
| `T-001`–`T-024` | 本束推断 | 编者判断，无外部验证 | 当思考工具，不作权威依据 |
| `S4`–`S6` | OWASP | 独立第三方 | 可直接引用为通用判据 |

```{toctree}
:hidden:
:maxdepth: 2

source-ledger
knowledge-map
verification
```
