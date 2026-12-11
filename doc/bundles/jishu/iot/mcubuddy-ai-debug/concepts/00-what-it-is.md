---
okf_version: "0.2"
type: Concept
title: 它是什么：把已有调试能力封装成 AI 可调用的工具
description: McuBuddy 的定位、四层架构与「MCP 不是硬件协议」这条关键边界——它不重写调试器，只做能力编排
tags: [McuBuddy, MCP, MCU, 架构, 调试探针, pyOCD, J-Link, Keil]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: mp-mcubuddy
    resource: "https://mp.weixin.qq.com/s/c_shHosWQDH80qzt-Ru3Gg"
  - id: gh-readme
    resource: "https://github.com/cunjun/McuBuddy"
  - id: gh-architecture
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/architecture.md"
---

# 它是什么：把已有调试能力封装成 AI 可调用的工具

## 一句话定位

McuBuddy 是一个**面向 MCU 板级调试的本地 MCP Server**（F-006）。它不是新的 IDE，不是 MCU 编译器，也不是用 AI 重新实现的一套调试器（F-007）——它做的是把**已有的**硬件调试能力封装成 AI 助手可以调用的结构化工具。

这个定位值得停一下。嵌入式调试工具链（Keil、J-Link、pyOCD）已经存在了十几年，重新实现它们既不经济也不可靠。McuBuddy 选择的路径是**编排**而非**替代**：保留底层工具，只在其上加一层 AI 能理解、能安全调用的接口。

## 四层架构

博文把系统拆成四层（F-019），对照官方 `docs/architecture.md` 可以看得更细：

```mermaid
flowchart LR
    U["开发者"] --> AI["AI 客户端<br/>Codex / Claude Code"]
    AI -->|"MCP 协议"| S["McuBuddy MCP Server"]
    S --> R["Python Runtime<br/>Session + 安全控制"]
    R --> P["pyOCD / J-Link / probe-rs"]
    R --> K["Keil MDK / UV4.exe"]
    R --> L["ELF / DWARF / SVD / UART / RTT"]
    P --> B["真实 MCU 开发板"]
    K --> B
```

| 层 | 职责 | 关键事实 |
|---|---|---|
| AI 客户端 | 理解需求、决定调用哪些工具、根据返回继续分析 | Codex、Claude Code 等（F-021 段） |
| MCP Server | 暴露结构化工具 | 仅本地 `stdio`，不提供 HTTP/SSE/WebSocket 监听（F-064） |
| Python Runtime | 管理调试会话、组织工具调用、处理参数、执行调试逻辑 | Session 管理探针/ELF/SVD/日志/配置状态；安全控制约束操作类型（F-023） |
| 底层后端 | 真正接触硬件 | pyOCD、J-Link、Keil MDK、probe-rs sidecar（F-021） |

官方架构文档把中间两层再细分为「MCP 应用层 / MCP 注册层 / 领域工具层」三层（F-064），并要求领域工具层不依赖 MCP——这样调试能力可以脱离 MCP 单独测试。

## 一条最容易误解的边界

> **MCP 并不是用来直接调用 Keil 或操作 ST-Link 的底层协议。**（F-020）

官方 README 的英文原句是「MCP is not a protocol for invoking Keil.」AI 通过 MCP 调用的是 McuBuddy 暴露的工具；真正的硬件操作由 McuBuddy 内部的 Python 运行时和底层调试工具完成。

为什么这条边界重要？如果把 MCP 误当成硬件调试协议，就会期待它直接操作探针——那样既做不到，也不该做。MCP 是 **AI 与工具服务器之间**的协议，不是硬件调试协议。

同理，ELF/AXF 与 CMSIS-SVD 是调试过程的**辅助文件**，不是调试工具后端（F-022）：前者提供固件与调试符号，后者描述芯片外设寄存器。

## 它覆盖的九个能力方向

博文列了 9 个方向（F-008）：调试探针、CPU 调试、寄存器与内存、故障分析、外设调试、RTOS 调试、日志采集、工程构建、固件烧录。

这九个方向串起来正好是一条完整的嵌入式调试链路——从「连上板子」到「烧进去并验证」。也正因为覆盖了构建与烧录，它才不只是一个「读寄存器」的只读工具，而需要一套安全模型（见 [02 工具面与安全模型](02-tool-surface-and-safety.md)）。

## 读完这一页该记住什么

1. McuBuddy 是**能力编排层**，不是新调试器。
2. 它是**本地**服务——工程、探针、串口、Keil 都必须在同一台机器上（F-064）。
3. MCP 是 AI↔工具服务器的协议，硬件操作发生在 McuBuddy 内部。

下一步：[01 证据优先](01-evidence-first.md)——这套架构到底解决了什么问题。
