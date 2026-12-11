---
okf_version: "0.2"
type: Concept
title: 已知不足与边界：验证过什么、没验证什么
description: 两块重点验证板与两个预检配置的区别、Keil 的 Windows 依赖、probe-rs 的版本漂移，以及它不是什么
tags: [McuBuddy, 支持矩阵, 硬件验证, probe-rs, Keil, 边界]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: mp-mcubuddy
    resource: "https://mp.weixin.qq.com/s/c_shHosWQDH80qzt-Ru3Gg"
  - id: gh-support-matrix
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/support-matrix.md"
  - id: pypi-mcubuddy
    resource: "https://pypi.org/project/McuBuddy/"
---

# 已知不足与边界：验证过什么、没验证什么

## 「已验证」的范围比想象的小

博文称重点验证的硬件组合有两组（F-040）：

| 组合 | 探针/后端 | 已验证内容 |
|---|---|---|
| STM32L496VETx（ATK_PICTURE 板） | ST-Link / pyOCD | ELF/DWARF 符号与源码映射、源码级单步、SVD 寄存器检查与字段写、Flash 擦/写/校验、RTT 日志捕获、RTOS 任务列表与上下文、`diagnose_*` 流程、pyOCD GDB server（F-055） |
| STM32F103C8（自定义板） | J-Link | J-Link 后端 bring-up（DLL 自动发现）、源码级单步与 run-to 流程、Flash 擦/写/校验、原生 RTT 读取、J-Link GDB server 生命周期、DWT 周期计数器（F-057） |

另外提供 STM32F103ZE 与 PY32F030X8 的**目标预检配置**（F-041）。博文自己强调了一句关键限定：

> 目标预检配置不等于完整的实机验证。代码已经实现某项能力，也不意味着所有支持的探针和芯片组合都经过了验证。

官方 README 的对应原句是「"Implemented in code" does not mean "validated on every board."」

**这意味着**：如果你用的是 STM32L496VETx 和 STM32F103C8 之外的芯片，你拿到的不是「已验证」，而是「已实现、待你自己验证」。官方要求以 Support Matrix 和 `list_validation_records()` 为准。

## 第二块板的 RTOS 只到 Partial

Support Matrix 记录 STM32F103C8 + J-Link 的 RTOS 任务列表/上下文「有实现覆盖但尚未成为该板主要硬件验证工作流」（F-057）。博文只说「项目目前主要针对 FreeRTOS」（F-029），没提这条差异。

同一块板上 SWO 也有类似情况：主机缓冲读取路径已实现且可调用，固件侧 SWO 配置已验证，但**文本捕获被板级 `PB3/TRACESWO` 引脚约束阻塞**（F-057）。

## 能力矩阵里的两处「无公开路径」

Support Matrix 的后端能力表记录了两处 pyOCD 侧的空白（F-058）：

| 能力 | pyOCD | J-Link |
|---|---|---|
| DWT cycle counter | No current public path | Yes（STM32F103C8 + J-Link 已硬件验证） |
| SWO log read | No current public path | Partial（后端路径可用，文本捕获取决于板级接线） |

博文称「读取 UART、RTT，以及部分 J-Link SWO 日志」——方向正确，但没说明 pyOCD 侧根本没有公开的 SWO 读取路径。

## Keil 绑定 Windows

Keil 构建和下载依赖 Windows 环境与已安装的 Keil MDK，通过 `UV4.exe` 调用 µVision（F-024、F-042）。官方明确说包括 Keil MDK v5 安装。

所以它不是一个不依赖开发环境的通用 MCU 构建系统——`build_flash` 工具集在非 Windows 环境上基本不可用。

## probe-rs：口径随版本漂移

这是本包核验中发现的**最需要提醒的一条**。博文称 probe-rs「部分目标的实机验证以及正式发布二进制仍有待完善」（F-043），这句话在仓库 main 分支成立，但 PyPI 页面给出了**能力范围不同**的描述：

| 来源 | probe-rs 覆盖范围 |
|---|---|
| `docs/support-matrix.md`（main，0.6.1） | 基于 `probe-rs` 0.31，覆盖 ARM/RISC-V/Xtensa 架构发现、核选择、核控制、寄存器、内存、硬件断点、**Flash 与 RTT**；ESP32 实机验证与打包发布二进制 outstanding（F-059） |
| PyPI 0.5.1 页面 | 「does not yet cover **Flash, RTT, SWO**, or an official binary release」（F-061） |

两条不冲突——它们描述的是**不同版本**。但如果你按 `pip install McuBuddy` 装到 0.5.1，就拿不到 main 分支描述的 Flash 与 RTT 能力。

CHANGELOG 可以解释这个差异：0.6.0（2026-08-05）才「Added probe-rs support for ESP32 flashing, RTT capture, and post-debug cleanup」（F-050）。

## 它不是什么

博文第六节列了几条边界（F-044）：

- **不是完整的自动化测试平台**。它更偏向调试、故障定位和板级验证基础设施。
- **不等同于产线测试系统**，不能代替专业硬件测试设备、测试夹具和独立安全保护。
- **项目仍处 Alpha 阶段**（PyPI 标注，F-062）。接口与工具集可能发生破坏性变更。

## 三个可迁移的方向

博文第七节给的不是「McuBuddy 怎么用」，而是「这个思路能怎么用」（F-046）：

1. **把已有工具链封装成 MCP 工具**。不必为了接入 AI 重写原有业务代码——命令行工具、调试接口、硬件 SDK 都可以包一层。
2. **AI 调试应该以证据为基础**。先采集证据，再分析和修改。
3. **扩展到嵌入式 Linux 与边缘 AI 设备**。一台跑多路视频采集、硬件解码、目标检测的 RK3588 / BM1684X 盒子，异常排查同样需要 GDB 查崩溃与调用栈、Core Dump 定位异常、perf 分析 CPU 瓶颈、检查 V4L2/GStreamer/DMA-BUF 视频链路、查看 RKNN 等推理 SDK 状态。

博文也说明了边界：McuBuddy 本身并不提供这些 Linux 边缘 AI 调试能力，可迁移的是**架构思路**。

## 一张边界速查表

| 你要做的事 | 能不能做 | 依据 |
|---|---|---|
| 在 STM32L496VETx + ST-Link 上做完整诊断 | ✅ 官方自述已验证 | F-040、F-055 |
| 在 STM32F103C8 + J-Link 上查 FreeRTOS 任务 | ⚠️ 有实现，非主要验证工作流 | F-057 |
| 在 STM32F103ZE 上调试 | ⚠️ 仅有预检配置，未实机验证 | F-041 |
| 用 pyOCD 读 SWO 日志 | ❌ 无公开路径 | F-058 |
| 在 macOS / Linux 上用 Keil 构建 | ❌ 需 Windows + Keil MDK | F-042 |
| 装 PyPI 版并期待 probe-rs 的 Flash/RTT | ❌ 0.5.1 不覆盖 | F-061 |
| 当产线测试系统用 | ❌ 不是它的定位 | F-044 |

回到入口：[index](../index.md)
