---
type: Concept
title: "隔离与内核级强制"
description: "沙箱内的最小权限配置（非 root、零 capability）、Landlock 文件系统约束、seccomp user notification 中介网络、isolation backend RPC 契约与三种传输选择。"
tags: [openshell, isolation, sandbox, landlock, seccomp, capability, nonroot, vsock, isolation-backend]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:35:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:35:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: rfc-isolation
    resource: https://github.com/ai-openshell/openshell/tree/main/rfc/0012-isolation-backend
---

# 隔离与内核级强制

OpenShell 的隔离主张可以压缩成一句话：**沙箱里的进程即使被完全攻陷，它也「没有能力」做越权的事**。这句话由四层配置共同支撑，缺一层就退化为「约定」。

## 1. 第一层：身份与能力归零

| 配置 | 取值 | 作用 |
|---|---|---|
| 运行身份 | 单一非 root 用户 | 不触发任何需要 root 的路径 |
| Linux capabilities | 空集 | 无法 `mount`、`ptrace`、改网络栈、加载模块 |
| 进程模型 | 无特权守护进程、无 setuid 辅助程序 | 不存在「提权入口」 |

这一步的价值在于**把攻击面从「可能提权」变成「结构上无法提权」**。后续 Landlock 与 seccomp 才是在这个基线上继续收缩。

## 2. 第二层：Landlock 约束文件系统

Landlock 是 Linux 的**非特权 LSM**：进程对自己施加不可撤销的访问限制，限制覆盖自身及全部后代。

OpenShell 的使用方式是把策略中的文件系统部分**派生**为 Landlock 规则集：

- 允许读的路径树（如运行时库、只读挂载点）；
- 允许写的路径树（如工作目录、临时目录）；
- 其余一律拒绝，且**拒绝是内核态判定**，不经过任何用户态代码。

需要注意的边界：

- Landlock 约束的是**路径可达性**，不约束文件内容语义；
- 它只能收缩、不能扩张，因此「派生漏了一条路径」会表现为功能不可用（可见失败），而不是静默放行——这是它作为安全机制的重要性质。

## 3. 第三层：seccomp user notification 中介网络

网络侧不走「容器内 iptables」，而是用 **seccomp user notification**：

1. 沙箱进程发起网络相关系统调用（如 `connect`）；
2. seccomp 过滤器拦截该调用，把控制权交给沙箱外的中介进程；
3. 中介进程向 supervisor 询问「这条连接是否被允许」（携带策略求值结果）；
4. 允许则放行、拒绝则返回错误。

这条链的关键性质：**策略检查点在沙箱外**。沙箱内代码即使替换掉自己的 HTTP 客户端、清空代理环境变量、直接写 syscall，也无法跳过第 2 步——因为拦截发生在系统调用边界，而非库边界。

## 4. 第四层：Isolation Backend 契约

不同隔离后端（轻量容器、MicroVM、Windows MXC）能力不同，OpenShell 用一层 RPC 契约把它们统一：

- `crates/openshell-isolation-interface`：定义 Isolation Backend 的 RPC **契约数据与校验**（纯数据，不含实现）；
- `crates/openshell-sandbox-backend`：提供该 RPC 的**客户端实现**与 Sandbox Protocol；
- 后端实现按形态分散：`openshell-driver-kubernetes` 在仓内，`-driver-docker` / `-driver-podman` / `-driver-vm` 在 `desktop` 仓库，`-driver-mxc` 在 `windows` 分支。

**契约与实现分离**的好处是：新增后端不需要触碰策略、凭证、审计三条主链路，只需满足契约。

## 5. 传输选择与隔离强度的关系

| 传输 | 形态 | 隔离强度来源 |
|---|---|---|
| Unix socket | 同宿主机容器 | 命名空间 + cgroup + LSM；共享内核 |
| TCP | Kubernetes Pod 间 | 网络策略 + Pod 隔离；共享内核 |
| vsock | MicroVM | 硬件虚拟化边界；**不共享内核** |

**共享内核与不共享内核是量级差异**：前两者依赖内核无漏洞，后者把内核漏洞的影响面限制在单个 VM 内。选择后端时应把这一点写进威胁模型，而不是只看启动延迟。

## 6. 常见误区

- **误区一：把「容器」当作隔离等价物**。容器提供命名空间与 cgroup，但共享内核；OpenShell 的隔离主张依赖额外三件事（能力归零、Landlock、seccomp 中介），容器本身不自动具备。
- **误区二：以为 seccomp 只用于「减少 syscall 攻击面」**。在 OpenShell 里它承担的是**中介点**角色：拦截的目的是把决策权交给沙箱外的策略引擎。
- **误区三：以为 Landlock 可以动态放宽**。Landlock 的限制对已施加的进程不可撤销；策略热更新作用于新的沙箱或新的规则代际，而非回溯修改既有进程的规则集。

## 7. 与策略层的关系

本页描述的是**执行侧**。策略如何书写、如何被证明「只授予了必要访问」，见 [02 - 策略体系与形式化验证](02-policy-and-proving.md)；沙箱与 supervisor 之间「凭什么互信」，见 [03 - 身份、信任链与凭证不落地](03-identity-and-credentials.md)。
