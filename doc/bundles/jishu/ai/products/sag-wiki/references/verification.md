---
okf_version: "0.2"
type: Reference
title: "SAG2 / SAG-Wiki 核验报告与勘误"
description: "以 arXiv 2610.22588 论文、GitHub 仓库、npm registry 与官方中文文档为权威源，核验 20 项 P0 声明，登记 4 条源文硬错误与 3 条口径差异"
tags: [verification, p0, errata, sag2, benchmark]
generated: { by: "blog-article-to-okf-wiki:R", at: "2026-11-27T16:55:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-11-27T17:02:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: arxiv-sag2
    url: https://arxiv.org/abs/2610.22588
  - id: arxiv-html
    url: https://arxiv.org/html/2610.22588v2
  - id: github-sag-wiki
    url: https://github.com/Zleap-AI/SAG-Wiki
  - id: npm
    url: https://www.npmjs.com/package/@zleap-ai/sag
  - id: release
    url: https://github.com/Zleap-AI/SAG-Wiki/releases/latest
  - id: karpathy-gist
    url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---

# 核验报告

> 核验时点：2026-11-27。权威源优先级：论文 HTML 全文（v2，2026-11-10 修订）> GitHub 仓库文档 > npm registry / release 资产 > 博文。

## P0 核验表（20 项）

| 编号 | 待核验声明 | 博文口径 | 权威源口径 | 结论 |
|------|-----------|---------|-----------|------|
| P0-01 | SAG2 建库不调用 LLM、不做 Embedding | 不调模型 | 摘要「built without an LLM」；Table 4 indexing tokens 0 | ✅ |
| P0-02 | MuSiQue / 2Wiki / HotpotQA Recall@10 | 86.62 / 97.43 / 99.00 | Table 1：86.62 / 97.43 / 99.00 | ✅ |
| P0-03 | MuSiQue Recall@5 对比（SAG 旧值 80.04） | 80.04 → 80.68 | Table 1：SAG 80.36 → SAG2 80.68 | ❌ E-1 |
| P0-04 | 比 HippoRAG 2 高 15.55 个百分点 | 15.55 | R@5：80.68 − 65.13 = 15.55；R@10 仅 +12.86 | ⚠️ E-6 口径 |
| P0-05 | 11,656 段建库 2.36 秒（M4 Pro 64 GB，三次重建中位数） | 2.36 s | Table 4 / Table 12：2.36 s；硬件 M4 Pro 64 GiB | ✅ 次数口径为博文补充 |
| P0-06 | SAG 建库 4.57 小时 / 2,826 万 tokens | 4.57 h / 28.26 M | Table 4：4.57 h / 28.26 M | ✅ |
| P0-07 | 建库耗时差约 7,000 倍 | ~7,000× | 16,452 s ÷ 2.36 s ≈ 6,971× | ✅ |
| P0-08 | EnterpriseRAG-Bench 文档 Recall@10 | 81.10% | 摘要与正文：81.12% | ❌ E-2 |
| P0-09 | EnterpriseRAG-Bench 建库耗时 | 8 分 32 秒 | Table 12：652.8 s = 10 分 52.8 秒；正文「under eleven minutes」 | ❌ E-3 |
| P0-10 | EnterpriseRAG-Bench 文档量 | 51 万份（另处 511,962） | 正文：511,959 documents | ⚠️ E-5 口径 |
| P0-11 | 消融四组数字 | 86.62 / 83.36 / 76.25 / 67.93 | Table 3 完全一致 | ✅ |
| P0-12 | 两轮扩展增益 +18.69、共享证据再 +10.37 | 18.69 / 10.37 | 算术核验一致 | ✅ |
| P0-13 | 持久结构仅一个 SQLite 关键词索引 | 一个 SQLite | 摘要；实现为 SQLite FTS5 | ✅ |
| P0-14 | Jev 为 Diogo Almeida 2026 年 9 月发布的决策模型 | 9 月发布 | 论文引用：TypeSafe AI Blog，2026-09-15，jev-1.14 | ✅（「前 OpenAI 研究员」仅博文单源） |
| P0-15 | Karpathy 2026 年 4 月分享 LLM Wiki | 今年 4 月 | gist 创建时间 2026-04-04 | ✅ |
| P0-16 | 桌面端提供 macOS DMG 与 Windows 安装包 | 两者都有 | release v0.4.6 资产含 macOS arm64/x64 dmg、Windows-x64-setup.exe | ✅ |
| P0-17 | CLI 要求 Node.js 18+，npm 预编译覆盖多平台 | Node 18+ | README：Node 18+；macOS arm64/x64、Windows x64、Linux arm64/x86_64 | ✅ |
| P0-18 | CLI 与桌面共用 `sag.sqlite`、配置和后台服务 | 共用 | CLI 文档「与桌面端共用」节逐条对应 | ✅ |
| P0-19 | 首次建库自动建 `Documents/sag-wiki/clippings` | 有 | folders 文档「网页剪藏目录」节 | ✅ |
| P0-20 | `sag api mcp config` 用于导出 MCP 客户端配置 | 有该命令 | CLI/API/MCP 三份官方文档均无此命令；MCP 为应用内六个只读工具，不开放 HTTP 端口 | ❌ E-4 |

## 勘误（正文已按正确值呈现）

### E-1 MuSiQue Recall@5 旧值 80.04% → 80.36%

- 博文：「我上次写 SAG 时，最难的 MuSiQue 上 Recall@5 是 80.04%，这次是 80.68%」。
- 论文 Table 1：SAG R@5 = **80.36**，SAG2 R@5 = **80.68**。
- 影响：提升幅度从「+0.64」变为「+0.32」个百分点。结论方向不变，但数值不可照抄。

### E-2 EnterpriseRAG-Bench 文档 Recall@10 81.10% → 81.12%

- 摘要、正文、Table 13 均为 **81.12%**。博文 81.10% 属转写截断。

### E-3 EnterpriseRAG-Bench 建库 8 分 32 秒 → 652.8 秒（10 分 52.8 秒）

- 论文 Table 12：EnterpriseRAG 索引构建 **652.8 s**，24 核 Linux，八进程，建库期间覆盖读盘时间。
- 博文 8 分 32 秒（512 s）与论文口径差约 140 秒，疑为不同硬件/不同版本实测。对外引用应以「约 11 分钟内」为准。

### E-4 `sag api mcp config` 无官方对应命令

- 官方《CLI 与 HTTP API 设计》明确「本轮不增加……公开 MCP 服务」，MCP 是**应用内**的六个只读工具（`sag2_search`、`list`、`read`、`grep`、`getTime`、`calculate`），与桌面端同进程，不开放 HTTP 端口。
- 正确认知：MCP 能力随桌面端提供，不需要也不存在通过 CLI 导出 MCP 配置的步骤；对外集成走 HTTP API + API Key。

### E-5 「51 万份」与 511,962 / 511,959 的口径差

- 博文一处写「51 万份」、另一处写「511,962 份」；论文正文与 Table 14 为 **511,959** 份。
- 属四舍五入与来源版本差异，不影响结论；本知识包统一用 511,959。

### E-6 「高 15.55 个百分点」是 Recall@5 口径

- 15.55 = SAG2 R@5（80.68）− HippoRAG 2 R@5（65.13）。
- 若读者按同一张表理解为 Recall@10，则实际领先为 86.62 − 73.76 = **12.86** 个百分点。正文已显式标注口径。

### E-7 BM25 基线三项数字与论文 Table 1 略有差异

- 博文：54.41 / 71.50 / 86.90；论文 Table 1：**54.50 / 71.58 / 86.95**。
- 差 0.05~0.09 个百分点，疑取自原 SAG 论文或旧版运行结果；正文采用论文值。

## 未能核实项（不阻断发布）

| 项 | 处理 |
|----|------|
| 「前 OpenAI 研究员 Diogo Almeida」 | 论文仅记作者与 TypeSafe AI 归属；正文写「TypeSafe AI 的 Diogo Almeida」，并注明博文称其曾任 OpenAI 研究员 |
| 数据库文件 25.87 MiB | 论文未列；标注「博文单源」 |
| 每百万字 200 毫秒 | README 自述指标，属文字索引不含转换/OCR；标注厂商自述 |
| 「MS-GraphRAG 未跑完全量」 | 论文只说明图谱类方案需数小时至数十小时建库；「未跑完」为博文表述，正文降级为「建库成本高」 |

## 双份 F 编号一致性

- 本表与 [article-source.md](article-source.md)、spec `.trae/specs/sag-wiki-okf-wiki/facts.md` 三处编号集合一致：F-001 ~ F-059 连续，无跳号。
