---
type: Concept
title: 三条 wire 协议与 generation 演进
description: 外层帧格式、agent 协议与 control 协议的独立版本化、generation 8–13 的增量语义，以及六条演进规则与 control 端点的双栈分派
tags: [microsandbox, 协议, generation, CBOR, 帧格式, 兼容性, 版本化]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/crates/protocol/VERSIONING.md"
    title: 协议版本化规范
    distance: 1
  - id: S2
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/AGENTS.md"
    title: 仓库 AGENTS.md（Protocol Shape Freeze 一节）
    distance: 1
---

# 三条 wire 协议与 generation 演进

> **一句话结论**：microsandbox 把「跨进程通信」做成三条彼此独立的协议，并给每条协议配一个只增不改的 generation 号；任何帧形状改动都视为严重告警，能力演进只能以「新增 kind + 抬 generation」的方式进行。（F-031、F-032、F-033）

本篇覆盖 **F-031 ~ F-056 与 F-066**，是全束信息密度最高的一篇。它回答一个具体问题：**当你需要同时维护 N 个 SDK 版本与 M 个 CLI 版本时，怎样让组合数不爆炸？**

## 一、三条协议的分工

| 协议 | 两端 | 承载什么 | 依据 |
|---|---|---|---|
| **agent 协议** | 宿主 SDK ↔ 客户机 `agentd` | 执行、文件读写、资源观测、执行确认 | F-031、F-041 |
| **control 协议** | 宿主 SDK ↔ 宿主 runtime | 沙箱创建/销毁、内存与 CPU 状态、检查点、暂停恢复、根盘扩容 | F-041、F-047 |
| **supervisor 协议** | 本地进程间 | 本地监督面 | F-031 |

把「客户机通信」与「宿主控制」拆成两条独立协议，是这套设计最关键的一步：两者的对端生命周期、信任级别、变更节奏完全不同——客户机 agent 随镜像/固件走，宿主 runtime 随 CLI 走。混在一条协议里，任何一侧的变更都会强制另一侧同步。

## 二、外层帧：一次定义，永久不变

三条协议共用同一层帧封装：（F-042）

```
[length: u32 BE][id: u32 BE][flags: u8][envelope]
```

| 字段 | 长度 | 语义 |
|---|---|---|
| `length` | 4 字节 | **不包含**这 4 字节前缀本身的长度（即后续字节数） |
| `id` | 4 字节 | 请求/响应关联 ID |
| `flags` | 1 字节 | 传输语义标志（bulk、session start 等） |
| `envelope` | 变长 | CBOR 结构 `{v: u8, t: text, p: bytes}` |

三条硬约束：（F-042、F-043、F-044）

1. **ID 与 flags 共占 5 字节**，位置固定——因为 relay 只按 `id` 与 `flags` 路由，**不解 envelope**。这意味着任何「把版本信息藏进 payload」的想法都不成立：relay 看不到 payload，头部一旦变，relay 就得跟着变。
2. **普通帧上限 4,194,304 字节**（4 MiB）。超过上限的数据走 bulk 通道（generation 8），而不是放大帧上限。
3. **envelope 是 CBOR 三元组**：`v` 版本、`t` 类型标签（文本）、`p` 载荷字节。类型标签用文本而非整数，是为了让「新增 kind」不依赖一份全局整数注册表。

## 三、两条协议各自版本化

`VERSIONING.md` 明确：agent 协议与 control 协议**各自独立版本化**，因此存在两个 generation 序列。（F-041）

### 3.1 agent 协议（宿主 ↔ `agentd`）

Rust 侧 agent 协议的当前 generation 为 **13**：（F-045）

| 能力 | 形态 |
|---|---|
| `core.exec.defaults.update` / `core.exec.defaults.updated` | 运行期更新执行默认限额 |
| 前置条件 | 客户机须在 `Ready` 中广告私有能力 `private_exec_defaults` |
| 宿主发现 | 可选字段 `guest_exec_defaults` |

TS 独立客户端保留 generation **5**，不跟随 Rust 侧升级。（F-046）

这组事实揭示一个常被忽略的点：**「同一个仓库里的两份客户端可以停在不同的 generation」**。协议兼容的判断依据是「对端实际协商到的版本」，而不是「我们发版到几了」。

### 3.2 control 协议（宿主 ↔ runtime）

control 协议的 generation 目前为 **1–2**：（F-047）

| generation | 内容 |
|---|---|
| gen 1 | 冻结于 capabilities、内存状态目标、CPU 状态目标、secret 更新 |
| gen 2 | 新增 checkpoint、暂停/恢复、根盘扩容、磁盘压缩 |

注意 gen 1 的状态是「**冻结**」而不是「提供」。这是版本化里最容易做错的地方：一旦某个 generation 被发布过，它的语义就不能再扩展，只能在更高 generation 里追加。

## 四、generation 8–13 的增量语义

agent 协议的 generation 8 到 13 是理解「增量抬代」的最好样本：（F-048 ~ F-051）

| generation | 新增能力 | 关键约束 |
|---|---|---|
| **8** | raw bulk body | `FLAG_BULK` 独占，**不得**与 lifecycle flags 组合 |
| **9** | workload freeze/thaw + 完整帧传输边界 | 冻结语义与传输边界同代引入 |
| **10** | exec 确认：`core.exec.stdin.ack`、`core.exec.output.ack` | 默认 **128** 次执行、**64 KiB** 输入、**1 MiB** 合计输出、**16 KiB** stdin/output 分块 |
| **11** | `core.resources.observe` | 资源观测独立成 kind |
| **12** | `core.fs.read_file` / `core.fs.write_file` | `FLAG_SESSION_START`；**256 KiB** inline 上限；`Ready.fs_inline_max_bytes` 广告 |

generation 10 有一条特别值得记的规则：**`ExecRequest` 不得覆盖限额**，限额只能通过可信 bootstrap 由 `Ready.exec_limits` 广告。（F-050）

这条规则的意图是把「谁有权决定资源上限」这件事钉死：如果限额可以写在请求里，那么不可信侧就能自行放宽自己的配额，限额形同虚设。**配置项的可信来源必须唯一**，是一个可跨场景迁移的判断。

## 五、ID 的两种生命周期

| 协议 | ID 复用 | 依据 |
|---|---|---|
| agent 协议 | **用后即退役**，relay 拒绝复用 | F-052 |
| control 协议 | 可复用 | F-052 |

原因不难推：agent 协议的 ID 关联的是「客户机内一次执行流」，复用会让迟到的响应落到新的执行上，产生串话；control 协议的请求-响应是同进程内的严格配对，复用风险可控。

## 六、六条演进规则

`VERSIONING.md` 把演进写成六条可判定规则：（F-053）

1. **一个 generation 号**：一条协议只有一个递增号，不设多轨。
2. **二进制帧头形状永不变**：`length/id/flags` 的位置与宽度不可改。
3. **优先增量抬代，而非改旧 payload**：旧 generation 的载荷语义冻结。
4. **新旧 kind 只增不删不重定义**：删除或重定义类型等于破坏历史客户端。
5. **发送前先检查协商版本**：对端不支持就干净失败，不做静默降级。
6. **新侧迁就旧格式**：新版本必须能读旧格式，而不是要求旧版本理解新格式。

这六条里，第 5 条最容易被违反，因为「静默降级」在测试里几乎总是通过——直到生产环境里出现一台旧客户机。

## 七、control 端点的双栈分派

control 端点需要同时服务新客户端与历史客户端，处理方式是**按首字节分派**：（F-054）

| 首字节 | 走哪条路径 | 约束 |
|---|---|---|
| `0x00` | framed control hello | 上限 4,096 字节 |
| 其它 | legacy JSON 请求/响应 | 历史契约，不得破坏 |

并且 `ControlConnection` 只有在显式协商出的 `control_protocols` 包含 `cbor` 之后，才切换到 framed 模式。（F-054）

这是「双栈共存」的标准解法：**用一字节做协议判别**，而不是用版本号做判别——因为旧客户端不会发版本号。

## 八、验证手段：快照测试与夹具

形状冻结不能只靠规范，仓库给了两层机检：（F-035、F-055、F-056）

| 层 | 手段 | 冻结对象 |
|---|---|---|
| Rust | `crates/protocol/tests/schema_snapshot.rs` | 全部 message type 与 generation 常量 |
| Rust | `crates/protocol/tests/payload_schema_snapshot.rs` | 核心 payload 的字段形状 |
| 夹具 | `packages/protocol-fixtures/control-v1.json` | 26 个 gen 1 control 夹具 |
| 夹具 | `packages/protocol-fixtures/agent-ts-v5/fixtures.json` | TS 客户端 generation 5 夹具 |

对应的验证命令：（F-055）

```bash
cargo test -p microsandbox-protocol --locked \
  --test schema_snapshot --test control_contract --test legacy_json_contract
npm --prefix packages run build
npm --prefix packages run typecheck
npm --prefix packages run test
```

`legacy_json_contract` 这个测试名本身就是一条规范：**历史 JSON 契约属于被测对象**，不是「老代码可以不管」。

## 九、一个尚未闭合的兼容案例

`VERSIONING.md` 记录了一个诚实的反例：**gen 1 的 agent 实测可以接受 raw filesystem stat 请求，而「能力引入表」把文件系统能力登记在 gen 2**。（F-066）

这条记录的价值在于它给出的方法论：

- 「引入表说 gen 2 才有」与「单次 exec 成功」都不足以证明「全部历史文件系统工作流可用」；
- 引入表是**声明域**，实测是**实现域**，两者不一致时必须按实现域取证，但不能据此把声明域改宽；
- 正确的处理是把它登记为已知未解案例，而不是顺手把表改掉或把代码收窄。

## 十、洞察

**I-2 协议形状冻结 + 增量抬代，是多语言 SDK 与多版本 CLI 的组合爆炸解法。**

- **现象**：三条 wire 协议、固定 13 字节帧头、4 MiB 帧上限、agent 协议 generation 已到 13 而 control 仍停在 2、TS 客户端停在 5。（F-042、F-043、F-045 ~ F-047）
- **根因**：兼容面的大小是「客户端版本数 × 服务端版本数 × 语言实现数」的乘积；把可变部分收进「generation 号 + 文本 kind 标签」两个维度后，兼容性判断从「版本比对」变成「协商结果比对」，乘积被压成一个标量。
- **影响**：好处是任何新能力只增加一个 kind 与一次 generation 抬升，旧客户端不受影响，Rust 与 TS 双实现可以按各自节奏推进（这也是 TS 停在 5 而 Rust 到 13 的原因）；代价是「形状」成为不可回收的一次性成本——早期设计里的帧头宽度、flags 位分配、envelope 编码方式一旦发布就永久固化，任何遗留缺陷都只能以新增字段绕行。
- **建议**：把「帧头形状 + flags 位分配 + envelope 编码」当作与数据库表结构同级的不可逆决策，在设计期就预留 flags 位与 payload 扩展位；同时像本仓库一样为「声明域 vs 实现域」的不一致建立登记处，允许不闭合但必须可见。

## 十一、小结

若只记三条：**帧头 13 字节永不改**；**能力演进 = 新 kind + 抬 generation，且发送前先协商**；**限额与版本这类权威信息只能来自可信 bootstrap，不能写在请求里**。
