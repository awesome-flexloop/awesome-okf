---
type: Concept
title: "知识图谱与重排序：旁路派生索引与二阶段检索"
description: "Octop 1.0.3 知识库增强：graph.sqlite/PG 图谱存储、LLM 抽取限额（15 实体/20 关系/4096 token）、expand_query 8 种子/20 邻居/8 事实、rerank /rerank 端点（候选 k×4、20~50、30 秒超时）。"
tags: [octop, knowledge-base, graph, rerank, rag, sqlite, postgres, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-640~F-646（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 知识图谱/重排
---

# 知识图谱与重排序：旁路派生索引与二阶段检索

v1.0.3 系列在原有「每库 SQLite 向量索引 + 全表内存余弦」之上增加两个可选能力：知识图谱（`infra/knowledge/graph*.py`）与重排序（`infra/knowledge/rerank.py`）。两者都在 `knowledge_bases.py` 的请求模型中以独立字段开关（F-645），不改变原有向量检索的默认路径。

## 知识图谱：按库 opt-in 的派生索引

`src/octop/infra/knowledge/graph.py` 模块 docstring 声明：图谱按知识库 opt-in，存在前提是拥有者构建过；构建需要实例级抽取模型（见 `graph_extract`），读取已有图谱不需要（F-640）。关键常量（F-640）：

| 常量 | 值 | 位置 |
|---|---|---|
| `GRAPH_CONCURRENCY` | 1 | graph.py:39 |
| `_CHUNK_WORKERS` | 4 | :40 |
| `_MAX_SEEDS` | 8 | :45 |
| `_MAX_NEIGHBORS` | 20 | :46 |
| `MAX_FACTS` | 8 | :47 |
| `_MAX_ENTITY_RELATIONS` | 50 | :48 |
| `_MAX_ENTITY_PASSAGES` | 10 | :49 |
| `_MAX_PASSAGE_CHARS` | 600 | :50 |

流程函数（F-641）：`open_knowledge_graph`（:69）打开存储；`graph_enabled`（:77）判断开关；`build_document_graph`（:84）构建单文档图谱；`enqueue_document_graph`（:152）入队；`mark_document_reindexed`（:171）标记重索引；`needs_extraction`（:189）；`enqueue_base_graph`（:194）批量入队；`resume_pending_graph_jobs`（:218）恢复中断任务；`GraphExpansion`（:242）与 `expand_query`（:265）做查询扩展；`graph_stats`（:317）统计。

### 存储形态

`src/octop/infra/knowledge/graph_store.py` docstring 声明（F-642）：图谱是派生索引数据，存于向量索引旁的每库 `graph.sqlite` sidecar，或控制面为 PostgreSQL 时的 `public.knowledge_graph_*` 表；行按 chunk 保存，读取时按归一化实体名合并，替换或删除单个文档不会留下孤儿行；每个 chunk 的抽取结果在模型返回后按文本哈希保存，构建被中断、重试或重索引时先查该缓存。

状态常量 `STATUS_PENDING/PROCESSING/READY/FAILED`（:29-32）、`_IN_BATCH = 400`（:34）；dataclass `ChunkEntity`（:48）、`ChunkRelation`（:55）、`ChunkGraph`（:64）、`GraphEntity`（:98）、`GraphRelation`（:107）、`GraphDocumentState`（:117）；函数 `passage_digest`（:37）、`entity_key`（:42）；类 `KnowledgeGraphStore`（:122）、`SqliteKnowledgeGraphStore`（:569）、`PgKnowledgeGraphStore`（:592）（F-642）。

### 抽取设置与限额

`src/octop/infra/knowledge/graph_extract.py` 设置键为 `knowledge_graph_enabled`、`knowledge_graph_provider_id`、`knowledge_graph_model`（:20-22）；`ENTITY_TYPES` 元组（:24）；每 chunk 限额 `MAX_ENTITIES_PER_CHUNK = 15`、`MAX_RELATIONS_PER_CHUNK = 20`、`MAX_OUTPUT_TOKENS = 4096`（:36-42）；函数 `get_graph_capability`（:99）、`set_graph_settings`（:118）、`parse_extraction`（:169）、`extraction_options`（:215），类 `GraphExtractor`（:242）（F-643）。

## 重排序：可选的第二阶段排序

`src/octop/infra/knowledge/rerank.py` 模块 docstring 说明：向量检索偏召回，reranker 同时读问题与片段并打分，因此检索先取更宽的候选集再保留 reranker 的前 k；模型为已配置 provider 的 `/rerank` 端点（Jina/Cohere 请求形状，SiliconFlow、vLLM、Xinference、TEI 同形）（F-644）。

| 项 | 值 | 位置 |
|---|---|---|
| 设置键 | `knowledge_rerank_enabled` / `knowledge_rerank_provider_id` / `knowledge_rerank_model` | :24-26 |
| `_CANDIDATE_MULTIPLIER` | 4 | :29 |
| `_MIN_CANDIDATES` | 20 | :30 |
| `_MAX_CANDIDATES` | 50 | :31 |
| `_TIMEOUT_SEC` | 30.0 | :32 |

函数 `get_rerank_capability`（:57）、`set_rerank_settings`（:76）、`candidate_count`（:99）、`rerank_scores`（:104）、`_parse_scores`（:137）（F-644）。CHANGELOG 1.0.3b5 记载：检索支持 Rerank，失败时自动沿用向量顺序（F-704）。

## 请求模型与文档声称

`src/octop/api/routers/knowledge_bases.py` 的模型字段含 `rerank_enabled`、`rerank_provider_id`、`rerank_model`、`graph_enabled`，并说明开启图谱需要 `graph_provider_id` 与 `graph_model`（F-645）。CHANGELOG 1.0.3b6 记载知识库支持知识图谱和重排序（F-702）；1.0.3b11 记载知识图谱可筛选实体、定位关联节点、查看构建进度，构建中断后可继续，知识库检索只返回已就绪文档的内容（F-680）。

## 相关文档

- [08 知识库 RAG：每库 SQLite 与全表内存余弦](08-knowledge-rag.md)（v1.0.2b5 基线）
- [知识图谱与重排序实战](../examples/knowledge-graph-rerank.md)
- [19 Dashboard 前端架构](19-dashboard-frontend.md)
