---
okf_version: "0.2"
type: Example
title: HardFault 排查：先收集证据，再判断
description: 一次完整的 HardFault 排查提示词、官方推荐的五步决策顺序，以及从证据到结论的边界
tags: [McuBuddy, HardFault, 故障诊断, ELF, DWARF, 调用栈, 提示词]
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

# HardFault 排查：先收集证据，再判断

> ⚠️ **本包未实测以下流程**。提示词来自博文（F-027 及第四节），决策顺序来自官方 PROJECT_GUIDE，**未经本包在真实硬件环境复现**。

## 提示词模板（博文原样）

```text
请使用 McuBuddy 辅助分析当前 MCU 工程中的问题。

目标信息：
- 工程路径：<填写工程路径>
- MCU 型号：<填写芯片型号>
- 调试探针：<ST-Link/J-Link/CMSIS-DAP>
- 固件文件：<ELF/AXF 文件路径>

排查目标：
程序运行过程中偶尔出现 HardFault。

请按照以下步骤执行：

1. 检查调试环境和目标芯片。
2. 收集 CPU 寄存器和故障状态信息。
3. 获取相关堆栈和调用栈。
4. 利用 ELF/DWARF 信息定位源码位置。
5. 结合工程代码分析可能原因。
6. 给出排查结论，并说明证据和不确定性。

在完成分析之前：
不要修改代码，不要写入寄存器，
不要擦除或烧录 Flash。

如果后续需要修改代码、构建或烧录，
请先给出操作计划并等待我的确认。
```

博文对这个模板的评价是：关键不是让 AI 一上来就修复问题，而是**让它先收集证据，再进行判断**。

## 官方推荐的五步决策顺序

PROJECT_GUIDE「Startup Failure or HardFault」工作流：

1. 确认固件身份与目标 MCU。
2. 复位并 halt。
3. 收集启动或崩溃证据。
4. 加载 ELF/AXF 数据，检查符号、栈帧与源码位置。
5. 用**最小的可逆检查**验证假设。

第 5 步值得单独说：验证假设用「最小可逆检查」，而不是直接改代码重新烧录——后者成本高、且一旦猜错就浪费一轮构建烧录验证。

## 证据清单：HardFault 要看什么

博文列了 5 类信息（F-025）：

| 证据 | 来源 | 工具方向 |
|---|---|---|
| CFSR、HFSR 等故障状态寄存器 | CPU 现场 | `probe_read_registers`（需 `probe` 工具集） |
| 堆栈中的异常现场 | 内存 | `probe_read_memory` / `dump_memory` |
| PC、LR、SP 等 CPU 寄存器 | CPU 现场 | `read_stopped_context`（默认工具集） |
| 出错地址对应的函数与源码位置 | ELF/DWARF | `elf_addr_to_source` / `dwarf_backtrace` |
| 当前任务的调用栈 | 栈 + 符号 | `backtrace` / `dwarf_backtrace` |

高阶入口是 `diagnose_hardfault`（`diagnose` 工具集）与 `collect_crash_evidence`（F-050）。

## 一个防误诊的设计

Tool Reference 记录了一条重要约束：`diagnose_hardfault` 只有在故障寄存器、异常状态或已解析的 HardFault handler 提供**正面证据**时才报告 `hardfault_detected`。`diagnose_startup_failure` 则不会把「因为工具调用了 halt 而停住的 PC」当作固件停滞的证明——缺少故障或启动成功标记时，它返回 `startup_state_indeterminate` 并给出 `insufficient_evidence` 指引。

这与博文提到的五类边界一致（F-045）：硬件限制、固件不适用、配置问题、工具故障、证据不足。**能力缺失是一个明确结果，不是固件有缺陷的证据。**

## 从证据到结论：能说什么、不能说什么

博文给了一条明确的边界：AI 给出的仍然是**基于证据的辅助诊断，不能保证每次都能直接找到根因**（F-010）。

| 证据能支撑的结论 | 证据支撑不了的结论 |
|---|---|
| 故障发生在 `sensor_task()` 的 `main.c:142` | 这是传感器驱动的 bug |
| CFSR 指示非法内存访问 | 非法访问由哪个模块引起 |
| 任务栈使用率 96% | 栈溢出是根因（需看溢出是否真的发生） |
| 调用栈与预期不符 | 哪一层逻辑写错了 |

左边是观察，右边是推断。混淆两者是 AI 调试输出最常见的问题——所以官方报告顺序强制要求把 `Evidence` 和 `Interpretation` 分成两段写（F-066）。

## 如果要继续到修改与烧录

博文的完整链路（F-032）：问题分析 → 硬件证据采集 → 代码修改 → 工程构建 → 固件烧录 → 实机验证。

Keil 工程的六步（F-031）：发现 `.uvprojx`/`.uvproj` → 选择 Target → 调用 Keil MDK 构建 → 获取构建日志 → 下载固件 → 校验 Flash 内容。

**前提**：Keil 构建与下载依赖 Windows + Keil MDK（F-042）；Flash 擦除与固件下载属于持久性破坏类操作，必须显式确认（F-038）。烧录前确认三件事：目标芯片、固件文件、恢复方案（F-037）。

## 相关阅读

- [01 证据优先](../concepts/01-evidence-first.md)——四个证据层的完整说明
- [03 已知不足与边界](../concepts/03-limits-and-boundaries.md)——你的板子是否在已验证范围内
