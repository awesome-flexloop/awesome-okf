---
type: Example
title: "从零跑通：安装、创建沙箱与观察事件"
description: "在 Linux 或 Apple Silicon macOS 上安装 OpenShell、创建默认沙箱、进入沙箱安装 agent、并在网关侧观察网络决策事件的最小闭环，附 6 项验收检查。"
tags: [openshell, quickstart, install, sandbox, agent, ocsf, verification]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T11:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T11:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: upstream-readme
    resource: https://github.com/ai-openshell/openshell
  - id: facts-ledger
    resource: /facts.md
---

# 从零跑通：安装、创建沙箱与观察事件

本示例的目标不是「把 agent 用起来」，而是**用最短路径看到治理机制在动作**：沙箱被创建、进程被限制、出网被判定、事件被记录。

```{admonition} 前置条件
:class: note

平台为 Linux 或 Apple Silicon macOS；Windows 走 WSL2（实验路径，经 Microsoft MXC，见 [05 - 扩展面、部署形态与发布节奏](../concepts/05-extensibility-and-deployment.md)）。需要能拉取容器镜像与出网访问安装脚本。
```

## 第 1 步：安装

```bash
curl -LsSf https://raw.githubusercontent.com/ai-openshell/openshell/main/install.sh | sh
```

安装完成后确认 CLI 可用：

```bash
openshell --version
```

**验收点 1**：`openshell` 可执行、版本号可打印。若版本与你的 Gateway 不一致，先对齐版本（SDK 与 Gateway 须同版本，CLI 同理）。

## 第 2 步：创建沙箱

```bash
openshell sandbox create --name demo
```

默认镜像是**不含 agent 的最小 Ubuntu**。这一点很重要：OpenShell 不预设你用哪个 agent，沙箱提供的是「受限的执行环境」，agent 由你自己装入。

**验收点 2**：沙箱创建成功，状态为运行中；`demo` 出现在沙箱列表中。

## 第 3 步：确认隔离已生效

进入沙箱后逐项核对：

```bash
id            # 应为非 root 用户
cat /proc/self/status | grep -i cap   # CapEff 应为 0
```

**验收点 3**：运行身份非 root，且有效 capability 集合为空。若 `CapEff` 非零，说明隔离层未按预期施加，后续策略与审计均不可信。

## 第 4 步：安装一个 agent

在沙箱内按你选用的 agent 的官方方式安装（例如通过包管理器或脚本）。需要联网时，请求会经过 Sandbox Protocol 通道，并由 supervisor 做策略求值。

**验收点 4**：agent 能完成一次**被允许**的联网动作（如拉取依赖），且该动作在网关侧产生一条网络决策事件。

## 第 5 步：观察决策事件

在网关侧读取事件流，定位刚才那条出网记录，核对三个字段：

| 字段 | 期望 |
|---|---|
| 事件类别 | 网络决策类（`NetworkActivityBuilder` 产出） |
| 决策结果 | 允许 |
| `firewall_rule_at_generation` | 非空，且与当前生效的策略代际一致 |

**验收点 5**：事件存在、结果为允许、带代际号。

## 第 6 步：验证拒绝路径

尝试一次**未被策略允许**的出网（例如访问一个不在允许清单中的主机）：

**验收点 6**：请求失败，且网关侧产生一条**拒绝**类决策事件；事件中不含凭证、查询参数等敏感内容。

拒绝路径与允许路径必须成对验证——只测允许，无法证明策略真的在拦截。

## 完整验收清单

| # | 检查项 | 通过判据 |
|---|---|---|
| 1 | CLI 可用 | `openshell --version` 有输出，版本与 Gateway 对齐 |
| 2 | 沙箱创建 | `demo` 处于运行中 |
| 3 | 隔离生效 | 非 root + `CapEff` 为 0 |
| 4 | 允许路径 | agent 完成一次联网动作 |
| 5 | 事件可读 | 决策事件存在、允许、带 generation |
| 6 | 拒绝路径 | 越权请求失败 + 拒绝事件 |

## 常见问题

| 现象 | 排查方向 |
|---|---|
| 安装脚本执行失败 | 网络可达性；是否有本地代理；平台是否在支持矩阵内 |
| 沙箱起不来 | compute driver 是否可用；镜像是否可拉取；资源是否足够 |
| agent 装不上 | 该安装动作需要出网，检查策略是否允许对应主机与包源 |
| 看不到事件 | 事件出口配置；是否被 supervisor 统一出口接管（禁止直调 `ocsf_emit!`） |
| 请求全部被拒 | 策略未包含目标主机；或 CNI 未强制 `NetworkPolicy`（K8s 场景） |

## 下一步

跑通最小闭环后，建议立刻做一次策略变更走查，把「证明 → 评审 → 灰度 → 对账」的链路走一遍：[示例二：策略变更评审](02-policy-review.md)。
