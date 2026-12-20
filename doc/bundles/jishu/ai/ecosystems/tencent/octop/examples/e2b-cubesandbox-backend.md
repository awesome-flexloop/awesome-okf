---
type: Example
title: "配置 E2B 兼容沙箱与 CubeSandbox 数据面后端"
description: "在 Octop 1.0.3b12 配置远程沙箱后端：13 种可解析 kind 的选择、E2B 兼容沙箱依赖与 scope/lifecycle、CubeSandbox 的 agent/user 范围与 Helm 连接、对象存储/Postgres 后端与排障。"
tags: [octop, e2b, cubesandbox, sandbox, storage-backend, helm, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: storage
    resource: /concepts/24-storage-backends-e2b.md
    title: 存储后端扩容
  - id: cluster
    resource: /concepts/23-cluster-deployment.md
    title: 集群化部署
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-633~F-639、F-678、F-680、F-681
---

# 配置 E2B 兼容沙箱与 CubeSandbox 数据面后端

本示例依据 `src/octop/infra/backend/`（adapter、resolver、e2b_compat_sandbox、tos_backend 等）、`deploy/helm/octop/values.yaml` 与 CHANGELOG 1.0.3b8/b11/b12。

## 1. 先选后端类型

`_AGENT_RESOLVABLE_KINDS` 共 13 种（F-633）：

| 类别 | kind | 是否提供 shell |
|---|---|---|
| 对象存储 | cos、s3、oss、obs、tos、custom | 否 |
| 本地/执行 | filesystem、shell、postgres | 否（本地类视部署） |
| 容器/沙箱 | docker、opensandbox、cubesandbox、e2b_compat | 是 |

文档把数据面按「有没有 shell」二分：不需要命令执行（如智能客服）选 Postgres/S3/COS；需要完整 shell 选 OpenSandbox/CubeSandbox/E2B 兼容沙箱（F-630）。管理员可在角色策略用 `allowed_backend_types` 限制新建专家可选的后端类型（F-661）。

## 2. E2B 兼容自定义沙箱

模块 docstring 为 "Anonymized E2B SDK-compatible remote sandbox backend."（F-635）。运行时需安装 E2B SDK；缺包时报错提示（F-636）：

```text
E2B SDK is not installed. Install with: pip install 'e2b>=2.64,<3'.
```

配置维度（F-635、F-634）：

- 生命周期 `_LIFECYCLES = {"ephemeral", "persistent"}`：对应「用完销毁」或「持久复用」。
- 作用范围 `_SCOPES = {"agent", "user"}`：按专家或按用户分配。
- 可配置多个实例；`e2b_compat_backend_from_spec(spec)`（:656）由存储后端行构造沙箱，`row_to_backend_spec`（adapter:72）统一转换。

CHANGELOG 1.0.3b12 记载：存储后端支持兼容 E2B SDK 的自定义远程沙箱，可配置多个实例，按专家或按用户分配，并选择用完销毁或持久复用（F-681）。

## 3. CubeSandbox

约束（F-634）：`_cube_scope` 只接受 `agent` 或 `user`；`fixed` 是 Docker 的 scope，不要用于 CubeSandbox。

Helm 连接既有 CubeSandbox 服务（`values.yaml`，F-601）：

```yaml
cubeSandbox:
  enabled: true
  apiUrl: "http://cube-sandbox:8080"
  proxyNodeIP: "<节点 IP>"
  proxyPortHTTP: "<端口>"
  existingSecret: "<凭据 Secret 名>"
```

CHANGELOG 1.0.3b8 记载新增 CubeSandbox 专家沙箱；1.0.3b11 记载可按专家或按用户分配沙箱，并修复删除使用已配置存储后端的专家时一并清理其专属 CubeSandbox（F-678、F-680）。

## 4. 对象存储与 Postgres

- 对象存储 kind 6 种：`cos`、`s3`、`oss`、`obs`、`tos`、`custom`（F-633）；TOS 依赖 extras `tos`（`tos>=2.9,<3`，F-597），实现 `infra/backend/tos_backend.py`（F-637）。
- Postgres 后端把工作区文件与专家记忆放入控制面库；`infra/agents/memory/postgres_storage.py` 的清理有界、按 namespace，不 vacuum 共享表（F-631）。

## 5. Windows 路径注意

`resolver.py` 在 Windows 下把 `root_dir: "/"` 的 local_shell/filesystem 改写到专家工作区（`windows_neutralize_host_root`，F-638），避免 deepagents 虚拟路径校验报 "Path ... outside root directory"。手工配置后端时不要把 `root_dir` 指向与工作区不同的盘符根。

## 6. 排障

| 现象 | 排查 |
|---|---|
| 启动报 `E2B SDK is not installed` | 安装 `e2b>=2.64,<3`（F-636） |
| 沙箱创建失败/重复创建 | 检查 scope 与 lifecycle；`_creation_lock` 按 key 串行化创建（F-635） |
| CubeSandbox 报 scope 错误 | 只能 agent/user，不能 fixed（F-634） |
| K8s 中专家文件丢失 | 后端仍为本机目录；改 postgres/对象存储/远程沙箱（F-630） |
| 专家能读写但不能执行脚本 | 后端无 shell（`backend_spec_can_execute_script` 判定，F-638） |
| 对象存储大文件读取异常 | 预览受 `storage_spec_previewable` 限制（F-634） |

## 相关文档

- [24 存储后端扩容](../concepts/24-storage-backends-e2b.md)
- [23 集群化部署](../concepts/23-cluster-deployment.md)
- [集群 Helm 部署](cluster-helm-deploy.md)
