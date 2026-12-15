---
type: Concept
title: "扩展面、部署形态与发布节奏"
description: "四类扩展点（compute driver / credential driver / supervisor middleware / gateway interceptor）、deploy 目录五种部署形态、Dev 与 Pre-release 与 Stable 三通道发布及 N-1 支持窗口、四语言 SDK 与版本对齐。"
tags: [openshell, extensibility, driver, middleware, interceptor, helm, kubernetes, release, sdk, support-matrix]
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:55:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:55:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: facts-ledger
    resource: /facts.md
  - id: docs-extensibility
    resource: https://github.com/ai-openshell/openshell/tree/main/docs/extensibility
---

# 扩展面、部署形态与发布节奏

OpenShell 把「可被第三方替换的部分」收敛成四类扩展点，并用 `deploy/` 下的五种形态覆盖从单机到集群的落地。理解这两者，才能判断「我的需求该改哪一层」。

## 1. 四类扩展点

| 扩展点 | 契约位置 | 替换什么 | 典型用例 |
|---|---|---|---|
| **compute driver** | `openshell-driver-launch`（`GetLaunchInfo` / `Configure` + `Deferred` 包装）、`openshell-driver-sdk`（stdin 表读取、启动退出码、分阶段网络信任加载、遥测与准入转换） | 沙箱工作负载「跑在哪、怎么起」 | Docker / Podman / VM / Kubernetes / MXC |
| **credential driver** | 进程内 `CredentialDriver` trait（`-driver-kubernetes-secrets`、`-driver-vault`、`-driver-db-credstore`） | 业务凭证「从哪来、怎么刷」 | Vault 动态凭证、K8s Secret、自建凭证库 |
| **supervisor middleware** | `openshell-supervisor-middleware` + `-builtins` | 在 supervisor 处理链上插入横切逻辑 | 自定义准入、审计增强、限流 |
| **gateway interceptor** | `openshell-gateway-interceptors` + `proto/gateway_interceptor.proto` | gRPC 请求进入业务前的改写与路由 | 多租户路由、配额、请求标注 |

**选择判据**：

- 改「资源从哪来」→ compute driver；
- 改「凭证从哪来」→ credential driver；
- 改「请求/响应怎么被处理」→ middleware 或 interceptor；
- 都不合适（要改策略或隔离语义）→ 不要用扩展点，直接改主链路并走 RFC。

## 2. 两类扩展的形态差异

`compute driver` 有两种承载方式：

- **进程内**：如 `openshell-driver-kubernetes`，作为 crate 链入 gateway 的 registry；
- **进程外**：作为独立进程由 gateway 拉起，通过 `DriverLaunch` 服务通信（`GetLaunchInfo` 获取启动信息、`Configure` 下发配置，`Deferred` 处理延迟就绪）。

进程内的优点是部署简单，缺点是**驱动崩溃会带走 gateway**；进程外则相反。这条权衡在编写自定义驱动时必须先决定。

## 3. deploy/ 五种形态

| 目录 | 形态 | 适用 |
|---|---|---|
| `deploy/docker` | 单机容器 | 开发与演示 |
| `deploy/helm` | Helm Chart | Kubernetes 主路径，含 `server.telemetryEnabled` 等值 |
| `deploy/kube` | 原生 Kubernetes 清单 | 需要自行编排或 GitOps 化 |
| `deploy/openshell-mixin` | 监控混入（mixin） | 告警规则与仪表盘的复用 |
| `deploy/sbom` | 软件物料清单 | 供应链交付与合规 |

```{admonition} Kubernetes 上的硬前提
:class: warning

在 K8s 部署时，CNI **必须真正强制 `NetworkPolicy`**。若 CNI 忽略 NetworkPolicy（部分插件默认放行），「网络域策略」在集群层面就落空了——此时只有 supervisor 代理与 seccomp 中介仍在工作，需在威胁模型中显式声明这一弱化。
```

## 4. 发布节奏：三通道与支持窗口

| 通道 | 版本形态 | 定位 |
|---|---|---|
| Dev | 持续构建 | 跟随 `main`，不承诺接口 |
| Pre-release | `X.Y.Z-pre.N` | 预发布，用于提前验证迁移 |
| Stable | `X.Y.Z` | 生产可用 |

- Stable **每周**打 tag，目标发布日为**周二**；
- 支持窗口为**最新次版本 + N-1**；
- 对 Stable 接口的**破坏性变更**必须以次版本发布，并附通告与迁移说明。

这套制度的实际作用是**让升级窗口可预期**：使用者可以按周为单位规划，而不是遇到事故才升级。0.1.x 阶段另提供 0.1.0 升级指南，说明该版本的隔离原语、扩展面与 API 变化。

## 5. SDK 与版本对齐

| 语言 | 安装 | 约束 |
|---|---|---|
| Python | `uv add openshell` | Python 依赖统一用 `uv` |
| TypeScript | `npm install @ai-openshell/sdk` | — |
| Go | `go get github.com/ai-openshell/sdk-go@vX.Y.Z` | 需显式版本 |
| Rust | `cargo add openshell-sdk --git … --tag <release-tag>` | 按 tag 引入 |

共同约束：**SDK 只连 Gateway，不需要本地 CLI，且必须与 Gateway 同版本**。跨版本混用会产生协议层错误，且错误信息通常不指向版本不匹配，排查成本高。

建议把 SDK 版本与 Gateway 版本**同源管理**：Helm values 中的镜像 tag 与各语言 lockfile 里的 SDK 版本由同一份清单产出，并在 CI 中对不一致直接报错。

## 6. 公共 skills 与贡献者内部 skills

仓库里有两套 skills：

- `skills/`：面向使用者的公共 skills，可经 `npx skills add ai-openshell/openshell` 安装；
- `.agents/skills/`：面向贡献者的内部技能，不对外分发。

这条分离避免了「使用者装了贡献者技能后发现不适用」的困扰。若你要为 OpenShell 写自己的技能，应放在公共集合且不与内部技能同名。

## 7. 贡献纪律要点

| 项 | 要求 |
|---|---|
| 提交信息 | Conventional Commits + DCO `--signoff`，**禁止任何 AI 署名** |
| 许可证头 | 新源文件仅写 `SPDX-License-Identifier: Apache-2.0` |
| Python | 统一 `uv` |
| Docker | 优先 `mise` |
| 加密 | 一律经 `openshell-crypto`（AWS-LC 后端），不直接引第三方加密库 |
| 网络 | TCP 统一走 `openshell_core::net::connect_tcp_nodelay_best_effort`，Clippy 禁裸 `TcpStream::connect` |
| PR 权限 | 无写权限者的 PR 需挂 `state:accepted` 标签 |

## 8. 平台支持矩阵

| 平台 | 状态 | 说明 |
|---|---|---|
| Linux | 支持 | 主路径 |
| Apple Silicon macOS | 支持 | 面向本地开发 |
| Windows + WSL2 | 实验 | 经 Microsoft MXC 走 `windows` 分支 |

gateway 镜像同时提供 `linux/amd64` 与 `linux/arm64`，因此 ARM 服务器与 Apple Silicon 开发机可以共用同一份发布制品。
