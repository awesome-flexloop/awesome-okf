---
type: Concept
title: 架构分层与 crate 地图
description: 从 sdk/、crates/、packages/ 三个字母根读出 microsandbox 的职责分界，以及客户机 agent 与共享内部 crate 的定位
tags: [microsandbox, 架构, crate, workspace, agentd, libkrun, smoltcp]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/AGENTS.md"
    title: 仓库 AGENTS.md（Project Map 一节）
    distance: 1
  - id: S2
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/README.md"
    title: 仓库 README（许可与致谢）
    distance: 1
---

# 架构分层与 crate 地图

> **一句话结论**：microsandbox 的目录结构不是按「前端/后端」切的，而是按**信任边界与语言边界**切的——`sdk/` 是给外部调用方看的接口层，`crates/` 是宿主侧实现，`packages/` 是需要 Rust 与 TypeScript 双实现的对端协议层，客户机里另有独立编译的 `agentd`。

本篇覆盖 **F-023 ~ F-026、F-064、F-065**，并顺带登记仓库元信息（F-004、F-005）。

## 一、仓库元信息

| 项 | 取值 | 依据 |
|---|---|---|
| 许可 | Apache 2.0 | F-004 |
| 成熟度 | beta（上游自述） | F-005 |
| 底层虚拟化组件 | libkrun、smoltcp（README 致谢） | F-064 |
| 语言 | Rust 为主体，SDK 侧提供五语言绑定 | F-016 |

「beta」不是免责声明，而是对契约稳定性的说明：接口形状可以变，但**已发布的协议帧形状不变**（见第 03 篇）。两者的区别在于「对外 API 可演进」与「线上字节格式不可演进」。

## 二、三个字母根

`AGENTS.md` 的 Project Map 把仓库切成三块，每块对应一种消费者：（F-023）

| 根 | 内容 | 消费者 | 关键点 |
|---|---|---|---|
| `sdk/rust` | 公共 Rust SDK | Rust 调用方 + CLI 内部复用 | 是「唯一一份完整能力」的接口层 |
| `sdk/{python,node-ts,go,ruby}` | 四语言绑定 | 外部应用 | 通过 FFI 或子进程桥接到同一份运行时 |
| `crates/cli` | `msb` 命令行 | 人类与脚本 | 与 SDK 共用 `crates/runtime` |
| `crates/runtime` | VM 运行时集成 | SDK 与 CLI | 真正拉起 microVM 的地方 |
| `packages/*` | Rust + TS 双实现的对端协议层 | SDK、测试、外部客户端 | 见第四节 |

由此可以读出第一条架构判断：**CLI 不是 SDK 的包装，二者是同一运行时的两个入口**。这也是「`msb` 与 SDK 版本可以不同、但必须协议兼容」这一要求的物理来源（F-036）。

## 三、共享内部 crate 与客户机 agent

宿主侧被进一步拆成一组职责单一的共享 crate：（F-024）

| crate | 职责 |
|---|---|
| `filesystem` | 宿主侧文件系统视图与挂载准备 |
| `image` | OCI 镜像拉取与根盘物化 |
| `network` | 沙箱网络栈与出向策略 |
| `db` | 宿主侧状态记录 |
| `migration` | 状态版本迁移 |
| `metrics` / `metrics-collector` | 指标采集与汇总 |
| `protocol` | 协议定义、帧编解码、generation 常量 |
| `utils` | 公共工具 |
| `vsock` | 宿主与客户机之间的 vsock 通道 |

另有 `crates/testing` 承担跨 crate 的集成测试夹具。（F-024）

客户机侧是一个单独编译的二进制：（F-026）

- `crates/agentd` 是客户机内 agent，以 **musl** 目标编译成 guest 二进制，构建入口为 `just build-agentd`。
- 它承担客户机内的执行、文件读写、资源观测等请求的处理端，是第 03 篇「agent 协议」的对端。

**为什么用 musl**：guest 侧二进制要能在最小根文件系统里直接运行，不能依赖宿主或发行版的 glibc 版本。这条选择反过来解释了「客户机 agent 必须是自包含单文件」的设计。

## 四、packages/：被迫双实现的那一层

`packages/` 下的五个包需要 Rust 与 TypeScript **两份实现**：（F-025）

| 包 | 作用 |
|---|---|
| `agent-client` | 宿主侧对客户机 `agentd` 的客户端 |
| `control-client` | 宿主侧对宿主 runtime 控制面的客户端 |
| `protocol-client` | 协议客户端公共层 |
| `microsandbox-types` | 跨语言共享类型定义 |
| `protocol-fixtures` | 协议测试夹具（见第 03 篇） |

「同一协议两份实现」是这个仓库最容易被低估的成本来源：任何字段级改动都要在 Rust 与 TS 两侧同步，并同时通过两侧的快照测试。这解释了第 03 篇「形状冻结」的严厉程度——形状一改，双实现同时失效。

## 五、辅助目录

| 目录 | 用途 | 依据 |
|---|---|---|
| `docs/` | 官方文档源（mdx） | F-063 |
| `examples/` | 可运行示例 | F-023 |
| `packaging/{docker,winget}` | 分发打包 | F-023 |
| `scripts/{ci,smoke}` | CI 与冒烟脚本 | F-023 |
| `mcp/`、`skills/` | MCP server 与 Agent Skills（子模块） | F-012 |
| `vendor/libkrunfw` | 固件供应（子模块） | F-064 |

安装渠道也对应这层结构：`curl` 脚本、Windows `irm | iex`、`brew tap`、`npm i -g`、`uv tool install`、`cargo install` 六条路径最终都落到同一个 `msb` 可执行文件与同一组运行时库。（F-065）

## 六、洞察

**I-4 去掉守护进程，把生命周期成本转移给调用方。**

- **现象**：仓库没有 daemon 进程，SDK 以子进程方式拉起 microVM（F-003）；CLI 与 SDK 共享 `crates/runtime`（F-023）。
- **根因**：常驻守护进程会引入「谁启动它、它以什么权限跑、它挂了沙箱怎么办」三个运维问题；把 microVM 做成调用进程的子进程，可以复用调用方已有的权限模型与生命周期，并让「进程退出 = 沙箱回收」成为默认语义。
- **影响**：好处是嵌入性极强（agent 进程内即可开沙箱、无需先装服务）；代价是清理责任外移——调用方崩溃、被 kill、容器重启都可能留下孤儿状态，多客户端并发时需要自行协调；同时「无守护进程」也让跨机调度、集中配额这类能力无从挂载。
- **建议**：把「沙箱生命周期 = 调用进程生命周期」写成显式契约；对超出调用进程寿命的任务使用 detached 模式（F-011），并为孤儿状态提供基于 `msb ls` / `msb rm` 的显式清理路径；需要集中治理时，在上层另建控制面，而不是指望运行时补齐。

## 七、小结

三条判断值得记住：**CLI 与 SDK 共用运行时，所以兼容性必须按协议而非版本判断**；**客户机 agent 是单独编译的 musl 二进制，所以它有自己的发布节奏**；**`packages/` 的双实现是形状冻结的真实成本来源**。第 03 篇将展开这三条判断背后的协议细节。
