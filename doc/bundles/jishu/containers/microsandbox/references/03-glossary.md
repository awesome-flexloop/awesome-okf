---
type: Reference
title: microsandbox 术语表
description: microsandbox 全束术语的统一释义——microVM、guest/宿主、generation、agentd、relay、fork、snapshot、Sandboxfile、bulk 帧、三条 wire 协议、/.msb、protected_guest_state、兼容地板等
tags: [microsandbox, glossary, 术语, microVM, 协议]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/tree/791e45a37241fe8f51c895d2658150e79b5d1b78"
    title: microsandbox 本地只读检出（未钉 tag）
    distance: 1
---

# microsandbox 术语表

> **用法**：本表按「隔离与运行」「协议与版本」「存储与凭据」「命令与工程」四组排列。每组先给一句话定义，再给「在本仓库中的具体取值」与依据编号；只出现于某一篇的概念会在末列指向该篇。
> 术语的通用含义（如 microVM 的行业定义）与 microsandbox 的具体取值要分开看：前者跨产品成立，后者只对本仓库成立。

## 一、隔离与运行

| 术语 | 定义 | 本仓库的取值 | 依据 |
|---|---|---|---|
| **microVM** | 裁剪到最小设备集的轻量虚拟机，保留硬件虚拟化边界但缩短启动路径。 | 每个沙箱一台独立 Linux 内核；隔离边界落在虚拟化层而非内核 syscall 面。 | F-002 |
| **local-first（本地优先）** | 沙箱在调用方本机运行，不经远端服务中转。 | 定位自述为 local-first microVM 运行时。 | F-001 |
| **宿主（host）** | 运行 microsandbox 与本机进程的一侧，掌握镜像、磁盘、凭据与生命周期。 | 宿主侧承担 journal、checkpoint store、disk staging、launch credentials。 | F-028 |
| **客户机（guest）** | 沙箱内运行的那台虚拟机及其中的进程环境。 | 由 `crates/agentd` 编译出的 musl 静态 agent 在客户机内运行。 | F-026 |
| **无守护进程（no daemon）** | 不驻留长期系统服务，由调用方进程直接拉起运行时。 | SDK 以子进程方式拉起 microVM，因此嵌入性好但清理责任外移。 | F-003 |
| **detached** | 沙箱脱离调用方进程继续存活。 | CLI/SDK 均支持 detached 长期运行。 | F-011 |
| **fork** | 从**运行态**沙箱分叉出新实例，保留内存与进程状态。 | `msb fork`。 | F-008 |
| **snapshot** | 把沙箱状态固化为可复用的持久副本。 | `msb snap create --full` 生成完整快照；`msb create --from-snapshot` 从快照新建。 | F-008 |
| **平台前提** | 能运行 microVM 的硬件与系统条件。 | macOS 需 Apple Silicon；Linux 需 KVM；Windows 需 WHP。 | F-006 |
| **guest boot** | 客户机从启动到可执行工作负载的耗时区间。 | 「平均 <100 ms」特指 M1 上的 guest boot，不是端到端产品时延。 | F-007 |

## 二、协议与版本

| 术语 | 定义 | 本仓库的取值 | 依据 |
|---|---|---|---|
| **wire 协议** | 跨进程边界上实际传输的字节级约定。 | 三条：客机 `agentd`、宿主 `control`、本地 `supervisor`。 | F-031 |
| **agent 协议** | 宿主 ↔ 客户机 `agentd` 的控制协议。 | Rust 侧 generation 13；TypeScript 独立客户端保留 generation 5。 | F-041、F-045、F-046 |
| **control 协议** | 宿主 ↔ 虚拟机运行时（VMM 侧）的控制协议。 | generation 1–2；gen1 冻结 capabilities／内存与 CPU 状态目标／secret 更新，gen2 增 checkpoint 等。 | F-041、F-047 |
| **supervisor 协议** | 本地进程间的监督通道，用于宿主侧拉起与看护运行时。 | 与上述两条并列，同属冻结面。 | F-031 |
| **帧（frame）** | 传输层的最小封装单位。 | `[length: u32 BE][id: u32 BE][flags: u8][envelope]`；length 不含自身 4 字节前缀，ID + flags 共 5 字节。 | F-042 |
| **帧上限** | 单帧允许的最大字节数。 | 普通帧 4,194,304 字节。 | F-043 |
| **envelope** | 帧内的消息封装体。 | CBOR `{v: u8, t: text, p: bytes}`。 | F-044 |
| **relay** | 只按 id/flags 转发帧、不解析 envelope 的中继层。 | 因此 envelope 语义可在不触 relay 的前提下演进。 | F-044 |
| **消息 ID** | 帧头中标识一次请求/响应会话的 32 位整数。 | agent 协议用后即退役（relay 拒绝复用）；control 协议允许复用。 | F-052 |
| **generation** | 协议能力的代际编号，只增不改，用于表达「新增了什么」。 | agent 8–13 与 control 1–2 各自独立编号。 | F-045 ~ F-051 |
| **FLAG_BULK** | 标记「本帧走原始 bulk body」的标志位。 | gen 8 引入，独占使用，不得与 lifecycle flags 组合。 | F-048 |
| **能力协商（capability negotiation）** | 发送前确认对端已支持某代能力，未支持则干净失败。 | 新能力上线的强制前置；禁止静默降级。 | F-030、F-053 |
| **形状冻结（shape freeze）** | 已发布协议的 framing／message type／flags／payload 结构不得改动。 | 形状改动属 red-alert；由 `schema_snapshot.rs` 与 `payload_schema_snapshot.rs` 快照测试机械守住。 | F-032、F-035 |
| **已发布契约** | 一旦打上发布标签即对外承诺稳定的接口面。 | `v*-rc.*` 标签同样视为已发布契约。 | F-034 |
| **包版本** | 发行包（npm／crate／wheel 等）的语义化版本号。 | 与 launch 协议版本不同步，不得要求两者相等。 | F-037 |
| **兼容地板（compatibility floor）** | 承诺兼容的最低版本。 | v0.6.x（自 v0.6.0 起）；v0.4.x／v0.5.x 不在承诺范围。 | F-038 |
| **双向兼容** | 新 SDK 支持旧 `msb`，且新 `msb` 支持旧 SDK。 | 逐方向判定，不以版本相等替代。 | F-036 |
| **8 方向复核** | 兼容审查的八个固定检查方向。 | 新宿主对旧运行沙箱、新版本打开旧 `MSB_HOME`、读旧磁盘/快照/缓存、旧版本遇新状态（含显式拒绝降级）、制品跨版本、制品跨平台与架构、升级期混合版本互通、新 SDK 开旧 msb 与旧 SDK 开新 msb。 | F-040 |
| **MSB_HOME** | 存放本机沙箱状态与制品的根目录。 | 跨版本升级时需验证「新版本读旧 MSB_HOME」。 | F-040 |

## 三、存储与凭据

| 术语 | 定义 | 本仓库的取值 | 依据 |
|---|---|---|---|
| **受保护沙箱存储** | 宿主侧按沙箱隔离的状态存放约定。 | 仅 `sbx/guest-state/` 一个子树可被客机看见。 | F-027 |
| **`/.msb`** | 客户机内看到的挂载点。 | 是 `sbx/guest-state/` 在客户机内的唯一投影。 | F-027 |
| **`guest-state`** | 宿主侧被导出给客机的那部分状态目录。 | 视为**不可信**：宿主读取须有界，并拒绝符号链接与 reparse point。 | F-029 |
| **宿主旁路状态** | 不得进入 `guest-state` 子树的宿主侧资源。 | journal、checkpoint store、disk staging、launch credentials 四类。 | F-028 |
| **`protected_guest_state`** | 运行时广告的一项能力，表示已实现受保护布局。 | 使用受保护布局需补丁版 SDK/CLI，且 runtime 必须广告该能力。 | F-030 |
| **legacy fallback** | 为兼容旧状态而恢复的非受保护路径。 | 明确禁止恢复。 | F-030 |
| **secrets** | 需要注入到工作负载但不应被持久化的凭据。 | 永不进入 VM；按目标域授权、运行期注入。 | F-010 |
| **reparse point** | Windows 上的一类重解析链接（含符号链接与挂载点）。 | 与符号链接一并被宿主读取路径拒绝。 | F-029 |

## 四、命令、文件与工程

| 术语 | 定义 | 本仓库的取值 | 依据 |
|---|---|---|---|
| **`msb`** | 命令行入口。 | 子命令含 run／create／exec／fork／snap／ls／stop／start／rm／pull／image ls／image rm／ps／inspect／metrics。 | F-013 |
| **Sandboxfile** | 声明式沙箱定义文件，YAML 格式。 | 字段含 `image`、`memory`（如 `64M`）、`network.allow`（域名白名单）、`scripts.<name>`（多行脚本）；以 `msb run --file Sandboxfile -- <script>` 调用。 | F-014 |
| **`msb --tree`** | 打印沙箱层级视图；`-CL <n>` 控制展开层数。 | `--tree -CL 2` 等。 | F-015 |
| **`agentd`** | 客户机内的常驻 agent，承载 agent 协议。 | 位于 `crates/agentd`，以 musl 目标编译成 guest 二进制，构建入口 `just build-agentd`。 | F-026 |
| **Project Map** | 仓库顶层目录的职责划分图。 | `sdk/`（Rust SDK + 四语言绑定）、`crates/`（cli／runtime／共享 crate）、`packages/`、`docs/`、`examples/`、`packaging/`、`scripts/` 与子模块 `mcp/`、`skills/`、`vendor/libkrunfw`。 | F-023 |
| **三字母根** | 仓库顶层三个复数目录，分别对应「对外 SDK／内部 crate／跨语言包」。 | `sdk/`、`crates/`、`packages/`。 | F-023、F-025 |
| **双实现包** | 同一协议客户端同时提供 Rust 与 TypeScript 两份实现。 | `packages/{agent-client,control-client,protocol-client,microsandbox-types,protocol-fixtures}`。 | F-025 |
| **协议夹具（fixtures）** | 用于回归的固定字节样本集。 | `packages/protocol-fixtures/control-v1.json`（26 个 gen1 control 夹具）与 `agent-ts-v5/fixtures.json`。 | F-056 |
| **libkrun / libkrunfw** | 轻量 VMM 及其内核固件加载子模块。 | README 致谢 libkrun 与 smoltcp；仓库含子模块 `vendor/libkrunfw`。 | F-064 |
| **smoltcp** | Rust 实现的用户态 TCP/IP 协议栈。 | README 致谢项之一。 | F-064 |
| **`msb-entitlements.plist`** | macOS 本地构建所需的权限声明文件。 | 须执行 `codesign --entitlements msb-entitlements.plist --force -s - build/msb`。 | F-060 |
| **Agent Skills / MCP server** | 面向 Agent 的两种集成形态。 | 与五种语言 SDK 并列提供。 | F-012 |
| **六类目标负载** | 官方列举的适用场景。 | AI Agent、用户提交代码、第三方插件、CI、开发环境、网页抓取。 | F-012 |

## 五、易混淆对照

| 容易混淆的一对 | 区别 | 依据 |
|---|---|---|
| 容器 vs microVM | 容器共享宿主内核，隔离靠 namespace/cgroup；microVM 每实例独立内核，隔离靠硬件虚拟化 | F-002 |
| 包版本 vs 协议 generation | 包版本是发行节奏，generation 是协议能力代际，两者不同步 | F-037、F-053 |
| fork vs snapshot | fork 从运行态分叉，保留内存与进程；snapshot 固化状态，从快照新建得到新沙箱 | F-008 |
| `sbx/guest-state/` vs `/.msb` | 前者是宿主侧路径，后者是客机内挂载点，二者是同一子树的两种视角 | F-027 |
| 启动耗时 vs guest boot | 「<100 ms」限定为 M1 上的 guest boot，不是端到端创建到可用的时延 | F-007 |
| 兼容地板 vs 历史例外 | 地板是承诺范围（v0.6.x）；v0.6.9 ↔ v0.6.10 的不兼容是登记在案的单点例外，不可当作地板的一部分 | F-038、F-039 |

## 六、待补术语

以下术语在源码中出现但本束未展开，遇到时按原文处理：

- `FLAG_SESSION_START`、`core.fs.read_file`／`core.fs.write_file` 的完整语义（gen 12 引入，256 KiB inline 上限、`Ready.fs_inline_max_bytes` 广告）——见 [03 协议与 generation](../concepts/03-protocol-and-generations.md) 与 F-051。
- `core.exec.defaults.update`／`core.exec.defaults.updated`（gen 13 引入）的字段级结构——见 F-045。
- checkpoint、暂停恢复、根盘扩容、磁盘压缩的运行时实现细节——见 F-047 与 `crates/protocol/VERSIONING.md` 原文。
