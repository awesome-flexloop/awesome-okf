---
okf_version: "0.2"
type: reference
title: "references/ 索引"
description: "信源台账（10 个信源、F-001–F-063）、20 项 P0 核验与 V 门四视角、U-1–U-8 未披露与待核验项"
tags: [molab, marimo, references, source-ledger, verification]
---

# references/ 索引

| 文档 | 内容 |
|---|---|
| [source-ledger.md](source-ledger.md) | 10 个信源（S1–S10）+ F-001–F-063 编号事实，逐条标注来源、类型（vendor/third-party/derived）与采集时点 |
| [verification.md](verification.md) | P0-01–P0-20 核验项 + V 门四视角（魔鬼代言人/新人/老板/未来）意见 |
| [open-questions.md](open-questions.md) | U-1–U-8 官方未披露或抓取时点无法确认的问题 |

## 采集方式说明

- 微信短帖（S1）：WebFetch 返回空；改用 PowerShell `Invoke-WebRequest` + 浏览器 UA 取 HTML，从 `content_noencode` 提取正文（短帖为图文类型，正文仅一段）。标题、账号、发布时间取自页面脚本字段（`og:title`、`nickname`、`create_time`）。
- 官方页面（S2–S10）：WebFetch 直取 markdown 化正文；NVIDIA 产品页与 marimo 页面为公开页面。
- 所有采集在 2026-12-20 完成；各源自身的 `last_modified` 标注在 source-ledger 中。

```{toctree}
:hidden:
:maxdepth: 2

source-ledger
verification
open-questions
```
