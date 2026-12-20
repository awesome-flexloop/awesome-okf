---
type: Example
title: "知识图谱与重排序：开启、调参与排障"
description: "在 Octop 1.0.3 知识库开启知识图谱与 Rerank：设置键与模型前提、抽取限额与检索扩展参数、候选数与超时、SQLite/PG 存储位置与常见故障。"
tags: [octop, knowledge-base, graph, rerank, rag, troubleshooting, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: kg
    resource: /concepts/25-knowledge-graph-rerank.md
    title: 知识图谱与重排序
  - id: rag
    resource: /concepts/08-knowledge-rag.md
    title: 知识库 RAG（v1.0.2b5 基线）
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-640~F-646
---

# 知识图谱与重排序：开启、调参与排障

本示例依据 `src/octop/infra/knowledge/graph.py`、`graph_extract.py`、`graph_store.py`、`rerank.py` 与 `api/routers/knowledge_bases.py`。两个能力均为可选开关，默认向量检索路径不变。

## 1. 开启前提

| 能力 | 设置键 | 模型前提 | 事实 |
|---|---|---|---|
| 知识图谱 | `knowledge_graph_enabled`、`knowledge_graph_provider_id`、`knowledge_graph_model` | 实例级抽取模型（对话模型，需 chat-eligible） | F-643 |
| 重排序 | `knowledge_rerank_enabled`、`knowledge_rerank_provider_id`、`knowledge_rerank_model` | provider 提供 `/rerank` 端点（Jina/Cohere 请求形状） | F-644 |

知识库请求模型字段为 `graph_enabled`、`rerank_enabled`、`rerank_provider_id`、`rerank_model`（F-645）；开启图谱需要同时提供 `graph_provider_id` 与 `graph_model`（源码字段说明，F-645）。

## 2. 知识图谱：抽取与检索参数

构建时每 chunk 的抽取限额（F-643）：

| 参数 | 值 |
|---|---|
| `MAX_ENTITIES_PER_CHUNK` | 15 |
| `MAX_RELATIONS_PER_CHUNK` | 20 |
| `MAX_OUTPUT_TOKENS` | 4096 |
| `ENTITY_TYPES` | person、organization、location、product、technology、event 等（:24） |

并发与批处理（F-640、F-642）：`GRAPH_CONCURRENCY = 1`、`_CHUNK_WORKERS = 4`、`_IN_BATCH = 400`。

检索扩展参数（F-640）：`_MAX_SEEDS = 8`、`_MAX_NEIGHBORS = 20`、`MAX_FACTS = 8`、`_MAX_ENTITY_RELATIONS = 50`、`_MAX_ENTITY_PASSAGES = 10`、`_MAX_PASSAGE_CHARS = 600`。

存储位置（F-642）：

- SQLite 控制面：每知识库一个 `graph.sqlite` sidecar（与向量索引同库旁）。
- PostgreSQL 控制面：`public.knowledge_graph_*` 表。
- 文档状态 `pending` / `processing` / `ready` / `failed`；中断或重索引时按 passage 文本哈希复用已有抽取结果。

## 3. 重排序：候选与超时

`candidate_count(k)` 按 `_CANDIDATE_MULTIPLIER = 4` 取候选并夹在 `_MIN_CANDIDATES = 20` 与 `_MAX_CANDIDATES = 50` 之间；`rerank_scores` 请求超时 `_TIMEOUT_SEC = 30.0`；请求失败或解析失败时返回 None，调用方沿用向量顺序（F-644、F-704）。

调参建议（基于源码参数）：

- 需要更宽候选时提高 top-k，但候选不会超过 50。
- 本地推理慢的 `/rerank` 服务注意 30 秒超时；超时会回退向量顺序而不报错。
- 开启后检索只返回已就绪文档的内容（CHANGELOG 1.0.3b11 修复，F-680）。

## 4. 排障

| 现象 | 排查 |
|---|---|
| 图谱页一直无数据 | 确认该知识库已 opt-in 且 `knowledge_graph_enabled` 开启、抽取 provider/model 可用 |
| 构建中断后进度卡住 | `resume_pending_graph_jobs` 会在启动时恢复待处理任务；查看文档状态是否 pending/processing |
| 重索引后出现重复实体 | 读取时按归一化实体名（`entity_key`）合并；若仍异常查是否替换了库文件 |
| 开启重排后结果不变 | 检查 provider 是否提供 `/rerank`；失败会静默沿用向量顺序 |
| 删除 provider 被拒绝 | 知识库的嵌入、OCR、重排、图谱模型槽属于占用位置（CHANGELOG 1.0.3b12，F-681） |
| PG 部署下图谱不可用 | 确认控制面为 PostgreSQL 时使用 `PgKnowledgeGraphStore`（`public.knowledge_graph_*`） |

## 相关文档

- [25 知识图谱与重排序](../concepts/25-knowledge-graph-rerank.md)
- [08 知识库 RAG：每库 SQLite 与全表内存余弦](../concepts/08-knowledge-rag.md)
- [知识库实战：建库、入库、检索调参](knowledge-base-use.md)
