---
okf_version: "0.2"
type: Reference
title: "未披露与待核验项（U-1–U-8）"
description: "官方页面未披露或抓取时点无法确认的问题：GPU 排队/配额、免费期限、持久化缓存具体限额、内置 AI 模型清单、地域名单更新频率、删除机制、隐私条款、实测性能"
tags: [molab, marimo, open-questions, unknown]
---

# 未披露与待核验项（U-1–U-8）

> 以下问题在本次抓取的公开页面中**没有明确答案**，或只给出「由平台裁量」的表述。不得用推测填补；如需使用，请以实际界面/官方最新页面为准。

| 编号 | 问题 | 已知信息 | 未知/待核 |
|---|---|---|---|
| U-1 | GPU 的排队、并发与单账号配额是多少？ | 仅知可挂载 RTX Pro 6000 Blackwell；docs 称 select users / case-by-case（F-012、F-018） | 是否有等待队列、每账号可同时挂几块、是否限时回收 |
| U-2 | 「public preview 免费」持续到什么时候？ | 2026-06-01 公告称 public preview 期间免费、usage reasonable（F-016） | 结束时间、结束后是否收费、收费标准 |
| U-3 | `mo.persistent_cache` 的具体限额？ | 存储政策称受 molab 裁量限额（大小、持久时长等可能变化）（F-047、F-053） | 具体容量、TTL、清理策略 |
| U-4 | 内置 AI 当前实际使用哪些模型？ | 公告称 W&B Inference / Kimi-K2.6；对照页称 CoreWeave Serverless Inference（F-032、F-033） | 当前模型清单、速率限制、是否记录 prompt |
| U-5 | 地域限制名单多久更新一次？ | 抓取时（2026-12-04 更新）名单含 China/Hong Kong/Macau（F-057） | 后续增删、判定依据（IP/账号归属/支付方式） |
| U-6 | 被封禁后数据是否可导出？ | 14 天内可申诉，逾期账号与数据永久删除（F-058） | 申诉期间能否导出数据、申诉成功率 |
| U-7 | 隐私与数据使用条款细节？ | 2026-08-26 公告提到将更深入思考 secret 管理、隐私与 notebook 可发现性（S7） | notebook 内容是否用于训练、日志保留多久、公开 notebook 的索引策略 |
| U-8 | 实际性能与稳定性如何？ | 官方称几秒启动、预装常用包（F-019、F-021） | 真实 GPU 性能、网络带宽、长会话稳定性（本束未实测） |

## 处理原则

- 上述问题在正文中**不填补**；涉及决策时以官方最新页面或实际界面为准；
- 若未来实测，应把答案回填到对应 F 编号并更新 [verification.md](verification.md) 的 P0 表；
- 与 [source-ledger.md](source-ledger.md) 第 3 节「冲突与裁决记录」配合阅读。
