---
type: Concept
title: "身份、信任链与凭证不落地"
description: "SPIFFE ID 映射与 claim 解析、SPIRE Broker 签发的 sandbox JWT-SVID、bootstrap 的 mTLS bundle 与 auth token 存储、OIDC 刷新、credential driver 三种后端与端点级凭证注入。"
tags: [openshell, identity, spiiffe, spire, jwt-svid, mtls, oidc, credential-driver, vault, kubernetes-secrets]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:45:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:45:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: docs-providers
    resource: https://github.com/ai-openshell/openshell/tree/main/docs/how-it-works/providers
---

# 身份、信任链与凭证不落地

OpenShell 里有两种「凭证」，必须分开讨论：

- **身份凭证**：证明「我是哪个 sandbox」，用于建立 Sandbox Protocol 通道；
- **业务凭证**：访问外部 API 所需的 token / 密钥，**从不进入沙箱**。

## 1. 身份链：SPIFFE / SPIRE / JWT-SVID

| 组件 | crate | 职责 |
|---|---|---|
| SPIFFE ID 映射 | `openshell-spiffe` | 把沙箱身份映射为 SPIFFE ID，解析 claim |
| SPIRE Broker 客户端 | `openshell-spire` | 向 Broker 请求签发与校验**稳定的 sandbox JWT-SVID** |
| 引导与存储 | `openshell-bootstrap` | Gateway 注册元数据、auth token 存储、mTLS bundle 存储 |
| 扩展身份 | `openshell-extension-core` | 扩展身份、JWT claims、bearer token 轮转、TLS 传输原语 |

「稳定」是关键词：JWT-SVID 在沙箱生命周期内保持同一身份，避免「每次刷新换来一个新主体」导致审计记录分裂。

```{admonition} 三层信任的叠加顺序
:class: note

1. **传输层**：TLS，服务端证书来自 mTLS bundle；
2. **主体层**：sandbox JWT-SVID，声明「我是 sandbox X」；
3. **会话层**：Gateway 会话，绑定该主体的策略与配额。

三者任一缺失，通道就无法建立——这是「双向确认」而非「单向认证」的设计。
```

## 2. 业务凭证：最后一跳注入

事实约束：**agent 进程不持有真实凭证**；supervisor 仅对发往已批准端点的请求注入真实凭证。

实现要点：

1. 沙箱发起请求时携带的是**占位**（placeholder），而非真实 token；
2. supervisor 在 `openshell-supervisor-network` 中完成策略求值（网络域 + 凭证域）；
3. 求值通过后，在**即将出网的那一跳**把占位替换为真实凭证；
4. 真实凭证始终只存在于 supervisor 进程的内存中，且按端点清单受限。

这条设计的收益是：**凭证可见范围 = 端点清单**。端点清单可以作为静态台账被审计、被 prover 读取（`policy-cedar-adapter` 的端点清单）、被纳入变更评审。

## 3. credential driver：凭证从哪来

`credential driver` 负责「如何取得业务凭证」，与「如何注入」解耦。仓内三种进程内实现：

| crate | 后端 | 典型场景 |
|---|---|---|
| `openshell-driver-kubernetes-secrets` | Kubernetes Secrets | 已在 K8s 内、以 Secret 为凭证真源 |
| `openshell-driver-vault` | HashiCorp Vault | 需要动态凭证、租约与轮转 |
| `openshell-driver-db-credstore` | 数据库式凭证库 | 已有自建凭证库、需集中托管 |

配套还有 `openshell-credential-issuer`：负责存储、刷新执行/恢复/调度、类型化 secret owner 与 driver 传输。也就是说「取凭证」「刷新凭证」「把凭证交给需要它的组件」是三件被显式拆分的事。

## 4. OIDC 与 SDK 侧的身份

`openshell-sdk`（异步 Rust Gateway 客户端）承担 gRPC/TLS、**OIDC refresh** 与 edge tunnel；它被 CLI、TUI 与 `@openshell/sdk` 共同消费。这意味着**控制面访问的身份**（人/CI 的身份）与**沙箱的身份**（SPIFFE）是两套体系：

| 主体 | 认证手段 | 访问对象 |
|---|---|---|
| 人 / CI | OIDC token（经 SDK 刷新） | Gateway 控制面 API |
| 沙箱 | SPIFFE JWT-SVID + mTLS | Sandbox Protocol 通道 |

混用会导致审计主体错位——例如把「人的 OIDC 身份」当作沙箱身份记录，事故复盘时就无法区分「人授权的操作」与「沙箱自主发起的操作」。

## 5. 常见反模式

- **把 secret 写进镜像或环境变量**：一旦进入不可信进程，任何日志/栈回溯/子进程继承都会扩大暴露面。
- **在沙箱内设置 `HTTP_PROXY` 就以为完成了出网管控**：环境变量可被清空，必须在内核 syscall 边界拦截。
- **用长期静态 token 替代动态凭证**：轮转能力缺失时，撤销只能靠停机。
- **在 OCSF message 中记录凭证或查询参数**：日志即泄漏面，日志纪律见 [04 - 可观测性](04-observability.md)。

## 6. 与其它篇章的关系

- 身份链服务于 [00 - 四层信任边界](00-architecture.md) 中「沙箱 ↔ supervisor 唯一通道」的双向确认；
- 凭证域是 [02 - 策略体系](02-policy-and-proving.md) 四域之一，prover 的「新主机 + 凭证」风险类别即建立在本页的端点清单之上；
- 注入点的每次决策都会产生 OCSF 事件，见 [04 - 可观测性](04-observability.md)。
