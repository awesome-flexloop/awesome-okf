---
okf_version: "0.2"
type: bundle
title: "SAG-Wiki 与 SAG2 检索教程"
description: "本地知识库工具 SAG-Wiki 的完整教程：SAG2 无嵌入多跳检索机制（BM25 + Jev 决策 + 两轮扩展）、论文基准与成本证据、桌面/CLI/API/MCP 四形态照做流程；含 4 条源文硬错误勘误"
tags: [sag2, sag-wiki, rag, bm25, multi-hop, knowledge-base, cli, mcp, tutorial]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T17:03:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-11-27T17:05:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: article-source
    resource: /references/article-source.md
  - id: blog
    url: https://mp.weixin.qq.com/s/ehM-VehwK1fD4XaCRaTakw
  - id: arxiv-sag2
    url: https://arxiv.org/abs/2610.22588
  - id: github-sag-wiki
    url: https://github.com/Zleap-AI/SAG-Wiki
  - id: npm
    url: https://www.npmjs.com/package/@zleap-ai/sag
  - id: release
    url: https://github.com/Zleap-AI/SAG-Wiki/releases/latest
  - id: karpathy-gist
    url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---

# SAG-Wiki 与 SAG2 检索教程

> **类型**：产品教程 + 机制解读（含 3 个可照做示例）
> **数据时点**：2026-11-27；桌面端 v0.4.6、npm CLI 0.4.4
> **核验**：20 项 P0 中 15 ✅ / 1 ⚠️ / 4 ❌；4 条硬错误已在正文改为正确值（[verification.md](references/verification.md)）
> **一句话**：SAG2 把 RAG 的成本结构倒过来——建库 0 模型调用、2.36 秒完成 11,656 段；查询时用 BM25 候选 + 决策模型判断 + 两轮词项扩展，把多跳召回做到 86.62%（MuSiQue R@10）。

## 本文概要

博文《再见RAG，AI知识库还得是SAG2》以「五代检索路线」的演进叙事介绍 Zleap AI 的 SAG2 与其开源产品 SAG-Wiki：建库不调模型、不生成向量，只对原文建 SQLite 词项索引；查询时 BM25 粗筛，决策模型 Jev 判断候选是否提供答案链事实，再从命中段落取词继续扩展检索。文章给出三数据集召回、EnterpriseRAG-Bench 规模实验、建库成本与 CLI/API/MCP 的用法。

本知识包在原文基础上做了三件事：把每个数字回到论文表格核对（拦下 4 条硬错误）、把「能力表」翻译成可验收的操作流程、把「RAG 已死」的修辞降级为「多跳检索的一条强基线」。

## ⚠️ 源文勘误提示（读前必看）

| 编号 | 博文说法 | 正确值 | 影响 |
|------|---------|--------|------|
| E-1 | MuSiQue R@5 旧值 80.04% | SAG 为 **80.36%** | 提升幅度 0.64→0.32 个百分点 |
| E-2 | EnterpriseRAG 文档 R@10 81.10% | **81.12%** | 转写截断 |
| E-3 | EnterpriseRAG 建库 8 分 32 秒 | 论文 **652.8 秒**（10 分 52.8 秒，24 核 Linux） | 约差 140 秒，引用请说「11 分钟内」 |
| E-4 | `sag api mcp config` 导出 MCP 配置 | **无此命令**；MCP 为应用内六工具、不开 HTTP | 按此操作会白折腾 |
| E-6 | 比 HippoRAG 2 高 15.55 个百分点 | 是 **R@5** 口径；R@10 为 12.86 | 易被误读为 R@10 领先 |

另有 E-5（51 万 vs 511,959 份）与 E-7（BM25 基线 54.41 vs 54.50 等）属口径差异，详见核验报告。

## 文档结构

### concepts/ — 概念解析

| 文档 | 主题 |
|------|------|
| [00-intro.md](concepts/00-intro.md) | 定位与代际：五代检索路线对照、关键数据、术语速查、阅读路径 |
| [01-mechanism.md](concepts/01-mechanism.md) | 检索机制：词项索引与隐式段落-词项超图、Jev 判断、搜索-判断-扩展循环、消融 |
| [02-evidence.md](concepts/02-evidence.md) | 证据与边界：三数据集召回表、建库成本表、企业规模实验、四个常见误读、可信度评级 |
| [03-product.md](concepts/03-product.md) | 产品形态：四入口架构、形态对照、三层配置、隐私边界、选型清单 |

### examples/ — 实战示例

| 文档 | 主题 |
|------|------|
| [00-desktop-quickstart.md](examples/00-desktop-quickstart.md) | 桌面端 30 分钟：安装建库 → 快速搜索 → 决策模型 → 引用问答 |
| [01-cli-and-agent.md](examples/01-cli-and-agent.md) | CLI 与 Agent：npm 安装、add/check、语义与字面检索、`.sagignore`、三 Agent 接入 |
| [02-linux-web-and-api.md](examples/02-linux-web-and-api.md) | Linux 无桌面：网页服务、HTTP API 三端点、MCP 六工具边界 |

### references/ — 信源登记

| 文档 | 说明 |
|------|------|
| [article-source.md](references/article-source.md) | 博文事实清单 F-001~F-059（双份登记之一） |
| [verification.md](references/verification.md) | P0 核验表与 7 条勘误 |

## 三种读法

1. **只想用起来**：直接进 [examples/00](examples/00-desktop-quickstart.md)，20 分钟能跑通「加文件夹 → 搜到 → 引用回原文」。
2. **要判断值不值得换**：读 [02-evidence.md](concepts/02-evidence.md) 的成本表，重点看「单题 11 万 token」这一行。
3. **要理解原理**：从 [01-mechanism.md](concepts/01-mechanism.md) 的循环图入手，再看消融表理解每个部件的贡献。

## 主题关联

- [RAG_Techniques 项目盘点](../../learning/rag-techniques/index.md)：42 个 notebook 的 RAG 故障对照表——SAG2 恰好对应其中「多跳召回失败」这一类故障的另一条解法
- [qbs-book-to-skill](../../learning/qbs-book-to-skill/index.md)：同为「学习资源 → 可复用能力」的方法论视角
- [free-llm-api-hands-on](../../learning/free-llm-api-hands-on/index.md)：同属「工具接入实操」类知识包，可对照其配置与验收写法

## 已知边界

- **非官方教程**：本包为第三方博文的核验重组，不是 Zleap AI 官方文档；命令以官方 README/CLI 文档为准，界面文案随版本变化。
- **未实机验证**：三个示例的命令逐字取自官方文档，但未在作者机器上完整跑通；标注为「可照做流程」而非「已实测记录」。
- **基准为厂商自报**：论文作者即 SAG-Wiki 开发方，基线数字沿用原 SAG 论文；无第三方独立复现报告。
- **时效**：产品迭代快（桌面 v0.4.6 / CLI 0.4.4），`stale_after` 设为 2027-03-31，过期后请复核版本与命令。
- **API 口径**：HTTP API 端点取自官方设计文档，文档同时含目标形态与实现说明，实际行为以安装版本为准。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```
