---
type: Concept
title: "策略体系与形式化验证"
description: "四域策略约束（文件系统/网络/进程/凭证）、策略栈四层与引擎中立接口、Cedar 到 Landlock/L7/DNS 的派生、policy prover 的三类风险标记与 openshell-prover 的 CI 用法、policy generation 代际 join。"
tags: [openshell, policy, cedar, prover, formal-verification, landlock, l7, dns, generation, policy-as-code]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:40:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:40:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: docs-policies
    resource: https://github.com/ai-openshell/openshell/tree/main/docs/how-it-works/policies
---

# 策略体系与形式化验证

OpenShell 的策略系统解决两个问题：**「允许什么」如何被清晰表达**，以及**「这次变更新允许了什么」如何被机器证明**。前者是策略语言，后者是 prover。

## 1. 四域约束

| 域 | 约束对象 | 执行落点 |
|---|---|---|
| 文件系统 | 路径树读写权限 | Landlock 规则集 |
| 网络 | 目标主机、端口、L7 方法/路径、DNS | seccomp 中介 + supervisor 代理（L7 强制） |
| 进程 | 可执行文件身份、生命周期 | supervisor 进程监控 + 可执行文件身份解析 |
| 凭证 | 哪些端点可以使用哪类凭证 | 代理侧注入点（凭证本体不下发） |

四域是**正交**的：一条请求可能同时受网络域与凭证域约束（「允许访问 A 主机」且「允许在访问 A 时使用凭证 C」）。

## 2. 策略栈四层

| 层 | crate | 职责 | 是否含语义 |
|---|---|---|---|
| 表示层 | `openshell-policy-schema` | YAML/JSON 表示、**有界解析**（防解析放大） | 弱 |
| 契约层 | `openshell-policy-runtime-interface` | 引擎中立的决策类型、请求元数据、快照、分段重载契约 | 无 |
| 引擎层 | `openshell-policy` | 文件系统 / 网络 / 进程约束的通用模型 | 强 |
| 引擎实现 | `openshell-policy-cedar{,-schema,-adapter,-runtime}` | Cedar 校验、派生（Landlock/L7/DNS）、求值；adapter 提供分析、文件系统授权与**端点清单** | 强 |

**为什么要分成四层**：契约层是稳定面（后端与前端都依赖它），引擎层是可替换面（Cedar 只是当前实现），表示层是易变面（语法会演进）。把三者混在一起，任何语法调整都会传导到内核拦截层。

> **feature 约束**：`openshell-policy-cedar` 仅在 `experimental` feature 下被链接进 gateway 与 supervisor。默认构建不含 Cedar 引擎——这是「可选依赖不得污染主链路」的工程表达。

## 3. 从声明到内核：派生（derivation）

策略不是直接被内核读取的。真实路径是：

```
YAML/JSON 策略
  → policy-schema 有界解析
  → policy-cedar 校验（语法 + 语义一致性）
  → 派生：Landlock 规则集 / L7 规则 / DNS 规则
  → 下发到 supervisor 与沙箱中介
  → 运行期求值（决策）
```

**派生器是这套系统里最需要测试的部件**：它决定了「你写的」与「实际生效的」是否一致。派生漏规则通常是安全的（功能失败），派生多规则则是危险的（越权）。因此判据应当写成「派生结果 ⊆ 声明语义」的单向包含断言。

## 4. 形式化验证：prover 做什么

prover 运行在 gateway 内（也以 `openshell-prover` 独立 CLI 形式供 CI 使用），对策略变更做形式化验证，输出**这次变更新授予了哪些风险性访问**。当前建模的风险类别有三：

1. **新主机 + 凭证**：变更后某凭证可被用于访问此前不可达的主机；
2. **新 HTTP 方法**：变更后对既有端点开放了此前禁止的方法（如从只读 `GET` 扩到 `POST`/`DELETE`）；
3. **云元数据端点访问**：变更后可达 `169.254.169.254` 一类元数据地址——这是云上最典型的凭证外泄路径。

```{admonition} prover 的输出是「评审对象」，不是「结论」
:class: warning

prover 通过 ≠ 安全通过。它只覆盖已建模的三类风险；数据外泄的语义风险、业务越权、供应链风险不在其建模范围内。评审模板应显式保留「prover 未覆盖的风险」一栏。
```

## 5. policy generation：让决策可回指

每次策略生效产生一个 **generation**（代际号）。决策类事件记录 `firewall_rule_at_generation` 字段，因此任意一条「允许」都能回指到「当时生效的是哪一版策略」。

这条字段支撑三种取证动作：

- **事故复盘**：把事件按 generation 分组，定位「哪一版策略引入该行为」；
- **策略回滚验证**：回滚后重放同类请求，确认事件不再出现；
- **差异闭环**：把 prover 输出的「新增可达路径」与上线后实际出现的决策事件对账，验证「证明的」与「发生的」一致。

## 6. 策略变更的推荐工作流

| 阶段 | 动作 | 产出 |
|---|---|---|
| 1. 提案 | 写策略草案，标注意图（为什么需要这条访问） | 策略 diff + 意图说明 |
| 2. 证明 | 跑 prover，生成新增可达路径清单 | 机器可读的差异报告 |
| 3. 复核 | 人工逐条批准/驳回新增路径 | 审批记录（含驳回理由） |
| 4. 灰度 | 在小范围沙箱生效，观察决策事件 | generation 号 + 事件样本 |
| 5. 闭环 | 对账「证明的路径」与「实际发生的路径」 | 差异为零的记录 |

完整走查见 [示例二：策略变更评审](../examples/02-policy-review.md)。

## 7. 与隔离层的关系

策略是**声明**，隔离是**强制**。两者必须成对存在：

- 只有策略没有内核强制 → 策略可被绕过；
- 只有内核强制没有策略 → 无法表达业务意图，也无法证明变更的最小性。

隔离层的内核机制见 [01 - 隔离与内核级强制](01-isolation-enforcement.md)。
