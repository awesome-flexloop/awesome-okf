---
type: Concept
title: "可观测性：OCSF、OpenTelemetry 与遥测边界"
description: "OCSF v1.8.0 七类事件与七个 builder、五档 severity、安全发现双发、决策事件 firewall_rule_at_generation 代际 join、schema 校验、OTel 关系，以及匿名遥测的采集边界与三种关闭方式。"
tags: [openshell, observability, ocsf, telemetry, tracing, otel, audit, severity, detection-finding]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:50:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:50:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: docs-observability
    resource: https://github.com/ai-openshell/openshell/tree/main/docs/observability
---

# 可观测性：OCSF、OpenTelemetry 与遥测边界

一个安全运行时的日志能否用于取证，取决于三件事：**结构是否标准化、是否带版本戳、是否禁止记录敏感内容**。OpenShell 三条都做了硬约束。

## 1. 为什么选 OCSF 而不是自定义 JSON

OCSF（Open Cybersecurity Schema Framework）是安全事件的公共 schema。选它的直接收益：

- 事件可被下游 SIEM / 检测规则直接消费，不需要二次映射；
- 字段语义有社区约束，减少「同名不同义」；
- 有官方 JSON Schema，可以做**提交前校验**。

OpenShell 固定 OCSF `v1.8.0`，并把 schema 以 vendored 形式纳入仓库；`openshell-ocsf-validate` 在**测试期**对照该 schema 校验事件，把「结构错误」拦在合并前。

## 2. 七类事件与七个 builder

| 事件类别 | builder | 用途 |
|---|---|---|
| 网络决策 | `NetworkActivityBuilder` | 出网允许/拒绝、目标主机与端口 |
| HTTP / L7 | `HttpActivityBuilder` | 方法、路径、状态码（不含查询参数） |
| SSH 认证 | `SshActivityBuilder` | SSH 会话建立与认证结果 |
| 进程生命周期 | `ProcessActivityBuilder` | 进程启动/退出、可执行文件身份 |
| 安全发现 | `DetectionFindingBuilder` | 告警类事件（与领域事件双发） |
| 配置变更 | `ConfigStateChangeBuilder` | 策略/配置变更记录 |
| 应用生命周期 | `AppLifecycleBuilder` | sandbox / supervisor / gateway 生命周期 |

**只用 `tracing` 的边界**：不适合归入上述七类的内部调试信息走 `tracing`，不伪装成安全事件。这条边界的意义是——**审计事件的完备性不能被「什么都能塞进 OCSF」稀释**。

## 3. 五档 severity

`Informational` / `Low` / `Medium` / `High` / `Critical`。分级不是装饰：下游告警聚合、值班升级、保留期策略都依赖它。约定应当在代码评审中被检查，而不是由实现者临场决定。

## 4. 双发：领域事件 + DetectionFinding

安全发现必须**同时**产出两条事件：

1. 领域事件（如一条被拒绝的网络决策）；
2. `DetectionFinding`（供检测系统消费的标准告警）。

单发的后果是：只发领域事件则检测系统看不到，只发 DetectionFinding 则丢失上下文。双发的代价是**必须保证两条事件同源**——同一 trace、同一 generation、同一时间基准，否则会出现「告警有、证据无」的断链。建议以断言测试固定这一约束。

## 5. 代际 join：`firewall_rule_at_generation`

决策类事件记录 `firewall_rule_at_generation`，从而可与 policy generation 做 join。三种典型查询：

| 问题 | 查询形态 |
|---|---|
| 这条允许是哪个策略版本给的？ | 按 generation 过滤事件，回指策略快照 |
| 回滚后该行为是否消失？ | 对比回滚前后两个 generation 的事件计数 |
| prover 证明的路径是否真的出现？ | 把 prover 报告与 generation 内实际事件对账 |

## 6. 代码级守卫：禁止绕过统一出口

- `openshell-supervisor-network` 内**禁止直接调用** `ocsf_emit!`，必须走 `crate::telemetry::egress_emit!` 或 `emit_decision`。
- `ocsf_emit!()` 本身是**非阻塞且不可 panic** 的——日志路径不能成为可用性风险点。

这两条守卫共同保证：出网相关事件的产生点唯一，不会因为某个模块直接发事件而绕过补充字段（如 generation）。

## 7. 匿名遥测：采集什么、不采集什么

| 采集 | 不采集 |
|---|---|
| 操作类别 | 沙箱名、主机名、路径 |
| 操作计数 | prompt、模型名 |
| — | 凭证、provider 名 |
| — | 用户内容 |

三种关闭方式（可叠加）：

1. 环境变量 `OPENSHELL_TELEMETRY_ENABLED=false`；
2. Helm 值 `server.telemetryEnabled=false`；
3. 编译期移除遥测代码。

```{admonition} 判断「遥测是否合规」的简法
:class: tip

把「不采集」列当作白名单式断言反向使用：任何新增遥测字段，先问「它是否落在这四类之外」。落在之外即需评审，而不是默认放行。
```

## 8. 与其它篇章的关系

- 事件的「真假」取决于策略与隔离是否真的在工作：[01](01-isolation-enforcement.md)、[02](02-policy-and-proving.md)；
- 事件的「主体」来自身份链：[03](03-identity-and-credentials.md)；
- 事件的「产出位置」受扩展面影响：[05 - 扩展面、部署形态与发布节奏](05-extensibility-and-deployment.md)。
