---
type: Concept
title: "四层信任边界与进程拓扑"
description: "OpenShell 的 gateway / compute driver / sandbox / supervisor 四层分工、OpenShell Sandbox Protocol 单连接多流模型，以及 45 个 crate 的命名分层与归属判读方法。"
tags: [openshell, architecture, trust-boundary, gateway, supervisor, sandbox, compute-driver, sandbox-protocol, http2, crates]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:30:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:30:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: repo
    resource: https://github.com/ai-openshell/openshell
---

# 四层信任边界与进程拓扑

理解 OpenShell 的第一把钥匙不是「它支持哪些沙箱后端」，而是**它把运行时分成了哪几层、层与层之间的唯一通道是什么**。所有后续机制（隔离、策略、凭证、审计）都挂在这张拓扑上。

## 1. 四层分工

| 层 | 角色 | 职责 | 信任级别 |
|---|---|---|---|
| **Gateway** | 控制面 | 对外 API、沙箱生命周期编排、认证边界；策略 prover 在此运行 | 可信 |
| **Compute driver** | 供应层 | 把「要一个沙箱」翻译成具体基础设施动作，供应工作负载并启动 supervisor | 可信（受策略约束） |
| **Sandbox** | 工作负载 | 承载 agent 进程，执行真实任务 | **不可信** |
| **Supervisor** | 可信中介 | Gateway 会话、策略求值、凭证注入、上游网络出口 | 可信 |

关键点在于 **supervisor 不是沙箱内的一个进程**。它由 compute driver 启动、位于沙箱边界之外、承担「替不可信进程做它不被允许自己做的事」：判断这条出网请求是否被策略允许、把真实凭证注入到发往已批准端点的请求上、把决策写成结构化事件。

## 2. 单一中介通道：OpenShell Sandbox Protocol

沙箱与 supervisor 之间只有**一条**逻辑通道：

- 底层是一条 HTTP/2 连接，叠加 TLS 与 sandbox JWT 完成双向身份确认；
- 上层承载多条**独立流**，每条流对应一个逻辑请求或一条 TCP 连接；
- 每条流持有独立背压——某条流的上游变慢，不会阻塞同一通道上的其它流。

这个设计的直接后果是：**不可信侧没有第二种出网方式**。只要通道是唯一的，策略检查点也就是唯一的，审计事件的完备性才成立。

```{admonition} 为什么要「单连接多流」而不是「每条连接一个进程间通道」
:class: note

容器/Podman 场景用 Unix socket、Kubernetes 场景用 TCP、MicroVM 场景用 vsock——三种传输的**建连成本**差异很大（vsock 尤其昂贵）。把多流复用在一条连接上，让「新增一个出网请求」退化为「开一条流」，而不是「再建一次连接」。
```

## 3. 传输由 compute driver 选择

Sandbox Protocol 是**传输无关**的：同一套协议，落地时由 compute driver 决定用什么承载。

| 部署形态 | 传输 | 说明 |
|---|---|---|
| Docker / Podman | Unix socket | 同宿主机，socket 文件即可 |
| Kubernetes | TCP | 跨 Pod，走网络 |
| MicroVM | vsock | 跨虚拟化边界，无共享内核 |

这一层抽象的收益是：**策略、凭证、审计的实现只写一遍**，新增后端只需实现「传输绑定 + 生命周期」两件事。相关契约见 `crates/openshell-isolation-interface`（RPC 契约数据与校验）与 `crates/openshell-sandbox-backend`（RPC 客户端与 Sandbox Protocol 实现）。

## 4. 45 个 crate 的命名分层

`crates/` 下 45 个 crate 并非平铺，而是按**信任边界 + 生命周期 + 可选依赖**三轴切分。命名本身就携带归属信息：

| 前缀 | 含义 | 代表 crate |
|---|---|---|
| `openshell-cli` / `-server` / `-gateway` / `-tui` | 入口与组合层 | `openshell-gateway` 把一方 compute driver 链入后端无关 registry |
| `openshell-supervisor*` | 可信中介侧 | `-supervisor`、`-supervisor-network`、`-supervisor-process`、`-supervisor-control`、`-supervisor-middleware{,-builtins}` |
| `openshell-sandbox` / `-sandbox-backend` / `-isolation-interface` | 不可信侧与隔离契约 | 无 capability 工作负载启动器、seccomp 中介 I/O |
| `openshell-policy*` | 策略七件套 | `-policy`、`-policy-schema`、`-policy-runtime-interface`、`-policy-cedar{,-schema,-adapter,-runtime}` |
| `openshell-driver*` / `-driver-sdk` / `-driver-launch` | 驱动面 | `-driver-kubernetes`（进程内 compute driver）、`-driver-vault`（凭证驱动） |
| `openshell-crypto` / `-ocsf` / `-otel` / `-core` / `-extension-core` | 横切能力 | `-crypto` 后端中立原语（AWS-LC 实现） |

**归属判读法**：读一个 crate 时先问三个问题——它是否处理不可信输入？它的生命周期由谁启动？它是否引入重量级可选依赖（如 Cedar）。三问的答案基本能定位它在信任图中的位置。

## 5. 两类仓外 crate

并非全部 crate 都在本仓库：

- `openshell-driver-docker`、`-driver-podman`、`-driver-vm`、`-container-runtime` 位于 `desktop` 仓库；
- `openshell-driver-mxc`、`-mxc-boundary` 位于 `windows` 分支。

这解释了为什么仓库内只看到 `-driver-kubernetes` 一种进程内 compute driver：桌面与 Windows 形态作为独立交付面维护，共享同一套 `driver-launch` / `driver-sdk` 契约。

## 6. 阅读顺序建议

1. 先读本页，建立「谁能看见谁」的骨架；
2. 读 [01 - 隔离与内核级强制](01-isolation-enforcement.md)，看沙箱内部实际被限制成什么样；
3. 读 [02 - 策略体系与形式化验证](02-policy-and-proving.md)，看「允许」是如何被表达与证明的；
4. 最后读 [03 - 身份、信任链与凭证不落地](03-identity-and-credentials.md)，补齐通道两端「凭什么互信」。
