---
type: concept
title: concepts 索引
description: miaowu-cloud-readiness 束概念导航——束概览、三问定后端、六类云能力、三个坑、运行时三段分离、共享实例与双环境、上线前 24 条自测清单、边界与口径
tags: [meoo, miaowu, cloud-services, launch-readiness, tutorial-map]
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

# concepts/ 索引

本目录把「上线前自测」拆成 8 篇。01–05 按源文顺序展开判断，06 是汇总清单，00 与 07 是导航与边界。

## 文档列表

| 文档 | 说明 |
|---|---|
| [00-overview.md](00-overview.md) | 束概览与阅读地图：六层结构来源、三类标注读法、三种读者路径、读完不该得到的三个结论 |
| [01-three-questions.md](01-three-questions.md) | 三问定后端：三问原文、操作化判据、三种常见误判、最小起手组合、「先别急着加」清单 |
| [02-six-capabilities.md](02-six-capabilities.md) | 六类云能力：原表对照、三条反查路径（需求句 / 失败现象 / 角色）、与通用 BaaS 分层的同形不对等 |
| [03-three-pitfalls.md](03-three-pitfalls.md) | 三个坑：登录≠安全（OWASP 独立背书）、密钥不进前端、保存≠刷新；每条给自查动作与反例 |
| [04-runtime-topology.md](04-runtime-topology.md) | 运行时三段分离：工位/店面/仓库类比、链路判定规则、三跳自查图、定时任务独立判定、关掉本地验收五项 |
| [05-sharing-and-envs.md](05-sharing-and-envs.md) | 共享实例与双环境：收益与放大效应、角色矩阵、影响面清单模板、双环境解决/不解决什么、发布前三查、变更风险分级 |
| [06-launch-checklist.md](06-launch-checklist.md) | 上线前自测清单 24 条：数据 4 / 权限 5 / 密钥 4 / 实时 3 / 运行 5 / 变更 3，附放行规则与记录模板 |
| [07-boundaries.md](07-boundaries.md) | 边界与口径：五条可信度边界、三条易误读原话、本束能答与不能答的问题、时效与失效条件 |

## 阅读建议

- 按顺序读：01 → 02 → 03 → 04，再做 06 的整体收尾；
- 只想知道「要不要开云服务」：01 + 02；
- 已有登录页要交付：03 + 06；
- 要接第二个入口：04 + 05 + 06；
- 想先判断可信度：07 + [verification.md](../references/verification.md)。

> **叙述纪律**：正文中 `F-xxx` 指源文编号事实（[source-ledger.md](../references/source-ledger.md)），`T-xxx` 指本束新增的构造物（判据、清单、模板、分级），一律标「编者推断」。两者不得混用；平台能力表述一律带 `single-source/flagged` 意识。

```{toctree}
:hidden:
:maxdepth: 2

00-overview
01-three-questions
02-six-capabilities
03-three-pitfalls
04-runtime-topology
05-sharing-and-envs
06-launch-checklist
07-boundaries
```
