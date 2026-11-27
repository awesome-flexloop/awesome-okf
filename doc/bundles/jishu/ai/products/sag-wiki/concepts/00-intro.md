---
okf_version: "0.2"
type: Concept
title: "SAG2 与 SAG-Wiki：定位、代际与关键数据"
description: "从 RAG→GraphRAG→LLM Wiki→SAG→SAG2 的五代检索路线看 SAG2 的取舍：把成本从建库挪到查询，用 BM25 词项索引加决策模型换多跳召回"
tags: [sag2, rag, graphrag, llm-wiki, retrieval, positioning]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T16:57:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-11-27T17:02:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: article-source
    resource: /references/article-source.md
  - id: verification
    resource: /references/verification.md
  - id: arxiv-sag2
    url: https://arxiv.org/abs/2610.22588
  - id: github-sag-wiki
    url: https://github.com/Zleap-AI/SAG-Wiki
---

# SAG2 与 SAG-Wiki：定位、代际与关键数据

## 一句话定位

SAG2 是 Zleap AI 提出的**无嵌入（embedding-free）多跳检索方法**：持久结构只有一个 SQLite 关键词索引，建库不调任何模型；查询时用 BM25 找候选，再用决策模型 Jev 判断「这段是否提供答案链上的一环」，并从已命中段落里取词继续扩展检索（F-013、F-042）。SAG-Wiki 是它的开源桌面/CLI 产品形态（F-026、F-027）。

## 检索路线五代对照

博文按「入库成本 → 检索准确度」的演进线索梳理了五条路线（F-001~F-012），这张表是理解 SAG2 取舍的最短路径：

| 代际 | 代表 | 建库做什么 | 多跳怎么解决 | 主要代价 |
|------|------|-----------|-------------|---------|
| 向量 RAG | FastGPT / Dify 类平台 | 切片 + Embedding 入库 | 单轮相似度召回，复杂问题靠重排或 Agent 扩展 | 同义改写强，但线索断在第一跳 |
| 混合检索 | 全文 + 向量 + 重排 | 两套索引 | 仍以单轮召回为主 | 工程复杂度上升 |
| 图谱增强 | GraphRAG / LightRAG / HippoRAG 2 | LLM 抽实体关系建图 | 沿图多跳 | 建库数小时级、持续烧 token，新文件可能重算 |
| LLM 编译 Wiki | Karpathy LLM Wiki 思路 | LLM 逐篇读、写 wiki 页面 | 读已编译页面与链接 | 逐篇读写耗时耗 token，原文改动要重写页面 |
| **SAG2** | SAG-Wiki | **只建词项索引，0 次模型调用** | **BM25 候选 + 决策模型判断 + 词项扩展两轮** | 查询时调决策模型（按问题量计费） |

> 博文的归纳是：前面几条路线都在「入库时多花钱、多调模型」上做加法（F-011）；SAG2 反过来，把模型成本全部挪到查询阶段（F-046）。

## 关键数据（论文口径）

| 指标 | 数值 | 说明 |
|------|------|------|
| MuSiQue Recall@10 | **86.62%** | 1,000 题子集，对比系统最高（F-028） |
| 2WikiMultiHopQA Recall@10 | **97.43%** | 同上 |
| HotpotQA Recall@10 | **99.00%** | 同上 |
| MuSiQue 建库（11,656 段） | **2.36 秒** | M4 Pro / 64 GB，八进程，0 token（F-015、F-016） |
| 对比 SAG 建库 | 4.57 小时 / 2,826 万 tokens | 约 7,000 倍差距（F-015、F-017） |
| EnterpriseRAG-Bench 文档 Recall@10 | **81.12%** | 511,959 份合成企业文档（F-048，勘误 E-2） |
| EnterpriseRAG-Bench 建库 | 652.8 秒（10 分 52.8 秒） | 24 核 Linux（勘误 E-3） |
| MuSiQue 建库 + 1,000 题检索成本 | **$4.33** | 对比 SAG $14.85（F-048 关联 Table 4） |

> 这些是**检索召回**指标，不是回答正确率（F-049）。SAG-Wiki 的问答质量还取决于你配置的回答模型与引用链路。

## SAG-Wiki 是什么

| 维度 | 事实 |
|------|------|
| 形态 | Tauri + Rust + Svelte 桌面端；独立 Rust CLI；Claude Code / Codex / OpenCode Skill（F-026、F-053） |
| 许可 | MIT（仓库 README badge） |
| 建库对象 | 本地文件夹里的文档、笔记、代码；PDF/Office/EPUB 内置转换（F-027） |
| 索引位置 | 本机 SQLite（`sag.sqlite`），原文件不复制不移动（F-036、F-056） |
| 模型依赖 | 索引与快速搜索 0 依赖；深入检索需决策模型；问答需回答模型（F-038） |
| 典型差异 | 不生成 wiki 摘要页，直接检索原文并保留段落位置，答案可跳回引用（F-029） |
| 当前版本 | 桌面端 v0.4.6（2026-11-24）；npm CLI 0.4.4（核验时点） |

## 谁适合读这个知识包

1. **想给本地资料建可追溯问答的人**：按 [examples/00-desktop-quickstart.md](../examples/00-desktop-quickstart.md) 走一遍桌面端。
2. **想让编程 Agent 拥有项目级检索层的人**：看 [examples/01-cli-and-agent.md](../examples/01-cli-and-agent.md)。
3. **想理解「为什么砍掉向量库反而更准」的人**：读 [01-mechanism.md](01-mechanism.md) 与 [02-evidence.md](02-evidence.md)。
4. **要评估是否替换现有 RAG 管线的人**：直接看 [03-product.md](03-product.md) 的适用边界与决策清单。

## 术语速查

- **BM25**：基于词频与逆文档频率的经典词法排序函数，Elasticsearch 默认打分器（F-014）。
- **决策模型（decision model）**：不生成文本，只对「候选段落是否提供答案链事实」输出概率化判断的模型；SAG2 默认用 Jev（F-018、F-019）。
- **Jev**：TypeSafe AI 的 System One 模型（论文引用版本 jev-1.14），通过 Noul 接口返回结构化决策概率。
- **passage–term hypergraph**：SAG2 不显式建图，词项索引天然构成「段落—词项」二部关联，查询时在线激活（F-042）。
- **扩展轮次 H**：SAG2 在首轮 BM25 之后最多再做 2 轮词项扩展（H=2）。
