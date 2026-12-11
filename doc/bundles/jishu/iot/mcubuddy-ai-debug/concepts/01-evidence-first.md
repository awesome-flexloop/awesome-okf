---
okf_version: "0.2"
type: Concept
title: 证据优先：AI 调试从「读代码」走向「读硬件」
description: 为什么只给一段日志不够、证据链的四个层次、以及 McuBuddy 如何把「缺能力」与「固件有 bug」区分开
tags: [McuBuddy, 证据驱动, HardFault, ELF, DWARF, FreeRTOS, 调试方法论]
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
  - id: gh-tool-reference
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/tool-reference.md"
---

# 证据优先：AI 调试从「读代码」走向「读硬件」

## 问题：只给一段日志，AI 只能猜

嵌入式开发有个特殊之处：**代码最终必须运行在真实硬件上**。程序能否正常启动、外设是否正确工作、RTOS 任务是否稳定、故障发生时 CPU 到底处于什么状态——这些问题不能仅靠阅读源码得到完整答案。

传统做法是把一段串口日志或 HardFault 打印交给 AI。AI 拿到的是**症状**，不是**现场**：它不知道 PC 停在哪、栈里有什么、寄存器配成了什么值、当前任务是哪一个。于是它只能根据有限信息推测原因（F-009 的反面）。

McuBuddy 的做法是让 AI 能拿到硬件侧证据（F-009）。同一份源码，现在多了四个可读的证据层。

## 四个证据层

| 证据层 | 提供什么 | 依赖 |
|---|---|---|
| CPU 现场 | PC / LR / SP 等寄存器、故障状态寄存器（CFSR / HFSR）、堆栈中的异常现场 | 探针连接 |
| 符号与源码 | 把机器地址映射回函数、源码行、部分变量信息 | ELF/AXF + DWARF（F-026） |
| 外设状态 | 把一串十六进制解析成可读的寄存器字段 | CMSIS-SVD 文件（F-030） |
| 运行时观测 | 任务列表、任务上下文、栈使用、UART / RTT / SWO 日志 | 探针 + 匹配的固件符号（F-028、F-029） |

**DWARF 是其中最关键的一环**。它让「程序在 0x0800xxxx 挂了」变成「在 `sensor_task()` 的 `main.c:142` 挂了」（F-026）。没有它，AI 拿到地址也只能当数字看。

## 三个典型场景的证据链

### HardFault

博文列了排查 HardFault 要看的 5 类信息（F-025）：CFSR/HFSR 等故障状态寄存器、堆栈中的异常现场、PC/LR/SP 等 CPU 寄存器、出错地址对应的函数与源码位置、当前任务的调用栈。

对应的完整链路（F-032）：

```text
问题分析 → 硬件证据采集 → 代码修改 → 工程构建 → 固件烧录 → 实机验证
```

注意博文在 HardFault 提示词末尾写的是「**先分析问题，不要修改代码或烧录固件**」（F-027）。这不是客套——先拿证据再动手，是这套工作方式的核心。

### FreeRTOS 异常

很多 RTOS 问题串口日志看不出来：某个任务长时间得不到调度、任务栈空间不足、某个任务陷入死循环、任务之间资源竞争（F-028）。这些要看任务列表、任务上下文和栈使用情况。

前提条件要说清楚：RTOS 分析**依赖与当前固件匹配的 ELF/AXF 调试符号**，且项目目前主要针对 FreeRTOS，不是通用 RTOS 调试平台（F-029）。

### 外设初始化失败

UART 发不出数据、SPI 无响应、I2C 总线一直忙、定时器不产生中断、DMA 传输不完成——这类问题要结合芯片参考手册查外设寄存器配置。CMSIS-SVD 让工具不必只返回一串十六进制，而是解析成可理解的字段（F-030）。

## 一条容易被忽略的设计：把「缺能力」和「固件有 bug」分开

博文提到，工具会区分五种情况：硬件限制、固件不适用、配置问题、工具故障、证据不足（F-045）。

官方 Tool Reference 把这条写得更明确：`category` 取值为 `hardware_limit`、`firmware_not_applicable`、`configuration`、`tool_failure`、`insufficient_evidence`，并附 `evidence`、`impact`、`next_step` 三个字段。原文的表述是——

> Treat a missing capability as an explicit result, not as evidence that the firmware is defective.

这条设计的价值在于**防止误诊**。裸机固件上调用 RTOS 任务列表，返回的应该是 `firmware_not_applicable`（固件不适用），而不是一个空列表——空列表会被 AI 读成「任务全挂了」，进而得出完全错误的结论。

## 官方要求的报告顺序

PROJECT_GUIDE 规定调试结论按四段输出（F-066）：

```text
Evidence:                          ← 观察到什么
- ...

Interpretation:                   ← 怎么理解
- ...

Missing or uncertain evidence:     ← 还缺什么
- ...

Next safe check and impact:        ← 下一步安全动作与影响
- ...
```

第三段「缺什么」和第四段「下一步」是多数 AI 调试输出会省略的部分，但它们恰恰是判断结论可信度的依据。

## 边界：AI 给的是辅助诊断

博文自己说得很清楚：AI 给出的仍然是**基于证据的辅助诊断，不能保证每次都能直接找到根因**（F-010）。

这句话和「AI 能读硬件状态」并不矛盾。证据多了，猜测的成分少了；但从证据到根因仍然需要人判断——尤其涉及硬件设计、时序、电源这类调试工具看不到的层面。

下一步：[02 工具面与安全模型](02-tool-surface-and-safety.md)——19 个工具怎么组织，五类操作怎么分级。
