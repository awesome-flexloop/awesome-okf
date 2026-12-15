# 信源登记簿

本目录登记 OpenShell 知识包全部事实的上游来源与文件锚点。原则是「一条事实可回源」：[facts.md](../facts.md) 中每个编号（F1–F40 及 F40-a…F40-d）在本页都有对应的上游信源与仓库相对路径锚点，读者可按锚点直接在上游仓库中定位原文。

## 一、上游信源

| id | 资源 | 类型 | 用途 |
|---|---|---|---|
| `upstream-repo` | https://github.com/ai-openshell/openshell | 源码仓库（Apache-2.0） | 事实核验的主依据；`Cargo.toml` 与目录树形态、`crates/` 划分、`proto/` 契约、`rfc/` 设计文档、`AGENTS.md` 工程纪律均取自该仓库 |
| `upstream-docs` | https://docs.nvidia.com/openshell/latest | 官方文档站 | 概念表述与命令用法的对照信源；本知识包不复制其正文，命令细节以该站与 `proto/` 契约为准 |

## 二、锚点的书写约定

1. 锚点一律写成**上游仓库相对路径**（如 `Cargo.toml:6`、`docs/about/architecture.mdx`、`crates/openshell-policy-cedar`），不写本机绝对路径、不写参考检出的落盘位置——避免把一次性的检出环境固化为长期引用。
2. 行号锚点（`Cargo.toml:6`）用于单行或连续数行即可确认的字段；目录锚点（`crates/`）用于计数类事实，复核时按目录项计数。
3. 带「节」标注的锚点（如 `AGENTS.md`（Sandbox Logging 节））表示该事实取自该文件的小节标题下，复核时以小节为检索起点。

## 三、事实编号 → 文件锚点索引

### 工程与仓库结构（F1–F11）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F1 | `Cargo.toml:12-13` | 读 `license` 与 `repository` 两行 |
| F2 | `Cargo.toml:6` | 读 `members` 数组 |
| F3 | `crates/` | 统计一级子目录数 |
| F4 | `Cargo.toml:9` | 读 `version` 行 |
| F5 | `Cargo.toml:10-11` | 读 `edition` 与 `rust-version` |
| F6 | 仓库根 | 统计一级子目录 |
| F7 | `proto/`、`AGENTS.md` | 统计 `proto/` 文件数；读 `AGENTS.md` 中公开 API 约定条款 |
| F8 | `rfc/` | 统计子目录并抽查主题名 |
| F9 | `providers/` | 列出定义文件与 README |
| F10 | `deploy/` | 统计一级子目录 |
| F11 | `sdk/` | 列出子目录 |

### 四层架构与中介通道（F12–F20）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F12 | `docs/about/architecture.mdx`、`crates/` | 读架构分层小节；对照 crate 命名 |
| F13 | `docs/about/architecture.mdx` | 读身份与能力小节 |
| F14 | `docs/about/architecture.mdx` | 读 Landlock 与 seccomp 小节 |
| F15 | `docs/about/architecture.mdx`、`proto/sandbox_protocol.proto` | 读通道描述 + 读 proto 服务定义 |
| F16 | `docs/about/architecture.mdx` | 读传输选择小节 |
| F17 | `docs/about/architecture.mdx` | 读多流与背压小节 |
| F18 | `crates/openshell-isolation-interface`、`crates/openshell-sandbox-backend` | 读两 crate 的 `src/` 与 crate 描述 |
| F19 | `crates/openshell-supervisor-network` | 读 crate 描述与模块划分 |
| F20 | `crates/openshell-supervisor-process` | 读 crate 描述与模块划分 |

### 策略栈与形式化验证（F21–F27）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F21 | `crates/openshell-policy`、`crates/openshell-policy-schema`、`crates/openshell-policy-runtime-interface`、`crates/openshell-policy-cedar` | 逐个读 crate 描述 |
| F22 | `crates/openshell-policy-cedar-schema`、`crates/openshell-policy-cedar-adapter`、`crates/openshell-policy-cedar-runtime` | 逐个读 crate 描述 |
| F23 | `AGENTS.md`、`crates/openshell-policy-cedar` | 读 `experimental` feature 相关条款与 `Cargo.toml` |
| F24 | `docs/about/architecture.mdx` | 读 prover 小节 |
| F25 | `docs/about/architecture.mdx` | 读三类风险访问枚举 |
| F26 | `crates/openshell-prover-cli` | 读 crate 描述与 bin 定义 |
| F27 | `AGENTS.md`（Sandbox Logging 节） | 读代际 join 字段约定 |

### 身份、信任链与凭证（F28–F31）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F28 | `docs/about/architecture.mdx`、`README.md` | 读凭证不落地小节 |
| F29 | `crates/openshell-spiffe`、`crates/openshell-spire` | 读两 crate 描述 |
| F30 | `crates/openshell-bootstrap`、`crates/openshell-extension-core` | 读两 crate 描述 |
| F31 | `crates/openshell-driver-kubernetes-secrets`、`crates/openshell-driver-vault`、`crates/openshell-driver-db-credstore`、`crates/openshell-driver-kubernetes` | 读四个 driver crate 描述 |

### 可观测性与遥测边界（F32–F37）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F32 | `AGENTS.md`、`crates/openshell-ocsf-validate` | 读 OCSF 版本条款 + 读校验 crate |
| F33 | `AGENTS.md` | 读七类事件与 builder 清单 |
| F34 | `AGENTS.md` | 读 severity 取值清单 |
| F35 | `AGENTS.md` | 读双发条款 |
| F36 | `AGENTS.md` | 读禁止直调 `ocsf_emit!` 条款 |
| F37 | `README.md`、`telemetry/` | 读遥测采集边界与关闭方式 |

### 交付形态、发布节奏与生态（F38–F40）

| 编号 | 文件锚点 | 复核动作 |
|---|---|---|
| F38 | `docs/about/support-matrix.mdx` | 读三通道定义与支持窗口 |
| F39 | `README.md` | 读安装与创建沙箱命令 |
| F40 | `README.md`、`docs/about/support-matrix.mdx` | 读平台矩阵与 SDK 安装方式 |
| F40-a | `AGENTS.md`（Commits 节） | 读提交信息纪律 |
| F40-b | `AGENTS.md`（License Headers 节） | 读许可证头条款 |
| F40-c | `AGENTS.md` | 读工具链选型条款（`uv`、`mise`、`openshell-crypto`） |
| F40-d | `AGENTS.md`（Network Sockets 节） | 读 TCP 连接纪律 |

## 四、概念文档的信源指向

概念与示例文档的 `sources` 字段统一指向本页，再由本页落到具体文件锚点。各文档的主依据如下：

| 文档 | 主依据锚点 |
|---|---|
| [00 - 四层信任边界与进程拓扑](../concepts/00-architecture.md) | `docs/about/architecture.mdx`、`crates/` 目录命名 |
| [01 - 隔离与内核级强制](../concepts/01-isolation-enforcement.md) | `docs/about/architecture.mdx`、`crates/openshell-isolation-interface`、`crates/openshell-sandbox-backend` |
| [02 - 策略体系与形式化验证](../concepts/02-policy-and-proving.md) | `crates/openshell-policy*`、`AGENTS.md`、`docs/about/architecture.mdx` |
| [03 - 身份、信任链与凭证不落地](../concepts/03-identity-and-credentials.md) | `crates/openshell-spiffe`、`crates/openshell-spire`、`crates/openshell-bootstrap`、`crates/openshell-extension-core`、`crates/openshell-driver-*` |
| [04 - 可观测性](../concepts/04-observability.md) | `AGENTS.md`、`crates/openshell-ocsf-validate`、`telemetry/` |
| [05 - 扩展面、部署形态与发布节奏](../concepts/05-extensibility-and-deployment.md) | `deploy/`、`docs/about/support-matrix.mdx`、`README.md`、`AGENTS.md` |
| [01 - 从零跑通](../examples/01-quickstart.md) | `README.md`（安装与创建沙箱） |
| [02 - 策略变更评审](../examples/02-policy-review.md) | `AGENTS.md`、`docs/about/architecture.mdx`（prover）、`docs/about/support-matrix.mdx`（发布通道） |

## 五、复核边界

* 本页只登记**路径锚点**，不复制上游正文；事实陈述见 [facts.md](../facts.md)，解读见 [insights.md](../insights.md) 与 [patterns.md](../patterns.md)。
* 上游处于快速演进期（发布通道定义见 [05 - 扩展面、部署形态与发布节奏](../concepts/05-extensibility-and-deployment.md)），crate 划分与文件位置可能随版本调整；复核时以当时 Stable 版本为准，锚点失效属预期内的版本漂移。
* 本知识包不登记任何本机绝对路径、检出落盘位置或凭证类信息。
