---
type: Insights
title: "洞察集（G2）：OpenShell 的六条结构性洞察"
description: "从四层信任边界、45 crate 切分、策略双轨、凭证不落地、形式化验证左移、审计代际 join 六个角度给出四元组洞察。"
tags: [openshell, insights, trust-boundary, policy, credential, audit, release]
sources:
  - id: facts-ledger
    resource: /facts.md
    title: 事实台账（G1）
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:15:00+08:00 }
verified: { by: "process:seven-concepts-v", at: 2026-12-14T10:15:00+08:00 }
status: stable
stale_after: 2027-06-14
---

# 洞察集（G2）：OpenShell 的六条结构性洞察

本页是 I（洞察）阶段产物。每条洞察采用四元组结构：**现象**（可观测事实，编号回指 [facts.md](facts.md)）→ **根因**（结构层面的成因判断）→ **影响**（对使用方与维护方的后果）→ **建议**（可执行的动作）。

---

## 洞察一：45 个 crate 不是「过度拆分」，而是把信任边界编码进了依赖图

- **现象**：`crates/` 下 45 个 crate（F3），命名呈明显分层：`openshell-{cli,server,gateway}`（入口与组合）、`openshell-{supervisor,supervisor-network,supervisor-process,supervisor-control,supervisor-middleware*}`（可信侧）、`openshell-{sandbox,sandbox-backend,isolation-interface}`（不可信侧与隔离契约）、`openshell-policy*`（策略七件套）、`openshell-driver-*`（驱动）、`openshell-{crypto,ocsf,otel,core}`（横切能力）（F18–F23、F31）。
- **根因**：安全运行时的核心资产是「谁可以链接谁」。把可信侧、不可信侧、策略引擎、驱动分别成 crate，就能用 Cargo 的依赖方向而非代码评审纪律来约束「不可信代码不得直接依赖策略求值实现」。Cedar 引擎仅在 `experimental` feature 下链接（F23）正是这种思路的极端形态：默认构建里干脆不存在这条依赖边。
- **影响**：对维护方，越权依赖会在编译期失败而非在评审中被漏过；对使用方，可以选择性关闭高风险面（如不启用 Cedar），但代价是功能矩阵分裂，文档必须逐一说明 feature 组合的语义。
- **建议**：阅读源码时先看 `Cargo.toml` 的依赖方向图，再读实现；自建同类系统时，先把「不可信侧 crate 不得依赖策略实现 crate」写成 CI 检查，而不是写在贡献指南里。

---

## 洞察二：策略是「双轨」的——声明侧求可读，执行侧求不可绕过

- **现象**：策略栈四层分离（F21）：`policy-schema` 只管 YAML/JSON 的有界解析，`policy-runtime-interface` 定义引擎中立的决策与快照契约，`policy-cedar` 才做校验与「派生」（Landlock 规则、L7 规则、DNS 规则）。运行时真正的拦截落在 Landlock 与 seccomp user notification（F14）。
- **根因**：策略语言必须对人类可读、对工具可分析；而真正阻止越权的必须是内核机制。两者若耦合在同一层，要么策略语言被内核能力倒逼成低表达力，要么内核拦截依赖应用层自觉。OpenShell 用「引擎中立接口 + 引擎特定派生」把二者解耦。
- **影响**：更换策略引擎（Cedar 之外）不需要改动内核拦截层，只需实现新的派生器；反之，内核能力升级（新的 Landlock 特性）也不需要改策略语法。代价是「策略里写的东西」与「内核实际执行的东西」之间存在一层派生，派生正确性成为新的关键缺陷面。
- **建议**：审计策略系统时，把验证重点放在**派生器**而非语法解析器；为每条策略写一条「该策略派生出的内核规则」的对照测试，并纳入 `tests/policy-conformance` 这类一致性测试成员。

---

## 洞察三：凭证不落地是「最后一跳注入」，而非「加密存储后下发」

- **现象**：agent 进程不持有真实凭证，supervisor 只在发往已批准端点的请求上注入（F28）；注入能力与网络强制同处 `openshell-supervisor-network`（F19）；凭证来源由 credential driver 提供（Kubernetes Secrets / Vault / DB credstore，F31）。
- **根因**：只要真实凭证进入不可信进程的地址空间，任何「读取即用」的路径（env、文件、内存 dump、日志）都会成为泄漏面；把注入点外移到可信侧的出网代理，才能让「凭证可见范围」与「请求目的地」绑定。
- **影响**：agent 代码无法直接调用需要凭证的 SDK（必须经代理路径），调试时需要区分「凭据未注入」与「端点未批准」两类失败；对安全评审，凭证可达范围可以被静态枚举成端点清单（`policy-cedar-adapter` 的端点清单，F22）。
- **建议**：把「端点清单」当作凭证治理的主台账：新增端点即新增凭证暴露面，应在评审时与 prover 差异一并审阅；日志纪律上，OCSF message 中禁止记录 secret 与查询参数。

---

## 洞察四：把安全评审左移为「策略变更的形式化差异证明」

- **现象**：policy prover 在 gateway 内运行（F24），标记三类新授予访问（新主机 + 凭证、新 HTTP 方法、云元数据端点，F25），并以独立 CLI 形式供 CI 使用（F26）。
- **根因**：策略是「权限的程序」，人工评审策略 diff 实质上是在脑内做可达性分析，规模化后必然失效。把「这次变更新增了哪些可达路径」编译成机器可核对的差异，评审者只需判断「这些新增是否可接受」。
- **影响**：评审结论从「看起来没问题」变成「新增 N 条可达路径，逐条批准/驳回」，可审计、可回归；但 prover 只覆盖其建模的三类风险，未建模的维度（如数据外泄的语义风险）仍依赖人工。
- **建议**：在 CI 中把 prover 差异作为策略类 PR 的必过门；同时在评审模板中显式保留「prover 未覆盖的风险」一栏，避免把「prover 通过」误读为「安全通过」。

---

## 洞察五：审计事件的价值取决于「能 join 到什么」

- **现象**：事件采用 OCSF v1.8.0（F32），决策事件记录 `firewall_rule_at_generation`（F27），安全发现双发领域事件与 `DetectionFinding`（F35），并有 vendored schema 校验（F32）。
- **根因**：取证问题的本质是「这条行为属于哪一版策略」。若事件只记录「允许/拒绝」，事后无法回答「当时是哪条规则授权的」。把 policy generation 写进事件，等于给每条决策打了版本戳。
- **影响**：事故复盘可以精确到策略代际，做到「回滚策略 → 复现事件 → 验证不再出现」；代价是事件体积与 schema 演进管理成本上升，且必须保证 generation 单调递增且不漏发。
- **建议**：把 generation 写进事件当作硬约束纳入代码评审；对双发事件建立「两条必须同 generation、同 trace」的断言测试，防止领域事件与 DetectionFinding 漂移。

---

## 洞察六：发布节奏本身就是安全属性

- **现象**：三通道发布（Dev / Pre-release / Stable，F38），Stable 每周打 tag、目标周二，支持窗口 N-1，破坏性变更须次版本并附迁移说明；SDK 须与 Gateway 同版本（F40）。
- **根因**：安全运行时的升级窗口越模糊，用户越倾向于长期停留在旧版本，而旧版本恰恰缺少新的隔离原语与策略校验。把「可预期的小步升级」制度化，是用工程节奏换取补丁落地率。
- **影响**：用户可以规划升级窗口；但「SDK 与 Gateway 同版本」把版本对齐的责任推给了使用方，跨版本混用会产生难以诊断的协议错误。
- **建议**：部署时把 Gateway 与全部 SDK 版本钉在同一份清单里（如 Helm values 与各语言 lockfile 同源），并在 CI 中对「SDK 版本 ≠ Gateway 版本」直接报错。

---

## 洞察之间的结构关系

| 洞察 | 治理机制 | 主要代价 |
|---|---|---|
| 一、crate 切分 | 依赖图即信任边界 | feature 组合矩阵膨胀 |
| 二、策略双轨 | 可读声明 + 内核强制 | 派生器成为关键缺陷面 |
| 三、凭证不落地 | 最后一跳注入 | agent 不能直连需凭证的 SDK |
| 四、形式化验证 | 变更前差异证明 | 只覆盖已建模的风险维度 |
| 五、审计代际 join | 事件版本戳 | generation 必须单调且不漏 |
| 六、发布节奏 | 可预期小步升级 | 版本对齐责任在使用方 |

六条洞察共同指向同一取向：**把安全约束从「约定」搬到「机制」，并让每个机制都留下可机器复核的证据**。这一取向的可复用形态见 [可复用模式（G3）](patterns.md)。
