---
okf_version: "0.2"
type: bundle-index
title: microsandbox —— 本地优先 microVM 沙箱运行时
description: 面向不可信负载的 local-first microVM 运行时：每沙箱独立内核、无守护进程、OCI 兼容、Fork/Snapshot 复用，以三条 wire 协议与 generation 抬代法维持多语言 SDK 与多版本 CLI 的兼容面
tags: [microsandbox, microVM, 沙箱, Rust, KVM, WHP, OCI, 协议版本化, 快照分支, 不可信负载]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
stale_after: "2027-06-14"
status: draft
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/tree/791e45a37241fe8f51c895d2658150e79b5d1b78"
    type: source-code
    title: microsandbox 本地只读检出（未钉 tag，含 README 与 AGENTS.md）
    distance: 1
  - id: S2
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/crates/protocol/VERSIONING.md"
    type: source-code
    title: 双协议版本化规范（帧格式与 generation 8–13）
    distance: 1
  - id: S3
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/docs/getting-started/introduction.mdx"
    type: official
    title: 官方入门文档（定位与用例）
    distance: 1
---

# microsandbox —— 本地优先 microVM 沙箱运行时

> **一句话定位**：microsandbox 是一个 Rust 实现、本地优先（local-first）的 microVM 运行时，用「每个沙箱一台独立 Linux 内核」换取硬件级隔离，同时保留类 Docker 的镜像输入、可编程控制与五种语言的 SDK；它没有守护进程，SDK 直接以子进程方式拉起虚拟机。（F-001、F-002、F-003）

本束是对本地只读检出 `refs/OCI/microsandbox` 的系统化解读，共 7 篇概念文档、2 篇示例文档、3 篇参考文档，全部事实锚定 **F-001 ~ F-066**。该仓库自带 `AGENTS.md`，其「协议形状冻结」「受保护沙箱存储」「双向兼容复核」三节是本束的核心信源，因此本束的解读重心不是 API 用法，而是**它如何把「隔离边界」「协议契约」「凭据权威」三类长期成本关进可机械校验的笼子里**。

**读法建议**：先读第四节五条洞察建立判断力，再按第五节学习路径进入概念文档；若只想快速跑起来，直接跳到 [示例](examples/index.md)。

## 一、它要解决什么问题

AI Agent、用户提交代码、第三方插件、CI 任务、爬虫、开发环境这六类负载有一个共同点：**代码不是自己写的，但运行在自己的机器上**。容器共享宿主内核，一旦逃逸就是全机失守；纯进程级沙箱（seccomp/namespace）面对未知二进制时判据难以穷尽。microsandbox 的选择是把隔离单位提高到虚拟机：每个沙箱一套独立内核、独立文件系统、独立网络边界（F-002），代价是启动与内存开销，收益是攻击面从「内核 syscall 面」收缩为「虚拟化边界 + 少量共享设备」。

它对成本的补偿手段有三条，也是全束反复出现的主线：

| 补偿手段 | 做法 | 依据 |
|---|---|---|
| 启动成本 | microVM 冷启动，官方口径为 M1 上 guest boot 平均 <100 ms | F-007 |
| 重复启动成本 | `msb fork` 从运行态分叉、`msb snap create --full` 做快照、`msb create --from-snapshot` 从快照起 | F-008 |
| 镜像准备成本 | OCI 兼容，可直接用 Docker Hub / GHCR / 任意 registry 的镜像 | F-009 |

## 二、五个核心架构洞察

| 编号 | 洞察 | 一句话 |
|---|---|---|
| **I-1** | 启动预算是平台相关的，不是产品相关的 | 「<100 ms」是 M1 上 guest boot 的口径，跨平台容量规划不能直接引用 |
| **I-2** | 协议形状冻结 + 增量抬代，是多语言 SDK 与多版本 CLI 的组合爆炸解法 | 三条 wire 协议、帧头固定 13 字节、generation 只增不改 |
| **I-3** | 凭据权威必须留在宿主，客户机只是投影 | secrets 永不进入 VM；客户机只能看到 `/.msb` 一个子树 |
| **I-4** | 去掉守护进程，把生命周期成本转移给调用方 | SDK 直接拉起 microVM，嵌入性好但清理责任外移 |
| **I-5** | 兼容性要按「方向」逐条检查，不能按「版本相等」检查 | 包版本 ≠ launch 协议版本；双向 8 个方向逐项复核 |

五条洞察的完整推导（现象 / 根因 / 影响 / 建议）分别落在对应概念文档的「洞察」小节，事实依据见 [事实锚点索引](references/02-anchor-index.md)。

## 三、三条主线与文档导航

### 3.1 概念文档（7 篇）

| 文档 | 主题 | 事实区间 |
|---|---|---|
| [01 定位与边界](concepts/01-what-is-microsandbox.md) | 它是什么、支撑哪些负载、哪些平台能跑 | F-001 ~ F-007、F-011、F-012 |
| [02 架构分层与 crate 地图](concepts/02-architecture-and-crates.md) | SDK / CLI / runtime / 共享 crate / 客户机 agent 的分层 | F-023 ~ F-026、F-064、F-065 |
| [03 三条 wire 协议与 generation 演进](concepts/03-protocol-and-generations.md) | 帧格式、generation 8–13、六条演进规则 | F-031 ~ F-056 |
| [04 快照、分叉与生命周期](concepts/04-snapshot-fork-and-lifecycle.md) | fork / snapshot / detached / 状态机与命令面 | F-008、F-013、F-015、F-022 |
| [05 受保护存储与凭据收敛](concepts/05-protected-storage-and-secrets.md) | `sbx/guest-state/` → `/.msb`、secrets 不进 VM | F-009 ~ F-010、F-027 ~ F-030 |
| [06 SDK 面与双向兼容](concepts/06-sdk-surface-and-compatibility.md) | 五语言 SDK 形态、兼容地板与 8 方向复核 | F-016 ~ F-022、F-036 ~ F-040 |
| [07 工程规范与校验门](concepts/07-engineering-conventions.md) | 提交规范、Rust 分节、构建签名、六类校验命令 | F-057 ~ F-063 |

### 3.2 示例文档（2 篇）

| 文档 | 内容 |
|---|---|
| [01 CLI 快速上手](examples/01-cli-quickstart.md) | 安装渠道、`msb run/exec/fork/snap/tree` 的完整命令序列 |
| [02 Sandboxfile 与五语言 SDK](examples/02-sdk-and-sandboxfile.md) | YAML 声明式沙箱、TS/Rust/Python/Go/Ruby 最小片段与差异 |

> 两篇示例的代码均取自源码仓库的官方文档，**未在本工作区实跑**：当前环境为 Windows 且不具备 WHP 条件，`msb` 无法真实拉起 microVM。示例的定位是「读懂 API 形状」，不是「可直接粘贴的验证记录」。

### 3.3 参考文档（3 篇）

| 文档 | 内容 |
|---|---|
| [01 信源地图](references/01-source-map.md) | 读过的每份文件、它提供哪类事实、版本未钉死的风险说明 |
| [02 事实锚点索引](references/02-anchor-index.md) | F-001 ~ F-066 逐条摘要与仓库相对路径锚点 |
| [03 术语表](references/03-glossary.md) | microVM、guest/宿主、generation、agentd、relay、快照等术语 |

## 四、可迁移要点（E 阶段萃取）

本束的萃取对象不是「怎么用 microsandbox」，而是**当一个产品同时要满足「强隔离」「多语言 SDK」「多版本共存」「不可信客户机」四件事时，哪些纪律是必需的**。以下 6 步可直接迁移到同类系统（如自研沙箱、插件执行环境、评测机、CI 隔离层）。

1. **先定隔离单位，再谈性能**：把「隔离单位」写成一句话（本仓库是「每个沙箱一台内核」），后续所有性能数字都必须挂在这个单位上比较。混用容器指标与 microVM 指标是最常见的误判源。
2. **把跨进程协议当作已发布契约**：帧头形状、message type、payload 结构一旦跨版本使用，就只能「增量新增 + 抬 generation」，不能改旧形状。为它配快照测试（`schema_snapshot.rs`、`payload_schema_snapshot.rs`），让形状变更加代码即红。
3. **为能力协商留一个显式字段**：新能力上线时，发送方先检查对端协商到的版本，不支持就干净失败；不要在协议里做「尽力而为」的静默降级。
4. **把不可信侧的可见面收成一个子树**：客户机只应看到宿主主动导出的那一个目录（本仓库是 `sbx/guest-state/` → `/.msb`），宿主侧的日志、检查点、磁盘暂存、启动凭据必须在该子树之外。
5. **凭据用「注入」而不是「存放」**：秘密在宿主侧按目标域授权，运行期注入，永不落进不可信侧的持久层。
6. **兼容性按方向枚举，按组合回归**：把「新 SDK ↔ 旧 CLI」「新 CLI ↔ 旧 SDK」「新版本读旧状态」「旧版本遇新状态」等方向逐条列出，每方向一个判定；用「版本相等」代替「协议兼容」是最常见的上线事故来源。

### 四条反模式（来自本仓库明确禁止的做法）

| 反模式 | 为什么错 | 正确做法 |
|---|---|---|
| 把跨切面状态「搭便车」塞进既有消息（如往 `ExecRequest` / `Ready` / `GuestBootstrap` 里加字段） | 一次改动同时影响三条协议与 N 个 SDK | 新增独立 message type，或 generation-gated 的增量契约 |
| 为兼容而恢复「不安全的 legacy fallback」 | 让已经收口的攻击面重新打开，且不会有人再审计它 | 明确拒绝旧状态，让失败可见 |
| 顺手修复历史既定的兼容例外 | 例外本身是已发布事实，改动会把「单点例外」变成「范围不明的兼容裂缝」 | 只登记，不修；确需修复走单独变更 |
| 用包版本号推断 launch 协议版本 | 两者演化节奏不同，相等假设在跨版本混跑时必然破裂 | 协商字段决定行为，包版本只做提示 |

## 五、学习路径建议

1. **建立身份认知**（15 分钟）：[01 定位与边界](concepts/01-what-is-microsandbox.md)，重点看「哪些平台能跑」与启动口径的脚注。
2. **建立结构地图**（20 分钟）：[02 架构分层](concepts/02-architecture-and-crates.md)，把 `sdk/`、`crates/`、`packages/` 三个字母根与职责对上。
3. **读最难的一篇**（40 分钟）：[03 协议与 generation](concepts/03-protocol-and-generations.md)，这一篇决定了你是否能安全改动任何跨进程代码。
4. **理解状态面**（20 分钟）：[04 快照、分叉与生命周期](concepts/04-snapshot-fork-and-lifecycle.md)，把「快照能省什么」与「快照不能省什么」分开。
5. **理解信任边界**（20 分钟）：[05 受保护存储与凭据](concepts/05-protected-storage-and-secrets.md)。
6. **动手前先看示例**（15 分钟）：[示例](examples/index.md) 两篇。
7. **改动前对照规范**（10 分钟）：[07 工程规范与校验门](concepts/07-engineering-conventions.md)，六类校验命令是提交前的硬门。

## 六、骨架判定说明

**一问：本束是否有可复用的架构骨架？** 有。它由「隔离单位 + 三条协议 + 一个导出子树 + 双向兼容矩阵」四块构成，四块之间是约束关系而非并列关系：隔离单位决定协议必须跨进程，跨进程决定形状必须冻结，形状冻结决定兼容必须按方向枚举，而导出子树是前三者在信任边界上的唯一投影。

**二问：骨架是否依赖特定实现？** 不依赖。四块骨架在 Rust 之外同样成立；本束引用的具体 crate 名、generation 号、字节上限只是该实现下的取值。

**结论**：按「锚点束」组织（`concepts/` + `examples/` + `references/` 三层），因为骨架信息密度高、跨文档交叉引用多，单篇 facts 文件会退化为不可检索的长表。

## 七、信任与生命周期说明

- **status 取 `draft` 的原因**：上游自身标注为 beta 软件（F-005），且本束信源是工作检出的当前快照而非固定 tag，行级锚点会随上游提交漂移；本束因此只承诺「文件级锚点 + 结论级摘要」可核，不承诺行号稳定。
- **stale_after 取 2027-06-14 的原因**：协议与兼容矩阵是该仓库变动最快的部分，半年是保守估计；届时若上游 generation 已越过 13，本束第 03 篇必须重读而非修补。
- **核验链路**：全部事实经「读原文 → 摘录 → 编号」三步落进 [事实锚点索引](references/02-anchor-index.md)；概念文档中的每个论断都标注 F 编号，可逐条回源。

```{toctree}
:hidden:
:maxdepth: 7

concepts/index
examples/index
references/index
log
```
