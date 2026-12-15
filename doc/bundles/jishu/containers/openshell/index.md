---
type: bundle
title: "OpenShell —— AI Agent 安全运行时"
description: "OpenShell（Apache-2.0）是面向自主 AI agent 车队的私有安全运行时：内核级沙箱强制、单一中介网络通道、凭证不落地、策略变更形式化验证。本知识包为其中文源码与文档教程。"
tags: [openshell, ai-agent, sandbox, isolation, policy, cedar, landlock, seccomp, spiiffe, ocsf, kubernetes, rust]
sources:
  - id: upstream-repo
    resource: https://github.com/ai-openshell/openshell
    title: OpenShell 上游仓库（Apache-2.0）
  - id: upstream-docs
    resource: https://docs.nvidia.com/openshell/latest
    title: OpenShell 官方文档站
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:00:00+08:00 }
status: stable
stale_after: 2027-06-14
okf_version: "0.2"
---

# OpenShell 知识库

本知识包是 [OpenShell](https://github.com/ai-openshell/openshell)（Apache-2.0）——面向自主 AI agent 车队（fleets）的私有安全运行时——的系统化中文教程。OpenShell 已加入 CNCF，开发活动位于 `ai-openshell/openshell`；本知识包基于该仓库的参考检出（README、AGENTS.md、`docs/`、`proto/`、`rfc/`、`Cargo.toml` 与 `crates/` 目录结构）逐文件核验生成，共登记 40 条可追溯事实（[facts.md](facts.md)）。

OpenShell 把「agent 能做什么」从提示词层面的约定，下沉为两层可机检的治理机制：一是**内核级强制**——每个 agent 运行在隔离沙箱内，文件访问与系统调用由内核控制，每条网络连接在离开沙箱前经过策略检查，agent 始终看不到真实凭证，凭证只在发往已批准端点的请求上被注入；二是**形式化验证的策略变更**——策略变更在获批之前先做形式化验证，标出该变更将新授予的风险性访问（可达新主机并使用凭证、新增 API 方法等），交由人工复核。

## 架构与安全篇（concepts/）

* [00 - 四层信任边界与进程拓扑](concepts/00-architecture.md) —— Gateway 控制面、compute driver 供应、sandbox 工作负载、supervisor 可信侧；OpenShell Sandbox Protocol 单连接多流；45 个 crate 的分层归属与命名规律。
* [01 - 隔离与内核级强制](concepts/01-isolation-enforcement.md) —— 单一非 root 身份、零 Linux capability、Landlock 文件系统约束、seccomp user notification 中介网络、isolation backend RPC 与 unix socket / TCP / vsock 三种传输选择。
* [02 - 策略体系与形式化验证](concepts/02-policy-and-proving.md) —— 文件系统 / 网络 / 进程 / 凭证四域约束；`policy` → `policy-schema` → `policy-runtime-interface` → `policy-cedar*` 四层；派生至 Landlock / L7 / DNS；prover 的三类风险标记与 policy generation join。
* [03 - 身份、信任链与凭证不落地](concepts/03-identity-and-credentials.md) —— SPIFFE / SPIRE、sandbox JWT-SVID、mTLS bundle、OIDC 刷新、credential driver（Kubernetes Secrets / Vault / DB credstore）与端点级注入。
* [04 - 可观测性：OCSF、OpenTelemetry 与遥测边界](concepts/04-observability.md) —— OCSF v1.8.0 七类事件与七个 builder、五档 severity、安全发现双发、`firewall_rule_at_generation` 代际 join、匿名遥测的采集边界与三种关闭方式。
* [05 - 扩展面、部署形态与发布节奏](concepts/05-extensibility-and-deployment.md) —— compute driver / credential driver / supervisor middleware / gateway interceptor 四类扩展点；`deploy/` 五种形态；Dev / Pre-release / Stable 三通道与 N-1 支持窗口；四语言 SDK 与版本对齐。

## 实战示例（examples/）

* [01 - 从零跑通：安装、创建沙箱与观察事件](examples/01-quickstart.md) —— 安装脚本、`openshell sandbox create`、默认最小 Ubuntu 镜像、进入沙箱装 agent、在网关侧观察网络决策事件的最小闭环。
* [02 - 策略变更评审：从提案到可追溯上线](examples/02-policy-review.md) —— 策略草案 → prover 差异证明 → 人工复核 → 灰度发布 → 用 OCSF 事件与 policy generation 反向验证的五段评审流程。

## 信源登记簿（references/）

* [信源登记簿](references/index.md) —— 上游仓库、官方文档站与本地参考检出的文件锚点清单，逐条对应 [facts.md](facts.md) 的事实编号。

## 学习与洞察产物

* [事实台账（G1）](facts.md) —— 40 条客观事实，每条附文件路径锚点，可逐条回源复核。
* [洞察集（G2）](insights.md) —— 6 条四元组洞察（现象 / 根因 / 影响 / 建议）。
* [可复用模式（G3）](patterns.md) —— 不可信工作负载安全运行面的七步落地法、5 条反模式与 6 个跨场景迁移。
* [更新日志](log.md) —— 本知识包的生成与修订记录。

## 信任与生命周期说明

* **`status: stable`**：全部内容基于参考检出的实际文件逐条核验，事实条目均带路径锚点，可复现；未采用任何未经检出的外部推断。
* **`stale_after: 2027-06-14`**：OpenShell 处于 0.1.x 快速演进期（发布节奏见 [05 - 扩展面、部署形态与发布节奏](concepts/05-extensibility-and-deployment.md)），半年后需按当时的 Stable 版本重新核对 crate 划分、策略栈分层与发布通道定义。
* **核验链路**：内容文档的 `sources` 字段指向 [references/index.md](references/index.md)；事实条目的路径锚点以参考检出的仓库相对路径书写（如 `Cargo.toml:6`、`crates/`、`docs/how-it-works/policies`），不引用本机绝对路径。
* **边界声明**：本知识包是**教程与架构解读**，不是 OpenShell 的替代文档；命令与 API 细节以官方文档站与 `proto/` 契约为准。

```{toctree}
:hidden:
:maxdepth: 7

concepts/index
examples/index
references/index
facts
insights
patterns
log
```
