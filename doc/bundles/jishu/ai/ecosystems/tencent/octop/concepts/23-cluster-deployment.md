---
type: Concept
title: "集群化部署：共享 PostgreSQL、数据库租约与 Helm 亲和"
description: "Octop 1.0.3 集群部署：控制面共享 PostgreSQL（技能包源/知识库 pgvector/专家记忆 schema agent_<id>）、lease.py 90/30/25 秒租约、nginx cookie OCTOP_AFFINITY、Helm chart 0.1.0（replicaCount 2、CubeSandbox 段）与 SQLite 不自动迁移。"
tags: [octop, cluster, postgresql, helm, kubernetes, lease, affinity, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-600~F-602、F-629~F-632、F-639（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 集群
---

# 集群化部署：共享 PostgreSQL、数据库租约与 Helm 亲和

1.0.3 系列把 Octop 从单机 SQLite 扩展到多副本共用 PostgreSQL。官方发布说明把集群拆为**控制面**（Octop 实例，无业务数据，可水平扩展）与**数据面**（专家工作区与执行环境），并指出集群化要解决三件事：数据一致性、任务去重、请求亲和性（F-702 引用 `docs/release-1.0.3_CN.md`）。

## 控制面：数据库里有什么

`docs/cluster_CN.md` 声明（F-630，文档声称）：

- 用户、角色、模型、连接器、通道、定时任务、JWT 密钥存于共享 PostgreSQL。
- 技能包源文件、知识库原文与向量（pgvector）也存该库；专家未单独指定记忆位置时，记忆写到同一库，每专家一个 schema，名 `agent_<id>`。
- 已有 SQLite 数据**不会自动迁移**，集群部署从全新 PostgreSQL 开始。
- 备份对这一个库执行，`pg_dump` 覆盖控制面、技能包源、知识库与专家记忆。

源码侧对应：`src/octop/infra/knowledge/pg_index.py` 存在（F-632）；`docs/adr/003-skill-package-kb-pg-storage.md` 登记技能包与知识库 PG 存储决策（F-632）；`src/octop/infra/agents/memory/postgres_storage.py` 实现有界、按 namespace 的 PostgreSQL 清理，不 vacuum 共享表，宿主暂停单个专家并在删除前把锁行写 JSONL 副本，常量 `LIMIT_PER_TABLE = 500`、`CANDIDATE_DAYS = 30`、`JOURNAL_DAYS = 14`（F-631）。

## 任务去重：数据库租约

`src/octop/infra/db/lease.py` 定义（F-629）：

| 常量 | 值 | 含义（docstring 口径） |
|---|---|---|
| `LEASE_SECONDS` | 90 | 租约时长 |
| `RENEW_SECONDS` | 30 | 持有者续约间隔 |
| `RECONCILE_SECONDS` | 25 | 过期后的检查间隔 |

模块 docstring 声明数据库时钟在写入内求值（F-629）；SQL 构造由 `claim_lease_sql`（:49）、`renew_lease_sql`（:71）、`release_lease_sql`（:90）提供（F-629）。

`docs/cluster_CN.md` 进一步说明：定时任务、通道、连接器凭证刷新各自在数据库占一行租约；通道与定时任务持有者约每 30 秒续约、进程退出释放；凭证刷新只在调用提供方期间占租约，写回后立刻释放，未抢到的实例改读库中已写好的凭证；租约过期后其他实例约每 25 秒检查一次，先到先得（F-630）。

## 请求亲和：cookie 与入口

`deploy/helm/octop/values.yaml` 的 ingress 注解逐字包含 `nginx.ingress.kubernetes.io/affinity: cookie`、`affinity-mode: persistent`、`session-cookie-name: OCTOP_AFFINITY`、`session-cookie-secure: "true"`、`session-cookie-samesite: Lax`、`session-cookie-change-on-failure: "true"`、`proxy-read-timeout: "3600"`（F-639）。

`docs/cluster_CN.md` 解释：每个 Pod 启动时把已启用的专家加载到内存；页面实时消息与轨迹由处理该请求的进程推送，所以同一浏览器的请求需固定到同一 Pod；Pod 消失后下一次请求落到其他副本，刷新页面可继续（F-630）。发布说明同时指出对话内内部 MCP 地址指向处理该轮的本机回环，换副本对不上（F-702）。

## Helm Chart 与部署形态

`deploy/helm/octop/Chart.yaml`：apiVersion v2、name octop、version 0.1.0、appVersion `1.0.3b12`、kubeVersion `>=1.25.0-0`，description 为 "Octop with shared PostgreSQL, sticky replicas, and single-active cron and channels"（F-600）。

`values.yaml` 关键项（F-601）：`replicaCount: 2`；`image.repository: ghcr.io/tencentcloud/octop`（tag 空时取 Chart.appVersion，完整版用 `-full` 标签）；`shm.enabled: false` / `sizeLimit: 1Gi`（完整镜像才开启）；`config.timezone: Asia/Shanghai`、`config.corsOrigins`；`secrets.database: octop-pg`、`secrets.admin: octop-admin`（chart 不渲染密码）；`cubeSandbox`（enabled/apiUrl/proxyNodeIP/proxyPortHTTP/existingSecret）；`service.port: 8088`；`ingress` 默认启用（nginx）。模板共 9 个文件，含 deployment、ingress、pdb、postgres-configmap、postgres-service、postgres-statefulset、service、NOTES、_helpers（F-602）。

`deploy/` 同时保留虚拟机与 Compose 路径：`deploy/docker/` 含 `docker-compose.cluster.yml` 与 `docker-compose.cn.yml` 等（F-603、F-639）；`deploy/k8s/` 提供中英 README（F-603）。

## 数据面：后端在别的机器上

集群里专家工作区不能放 Pod 临时盘。`docs/cluster_CN.md` 建议换用 PostgreSQL、OpenSandbox、S3、COS 等换机可继续使用的后端；`src/octop/infra/backend/adapter.py` 可解析 13 种后端 kind（含 postgres、opensandbox、cubesandbox、e2b_compat 等，详见 [24 章](24-storage-backends-e2b.md)）（F-630、F-633）。

技能包源在控制面数据库里，绑定到专家时复制到该专家后端；若后端是网络环境，各实例用的是同一份，而非各拷一份到本地磁盘（F-630 引用文档）。

## 相关文档

- [24 存储后端扩容：E2B 兼容沙箱与 CubeSandbox](24-storage-backends-e2b.md)
- [30 API/CLI/迁移版本变更](30-v103-surface-changes.md)
- [15 自动备份、归档与存储后端](15-backup-and-storage.md)（v1.0.2b5 基线）
- [集群 Helm 部署示例](../examples/cluster-helm-deploy.md)
