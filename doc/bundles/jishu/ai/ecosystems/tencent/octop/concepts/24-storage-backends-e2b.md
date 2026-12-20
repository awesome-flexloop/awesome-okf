---
type: Concept
title: "存储后端扩容：13 种可解析 kind 与 E2B 兼容自定义沙箱"
description: "Octop 1.0.3 数据面后端：adapter 的 6 对象存储 + 13 可解析 kind、E2BCompatSandbox（ephemeral/persistent、agent/user、e2b>=2.64,<3）、CubeSandbox scope 限制、TOS 后端、resolver 命名引用与 Windows 根路径归一。"
tags: [octop, storage-backend, e2b, cubesandbox, sandbox, tos, resolver, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-633~F-639、F-678、F-680、F-681（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 数据面
---

# 存储后端扩容：13 种可解析 kind 与 E2B 兼容自定义沙箱

v1.0.2b5 的存储后端为 10 kind（对象存储 5 + 其他 5：filesystem、shell、postgres、docker、opensandbox）。v1.0.3 系列扩展到 13 个可解析 kind（新增 `tos`、`cubesandbox`、`e2b_compat`），并新增 E2B 兼容远程沙箱、CubeSandbox 与远程备份目标。本文梳理 `src/octop/infra/backend/` 与相关接口。

## 可解析 kind 的二分

`src/octop/infra/backend/adapter.py` 定义（F-633）：

```python
_OBJECT_KINDS = frozenset({"cos", "s3", "oss", "obs", "tos", "custom"})  # 6
_AGENT_RESOLVABLE_KINDS = frozenset({
    "cos", "s3", "oss", "obs", "tos", "custom",
    "filesystem", "shell", "postgres", "docker",
    "opensandbox", "cubesandbox", "e2b_compat",
})  # 13
```

`storage_backend_kind_agent_resolvable(kind)`（:32）判断 kind 是否可解析；`row_to_backend_spec(row)`（:72）把 `storage_backends` 行转为 harness backend spec；`storage_spec_previewable(spec)`（:259）判断是否可预览（F-634）。

官方文档把数据面按是否提供 shell 分为两类：PostgreSQL/S3/COS 等不提供 shell，只存文件；OpenSandbox、CubeSandbox、E2B 兼容沙箱提供完整 shell（F-630、F-702）。这一区分也体现在 `resolver.py` 的 `backend_spec_supports_execution`（:219）与 `backend_spec_can_execute_script`（:243）（F-638）。

## E2B 兼容沙箱

`src/octop/infra/backend/e2b_compat_sandbox.py` 模块 docstring 逐字 "Anonymized E2B SDK-compatible remote sandbox backend."（F-635）。核心定义：

| 项 | 值/位置 |
|---|---|
| `_LIFECYCLES` | `frozenset({"ephemeral", "persistent"})`（:32） |
| `_SCOPES` | `frozenset({"agent", "user"})`（:33） |
| `E2BCompatSandboxMissingError` | LookupError 子类（:77） |
| `E2BCompatSandbox` | `BaseSandbox` 子类（:81） |
| `e2b_compat_backend_from_spec` | 工厂函数（:656） |

缺 E2B SDK 时 `_load_e2b_sdk` 抛 ImportError，提示 `pip install 'e2b>=2.64,<3'`（F-636）。`adapter.py` 的 `e2b_compat_spec_lifecycle`（:51）与 `e2b_compat_spec_scope`（:57）从 spec 读取生命周期与范围（F-634）。

CHANGELOG 1.0.3b12 记载：存储后端支持兼容 E2B SDK 的自定义远程沙箱，可配置多个实例，按专家或按用户分配，并选择用完销毁或持久复用（F-681）。对应 `_LIFECYCLES` 的 ephemeral/persistent 与 `_SCOPES` 的 agent/user。

## CubeSandbox

`adapter.py` 的 `_cube_scope`（:37）只接受 `agent` 或 `user`，注释明确 `fixed` 是 Docker 的 scope（F-634）；`cube_spec_scope`（:46）暴露范围解析。Helm `values.yaml` 提供 `cubeSandbox` 段（enabled/apiUrl/proxyNodeIP/proxyPortHTTP/existingSecret）供副本连接既有 CubeSandbox 服务（F-601、F-639）。

CHANGELOG 1.0.3b8 记载新增 CubeSandbox 专家沙箱；1.0.3b11 记载可按专家或按用户分配沙箱、删除使用已配置存储后端的专家时一并清理其专属 CubeSandbox（F-678、F-680）。

## 对象存储与 TOS

`_OBJECT_KINDS` 含 `tos`（火山引擎对象存储），`src/octop/infra/backend/tos_backend.py` 存在（F-633、F-637）；extras 新增 `tos = ["tos>=2.9,<3"]`（F-597）；CHANGELOG 1.0.3b3 记载存储后端增加火山引擎 TOS（F-700）。

## resolver 与路径归一

`src/octop/infra/backend/resolver.py` 函数（F-638）：

- `default_agent_backend_spec(workspace_dir)`（:12）：POSIX 返回 `octop_harness.backends.DEFAULT_BACKEND_SPEC` 副本；Windows 返回 `{"type": "local_shell", "root_dir": str(workspace_dir.resolve()), "virtual_mode": True}`。
- `windows_neutralize_host_root`（:34）：Windows 下把以 `/` 或盘符为根的 local_shell/filesystem spec 改写到专家工作区，避免 deepagents 虚拟路径校验拒绝工作区路径。
- `resolve_agent_backend_spec`（:92）：解析命名引用与组合路由。
- `collect_named_storage_backend_refs`（:142）、`rewrite_named_storage_backend_refs`（:167）、`find_agents_using_storage_backend`（:202）：命名后端引用的收集、重写与反查。

`infra/backend/` 共 18 个 .py 文件（F-637），另含 `browse.py`、`compat.py`、`docker_spec.py`、`e2b_compat_deps.py`、`opensandbox_deps.py`、`opensandbox_mkdir.py`、`postgres_spec.py`、`probe.py`、`resolve_backend.py`、`grep_safety.py`、`mention_index.py`、`shell_output.py`、`tree_listing.py`。

## 远程备份目标（同轮相关）

`src/octop/infra/backup/remote/` 新增 4 种远程备份目标：`BACKUP_REMOTE_KINDS = frozenset({"webdav", "cos", "s3", "dropbox"})`（F-692），与存储后端 kind 体系独立；CHANGELOG 1.0.3b8 记载新增 WebDAV、腾讯云 COS、S3 远程备份目标（F-678）。

## 相关文档

- [23 集群化部署](23-cluster-deployment.md)
- [15 自动备份、归档与存储后端](15-backup-and-storage.md)（v1.0.2b5 基线）
- [E2B/CubeSandbox 配置示例](../examples/e2b-cubesandbox-backend.md)
