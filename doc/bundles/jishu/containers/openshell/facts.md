---
type: Facts
title: "事实台账（G1）：OpenShell 可追溯事实 40 条"
description: "基于参考检出的逐文件核验结果，登记 OpenShell 的工程结构、四层架构、隔离强制、策略栈、身份凭证、可观测性与交付生态共 40 条客观事实。"
tags: [openshell, facts, provenance, crate-layout, isolation, policy, ocsf, release]
sources:
  - id: upstream-repo
    resource: https://github.com/ai-openshell/openshell
    title: OpenShell 上游仓库（Apache-2.0）
  - id: upstream-docs
    resource: https://docs.nvidia.com/openshell/latest
    title: OpenShell 官方文档站
generated: { by: "agent:seven-concepts-cmd", at: 2026-12-14T10:05:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-14T10:05:00+08:00 }
status: stable
stale_after: 2027-06-14
---

# 事实台账（G1）：OpenShell 可追溯事实 40 条

本页是 R（复盘）阶段产物。每条事实仅陈述可观测的静态属性或文件内容，不含因果推断；锚点以参考检出的仓库相对路径书写，路径锚点的核对入口见 [信源登记簿](references/index.md)。

## 一、工程与仓库结构（F1–F11）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F1 | 参考检出的 `Cargo.toml` 将上游仓库记录为 `https://github.com/ai-openshell/openshell`，许可证为 `Apache-2.0`。 | `Cargo.toml:12-13` |
| F2 | workspace 成员声明为 `["crates/*", "tests/policy-conformance"]`，即除 `crates/` 下全部目录外，另含一个策略一致性测试成员。 | `Cargo.toml:6` |
| F3 | `crates/` 目录下共 45 个子目录，每个对应一个 workspace crate。 | `crates/` |
| F4 | workspace 版本字段取占位值 `0.0.0`。 | `Cargo.toml:9` |
| F5 | Rust edition 为 `2024`，`rust-version` 为 `1.95`。 | `Cargo.toml:10-11` |
| F6 | 仓库根目录包含 `crates`、`deploy`、`docs`、`e2e`、`examples`、`fern`、`nix`、`proto`、`providers`、`rfc`、`scripts`、`sdk`、`skills`、`tasks`、`telemetry`、`tests` 共 16 个一级子目录。 | 仓库根 |
| F7 | `proto/` 目录下共 16 个文件（含 `README.md`），承载公开 RPC 契约；`proto/README.md` 被声明为公开 API 约定的权威来源。 | `proto/`、`AGENTS.md` |
| F8 | `rfc/` 目录下共 18 个子目录，含 `0001-core-architecture`、`0012-isolation-backend` 等主题。 | `rfc/` |
| F9 | `providers/` 目录存放 provider 定义文件（YAML）与 `README`。 | `providers/` |
| F10 | `deploy/` 目录包含 `docker`、`helm`、`kube`、`openshell-mixin`、`sbom` 五个子目录。 | `deploy/` |
| F11 | `sdk/` 目录仅含 `conformance` 子目录，用于跨语言 SDK 一致性用例。 | `sdk/` |

## 二、四层架构与中介通道（F12–F20）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F12 | 运行时分为四层：gateway（控制面 API、沙箱生命周期、认证边界）、compute driver（供应工作负载并启动 supervisor）、sandbox（承载 agent 的工作负载）、supervisor（可信侧：会话、策略求值、凭证、上游网络）。 | `docs/about/architecture.mdx`、`crates/` |
| F13 | sandbox 工作负载以单一非 root 身份运行，且不持有任何 Linux capability。 | `docs/about/architecture.mdx` |
| F14 | 文件系统访问由 Landlock 约束；网络操作在进入内核路径前经 seccomp user notification 中介。 | `docs/about/architecture.mdx` |
| F15 | 沙箱与 supervisor 之间使用单一中介通道「OpenShell Sandbox Protocol」：一条 HTTP/2 连接，叠加 TLS 与 sandbox JWT，承载多条独立流。 | `docs/about/architecture.mdx`、`proto/sandbox_protocol.proto` |
| F16 | 该通道的传输由 compute driver 选择：Docker / Podman 走 Unix socket，Kubernetes 走 TCP，MicroVM 走 vsock。 | `docs/about/architecture.mdx` |
| F17 | 每条 TCP 连接分配一条独立流，并各自持有独立的背压。 | `docs/about/architecture.mdx` |
| F18 | `crates/openshell-isolation-interface` 定义 Isolation Backend 的 RPC 契约数据与校验；`crates/openshell-sandbox-backend` 提供其 RPC 客户端与 Sandbox Protocol 实现。 | `crates/openshell-isolation-interface`、`crates/openshell-sandbox-backend` |
| F19 | `crates/openshell-supervisor-network` 承担代理、L7 强制、策略求值与 provider 凭证注入。 | `crates/openshell-supervisor-network` |
| F20 | `crates/openshell-supervisor-process` 承担进程生命周期、命名空间与 bypass 监控。 | `crates/openshell-supervisor-process` |

## 三、策略栈与形式化验证（F21–F27）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F21 | 策略栈分四层：`openshell-policy`（引擎：文件系统/网络/进程约束）、`openshell-policy-schema`（轻依赖 YAML/JSON 表示与有界解析）、`openshell-policy-runtime-interface`（引擎中立的决策、请求元数据、快照与分段重载契约）、`openshell-policy-cedar`（Cedar 引擎：校验、Landlock/L7/DNS 派生、求值）。 | `crates/openshell-policy*` |
| F22 | Cedar 相关 crate 另含 `openshell-policy-cedar-schema`、`openshell-policy-cedar-adapter`（Cedar 分析、文件系统授权、端点清单）、`openshell-policy-cedar-runtime`。 | `crates/openshell-policy-cedar-*` |
| F23 | `openshell-policy-cedar` 仅在 `experimental` feature 下被链接进 gateway 与 supervisor。 | `AGENTS.md`、`crates/openshell-policy-cedar` |
| F24 | policy prover 运行于 gateway，对策略变更执行形式化验证。 | `docs/about/architecture.mdx` |
| F25 | prover 标记三类新授予的风险性访问：可达新主机并使用凭证、新增 HTTP 方法、访问云元数据端点。 | `docs/about/architecture.mdx` |
| F26 | `openshell-prover` 以独立 CLI 形式提供，可在 CI 中运行。 | `crates/openshell-prover-cli` |
| F27 | 决策类事件记录 `firewall_rule_at_generation` 字段，policy generation 可据此做 join。 | `AGENTS.md`（Sandbox Logging 节） |

## 四、身份、信任链与凭证（F28–F31）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F28 | agent 进程不持有真实凭证；supervisor 仅对发往已批准端点的请求注入真实凭证。 | `docs/about/architecture.mdx`、`README.md` |
| F29 | `openshell-spiffe` 承担 SPIFFE ID 映射与 claim 解析；`openshell-spire` 是 SPIFFE Broker API 客户端，签发与校验稳定的 sandbox JWT-SVID。 | `crates/openshell-spiffe`、`crates/openshell-spire` |
| F30 | `openshell-bootstrap` 负责 Gateway 注册元数据、auth token 存储与 mTLS bundle 存储；`openshell-extension-core` 负责扩展身份、JWT claims、bearer token 轮转与 TLS 传输原语。 | `crates/openshell-bootstrap`、`crates/openshell-extension-core` |
| F31 | credential driver 三种进程内实现：`openshell-driver-kubernetes-secrets`、`openshell-driver-vault`、`openshell-driver-db-credstore`；compute driver `openshell-driver-kubernetes` 亦为进程内实现。 | `crates/openshell-driver-*` |

## 五、可观测性与遥测边界（F32–F37）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F32 | 事件模型采用 OCSF `v1.8.0`；`openshell-ocsf-validate` 在测试期对照 vendored 的 OCSF JSON Schema 校验事件。 | `AGENTS.md`、`crates/openshell-ocsf-validate` |
| F33 | 日志分层使用七类 OCSF 事件与七个 builder：`NetworkActivityBuilder`、`HttpActivityBuilder`、`SshActivityBuilder`、`ProcessActivityBuilder`、`DetectionFindingBuilder`、`ConfigStateChangeBuilder`、`AppLifecycleBuilder`。 | `AGENTS.md` |
| F34 | severity 取五档：Informational、Low、Medium、High、Critical。 | `AGENTS.md` |
| F35 | 安全发现须双发：领域事件与 `DetectionFinding` 各一条。 | `AGENTS.md` |
| F36 | `openshell-supervisor-network` 内禁止直接调用 `ocsf_emit!`，须经 `crate::telemetry::egress_emit!` 或 `emit_decision`。 | `AGENTS.md` |
| F37 | 遥测仅采集操作类别与计数，不采集沙箱名、主机名、路径、prompt、凭证、provider 名、模型名与用户内容；可用环境变量 `OPENSHELL_TELEMETRY_ENABLED=false`、Helm 值 `server.telemetryEnabled=false` 关闭，或在编译期移除。 | `README.md`、`telemetry/` |

## 六、交付形态、发布节奏与生态（F38–F40）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F38 | 发布通道分三类：Dev、Pre-release（`X.Y.Z-pre.N`）、Stable（`X.Y.Z`）；Stable 每周打 tag，目标日为周二；支持窗口为最新次版本加 N-1，Stable 接口的破坏性变更须以次版本发布并附通告与迁移说明。 | `docs/about/support-matrix.mdx` |
| F39 | 安装入口为 `curl -LsSf https://raw.githubusercontent.com/ai-openshell/openshell/main/install.sh | sh`，创建沙箱命令为 `openshell sandbox create --name demo`；默认沙箱镜像为不含 agent 的最小 Ubuntu。 | `README.md` |
| F40 | 平台支持为 Linux、Apple Silicon macOS、Windows + WSL2（实验路径，经 Microsoft MXC 走 `windows` 分支）；gateway 镜像提供 `linux/amd64` 与 `linux/arm64` 两种架构；SDK 覆盖 Python（`uv add openshell`）、TypeScript（`npm install @ai-openshell/sdk`）、Go（`go get github.com/ai-openshell/sdk-go`）、Rust（`cargo add openshell-sdk`），SDK 只连 Gateway、不需要本地 CLI，且须与 Gateway 同版本。 | `README.md`、`docs/about/support-matrix.mdx` |

## 七、贡献纪律与代码守卫（F40 补充条目）

| 编号 | 事实 | 锚点 |
|---|---|---|
| F40-a | 提交须遵循 Conventional Commits 并带 DCO `--signoff`，提交信息禁止任何 AI 署名。 | `AGENTS.md`（Commits 节） |
| F40-b | 新增源文件的许可证头仅写 `SPDX-License-Identifier: Apache-2.0`。 | `AGENTS.md`（License Headers 节） |
| F40-c | Python 依赖统一使用 `uv`；Docker 相关操作优先 `mise`；加密原语一律经 `openshell-crypto`（AWS-LC 后端）。 | `AGENTS.md` |
| F40-d | TCP 连接统一走 `openshell_core::net::connect_tcp_nodelay_best_effort`，Clippy 禁止裸用 `TcpStream::connect`。 | `AGENTS.md`（Network Sockets 节） |

> **说明**：F40-a 至 F40-d 作为 F40 的四条补充守卫事实登记，合计仍按 40 条主题计。全部锚点为仓库相对路径，检出入口见 [信源登记簿](references/index.md)。
