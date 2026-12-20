---
type: Example
title: "集群 Helm 部署：共享 PostgreSQL、亲和入口与网络数据面"
description: "按 1.0.3b12 的 Helm chart 与集群文档部署多副本 Octop：Chart 结构、values 关键项、两个 Secret、ingress 亲和 cookie、CubeSandbox 段与专家后端选择。"
tags: [octop, cluster, helm, kubernetes, postgresql, ingress, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: cluster
    resource: /concepts/23-cluster-deployment.md
    title: 集群化部署
  - id: storage
    resource: /concepts/24-storage-backends-e2b.md
    title: 存储后端扩容
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-600~F-602、F-629~F-639
---

# 集群 Helm 部署：共享 PostgreSQL、亲和入口与网络数据面

本示例依据 `deploy/helm/octop/`（Chart 0.1.0，appVersion `1.0.3b12`）、`docs/cluster_CN.md` 与 `docs/release-1.0.3_CN.md`。目标是让多个 Octop 副本共用一台 PostgreSQL，入口把同一浏览器固定到同一副本，专家工作区放在网络后端。

## 前提与准备

1. Kubernetes ≥ 1.25（Chart `kubeVersion: ">=1.25.0-0"`，F-600）。
2. 新建 PostgreSQL，**已有 SQLite 数据不会自动迁移**（F-630）；生产建议托管 PostgreSQL 或自建复制，Octop 只连接一个地址。
3. 准备两个 Secret，chart 不渲染密码（F-601）：

```bash
kubectl create namespace octop

kubectl -n octop create secret generic octop-admin \
  --from-literal=username=admin \
  --from-literal=password='<至少8位且含字母和数字>'

kubectl -n octop create secret generic octop-pg \
  --from-literal=user=octop \
  --from-literal=password='<pg 密码>' \
  --from-literal=database=octop
```

## 安装与关键 values

发布说明给出的安装形态（`docs/release-1.0.3_CN.md`，文档声称）：

```bash
helm upgrade --install octop oci://ghcr.io/tencentcloud/octop/charts/octop \
  --version 1.0.3 \
  -n octop \
  --set ingress.host=octop.example.com
```

本地 chart 路径为 `deploy/helm/octop`（`values.yaml` 顶部注释）。关键项（F-601）：

| 键 | 默认 | 说明 |
|---|---|---|
| `replicaCount` | 2 | 副本数 |
| `image.repository` | `ghcr.io/tencentcloud/octop` | tag 空时取 Chart.appVersion；完整镜像用 `-full` |
| `shm.enabled` | false | 完整镜像（虚拟桌面/本地向量/OCR）才开启，默认 1Gi |
| `secrets.database` / `secrets.admin` | octop-pg / octop-admin | 数据库与管理员 Secret 分开 |
| `service.port` | 8088 | Service 端口 |
| `ingress.enabled` | true | className nginx，TLS 默认开启 |
| `ingress.annotations` | cookie 亲和 | `session-cookie-name: OCTOP_AFFINITY` |
| `cubeSandbox` | enabled: false | 连接既有 CubeSandbox 服务（apiUrl/proxyNodeIP/proxyPortHTTP/existingSecret） |

模板共 9 个（F-602）：`_helpers.tpl`、`deployment.yaml`、`ingress.yaml`、`NOTES.txt`、`pdb.yaml`、`postgres-configmap.yaml`、`postgres-service.yaml`、`postgres-statefulset.yaml`、`service.yaml`。若使用托管数据库，把 `postgresql.enabled` 设为 false 并填写数据库地址（发布说明）。

## 入口亲和

ingress 注解逐字包含（F-639）：

```yaml
nginx.ingress.kubernetes.io/affinity: cookie
nginx.ingress.kubernetes.io/affinity-mode: persistent
nginx.ingress.kubernetes.io/session-cookie-name: OCTOP_AFFINITY
nginx.ingress.kubernetes.io/session-cookie-secure: "true"
nginx.ingress.kubernetes.io/session-cookie-samesite: Lax
nginx.ingress.kubernetes.io/session-cookie-change-on-failure: "true"
nginx.ingress.kubernetes.io/proxy-read-timeout: "3600"
```

原因（F-630）：页面实时消息与轨迹由处理该请求的进程推送，同一浏览器的后续请求需回到同一副本；某 Pod 消失后下一次请求落到仍在运行的副本，刷新页面即可继续。

## 数据面后端选择

K8s 中 Pod 的 `OCTOP_HOME` 是临时盘，专家工作区不能放这里（F-630）。可选后端（F-633）：

- **无 shell**：PostgreSQL（工作区文件与专家记忆入库）、S3/COS/TOS 等对象存储——适合不需要执行命令的专家。
- **带 shell**：OpenSandbox、CubeSandbox、E2B 兼容沙箱——执行命令时按需拉起或连接远程沙箱。

管理员还可在角色策略里用 `allowed_backend_types` 限制新建专家可选的后端类型（F-661），避免工作区落到临时盘。

## 租约与排障

定时任务、通道、连接器凭证刷新靠数据库租约去重（F-629）：`LEASE_SECONDS=90`、`RENEW_SECONDS=30`、`RECONCILE_SECONDS=25`，数据库时钟在写入内求值。

| 现象 | 排查方向 |
|---|---|
| 同一条飞书消息/定时任务重复执行 | 查租约表持有者与续约日志；确认各副本连同一 PostgreSQL |
| 对话中途输出中断、刷新后恢复 | 正常：cookie 亲和把浏览器固定在原副本，副本退出后刷新即可 |
| 新专家工作区在 Pod 重建后丢失 | 专家后端仍为本机目录；改用 postgres/对象存储/远程沙箱 |
| 从 SQLite 直接改连 PG 启动无数据 | 设计如此：SQLite 不自动迁移，需重新初始化 |

## 相关文档

- [23 集群化部署](../concepts/23-cluster-deployment.md)
- [24 存储后端扩容](../concepts/24-storage-backends-e2b.md)
- [Docker Compose 部署](docker-compose-deploy.md)（v1.0.2b5 基线，路径已迁至 `deploy/docker/`）
