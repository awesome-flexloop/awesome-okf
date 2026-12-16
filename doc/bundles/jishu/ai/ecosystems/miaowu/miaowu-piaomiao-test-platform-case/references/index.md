---
type: category
title: "参考与溯源：信源台账、P0 核验与知识地图"
description: "本束参考文档索引——source-ledger 记录 S1–S6 与 F-001–F-043/T-001–T-010；verification 记录 18 项 P0 核验（5 ✅ / 12 ⚠️ / 1 ❌）；knowledge-map 给出事实层/机制层/迁移层与可复现性判定"
tags: [miaowu, meoo, service-order, references-index]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T16:30:00+08:00"
status: flagged
stale_after: "2027-06-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/ndGdP50SuP_qzzf0OEB_Og
    title: 从客户下单到测试交付，用 Meoo 实现全流程线上化！（微信公众号「秒悟Meoo」，2026-12-16 15:40）
---

# 参考与溯源

| 文档 | 内容 | 何时看 |
|---|---|---|
| [source-ledger.md](source-ledger.md) | 信源 S1–S6；编号事实 F-001–F-043（10 条页面事实 + 33 条源文主张）；构造物 T-001–T-010；旁证补充事实 | 需要引用编号或核对来源时 |
| [verification.md](verification.md) | 18 项 P0 核验逐项证据与评级（5 ✅ / 12 ⚠️ / 1 ❌）；失败清单 `not-collected` | 需要判断某条声明可信度时 |
| [knowledge-map.md](knowledge-map.md) | 事实层 / 机制层（I1–I5 假设）/ 迁移层（M1–M4）；为何不设 `examples/` | 需要把洞见搬到别的场景时 |

```{toctree}
:maxdepth: 1

source-ledger
verification
knowledge-map
```
