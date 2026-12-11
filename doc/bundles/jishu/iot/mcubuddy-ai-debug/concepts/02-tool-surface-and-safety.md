---
okf_version: "0.2"
type: Concept
title: 工具面与安全模型：19 个默认工具、7 个工具集、5 类操作
description: 默认最小工具面 + 启动时固定的显式工具集 + 五级安全分类，以及为什么「只读」不等于零影响
tags: [McuBuddy, MCP, 工具集, 安全模型, 确认机制, Flash, 会话]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: mp-mcubuddy
    resource: "https://mp.weixin.qq.com/s/c_shHosWQDH80qzt-Ru3Gg"
  - id: gh-tool-catalog
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/tool-catalog.generated.md"
  - id: gh-readme
    resource: "https://github.com/cunjun/McuBuddy"
---

# 工具面与安全模型：19 个默认工具、7 个工具集、5 类操作

## 默认只给 19 个工具

McuBuddy 默认使用 `core` 配置，只启用 `default` 工具集中的 **19 个**稳定工具（F-016）。这 19 个工具覆盖环境检查、配置、连接和会话管理——也就是「把调试会话搭起来」所需的最小集合。

官方生成目录 `docs/tool-catalog.generated.md` 逐项列出了它们（F-052）：

| 类别 | 工具 |
|---|---|
| 环境与自检 | `doctor`、`first_contact`、`get_runtime_config` |
| 目标与探针 | `match_chip_name`、`get_target_info`、`list_connected_probes`、`configure_probe`、`probe_connect` |
| 符号与外设 | `configure_elf`、`elf_load`、`svd_load` |
| 会话与生命周期 | `disconnect_all`、`finish_debug_session` |
| 读取与安全元数据 | `read_stopped_context`、`list_tool_safety`、`list_validation_records`、`pack_diagnose` |
| 工程记忆 | `inspect_project_memory`、`write_project_memory` |

> ⚠️ **文档内部有一处计数漂移**：`docs/tool-reference.md` 的「Core tools」列表只列了 **18** 项，缺 `get_runtime_config`；而生成目录、README、Support Matrix 三处均为 19（F-054）。生成目录是运行时产物，应以它为准。

## 7 个工具集：追加，不是全量开关

需要更多能力时，用 `MCUBUDDY_TOOLSETS` 环境变量在启动时追加（F-015、F-017）：

| 工具集 | 用途 | 目录中工具数 |
|---|---|---|
| `default` | 环境检查、配置、连接和会话管理，**始终启用** | 19 |
| `probe` | 寄存器、内存、断点、单步、ELF/SVD 和底层探针操作 | 51 |
| `diagnose` | HardFault、启动、外设、时钟和内存问题诊断 | 11 |
| `build_flash` | Keil/GDB Server、构建、烧录和校验 | 16 |
| `rtos` | FreeRTOS 任务与上下文检查 | 4 |
| `logs` | UART、RTT、SWO 和日志连接 | 11 |
| `experimental` | 预览和实验性能力 | 6 |
| **合计** | | **118**（F-053，📐 派生计数） |

三个关键约束：

1. **`core` 是唯一 profile**，`MCUBUDDY_TOOLSETS` 用于增加需要的领域工具，**不是一次性启用全部工具的开关**（F-017）。官方 README 明确说「there is no aggregate compatibility profile」。
2. **工具集在 MCP Server 启动时确定**，修改配置后需要重启客户端或重新启动 MCP 服务（F-018）。会话运行中无法扩展已注册的工具面。
3. **目录是 fail-closed 的**：新增一个 `@mcp.tool()` 回调，在拥有显式策略与目录条目之前不会在任何 profile 中暴露（F-065）。这防止了「写了装饰器就自动上线」导致的意外暴露。

## 五类操作与确认要求

McuBuddy 通过 `list_tool_safety()` 提供机器可读的安全分类。博文列了 5 类（F-034），官方 README 的表与之逐条对应（F-063）：

| 类别 | 示例 | 默认要求 |
|---|---|---|
| 只读（Read-only） | 目标匹配、寄存器/内存读取、符号解析、日志、诊断 | 无需确认 |
| 执行状态变化（Execution-changing） | 暂停、恢复、复位、继续、单步 | 不写 Flash，但改变执行状态 |
| 运行时写入（Runtime-state write） | 内存/寄存器写入、断点、观察点、SVD 字段写入 | 需显式确认 |
| 持久性破坏（Persistent destructive） | Flash 擦除/编程、Keil 固件下载 | 需显式确认 |
| 主机进程（Host process） | Keil 构建、GDB Server 启停 | 启动或停止本机进程 |

`list_tool_safety()` 默认只列出当前 profile 可见的工具；`list_tool_safety(include_hidden=true)` 可查看完整目录的安全元数据而不改变 MCP 暴露面。

## 「只读」不等于零影响

这是最容易被跳过的一条。博文明确写了：只读操作「仍需考虑读取是否会影响目标状态」（F-035），并且某些为了获取稳定 CPU 上下文而执行的操作**可能会暂停目标 MCU**，不属于真正意义上的非侵入式只读操作（F-036）。

官方 README 的原句是：「Reading a stable stopped context may halt the target, so it is still execution-changing.」

也就是说，`read_stopped_context()` 在安全分类里是 `read-only`，但它**可能 halt 目标**。如果设备正在执行重要任务（控制电机、采集数据、跑通信协议），一次「只读检查」就可能打断它。博文给的建议是：这种情况应明确要求只做非侵入式探针和环境检查。

## 会话串行化

共享探针、Keil、ELF/SVD、日志和运行时配置的操作，在同一个 `Session` 内被串行化。不同会话控制无关板卡时可以并发。无状态查询（如目标匹配、工具安全信息）可以与会话操作并行。

架构文档还记录了一条细节：取消操作无法强制终止已经进入同步 SDK 的调用——服务器会等工作线程结束才释放会话锁。这条约束的目的是防止一个请求在另一个探针操作仍在运行时切换后端、断开探针或改变共享状态。

## 实操建议

1. **第一次用不要直接改代码或烧固件**。先做环境检查和只读操作。
2. **明确告诉 AI 什么不能做**。博文的提示词模板里反复出现「不要修改内存，不要复位目标，不要擦写 Flash」（见 [examples/02](../examples/02-first-readonly-check.md)）。
3. **烧录前确认三件事**：目标芯片、固件文件、恢复方案（F-037）。
4. **接了电机、继电器、执行器就默认只读**（F-039），并设置独立保护与安全恢复机制。

下一步：[03 已知不足与边界](03-limits-and-boundaries.md)。
