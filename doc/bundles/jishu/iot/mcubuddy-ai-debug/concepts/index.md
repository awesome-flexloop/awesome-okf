---
okf_version: "0.2"
type: concept-nav
title: 概念知识地图
description: "《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》概念导航——定位与架构、证据优先、工具面与安全模型、已知不足四条学习路径"
tags: [概念导航, McuBuddy, MCP, MCU, 调试, 安全模型]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
---

# 概念知识地图

本包从博文《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》（公众号「二进制人生」，2026-12-09）提炼四条知识路径，按「它是什么 → 解决什么问题 → 怎么组织 → 边界在哪」组织。阅读顺序建议按序号 00→03。

| 路径 | 概念 | 核心问题 | 对应 F |
|------|------|---------|--------|
| 00 | [它是什么：把已有调试能力封装成 AI 可调用的工具](00-what-it-is.md) | 四层架构是什么？为什么「MCP 不是硬件协议」这条边界重要？ | F-006~F-008、F-019~F-024、F-064 |
| 01 | [证据优先：AI 调试从「读代码」走向「读硬件」](01-evidence-first.md) | 只给日志为什么不够？四个证据层各提供什么？ | F-009、F-010、F-025~F-032、F-045、F-066 |
| 02 | [工具面与安全模型](02-tool-surface-and-safety.md) | 19 个默认工具、7 个工具集、5 类操作怎么组织？「只读」为什么不等于零影响？ | F-014~F-018、F-033~F-039、F-052~F-054、F-063、F-065 |
| 03 | [已知不足与边界](03-limits-and-boundaries.md) | 验证过什么、没验证什么？probe-rs 的版本漂移是怎么回事？ | F-040~F-046、F-055~F-062 |

> **阅读提示**：本文为**开源项目介绍性综述**，作者未声称亲手实测；所有硬件能力结论均来自项目方自述文档（`docs/support-matrix.md` 与 `validation/*.json` 登记记录），**本包未做独立硬件复现**。涉及版本差异的三处（安装路径、MCP 配置、probe-rs 能力范围）请先读 [P0 核验报告](../references/verification.md) 的口径四清单。

```{toctree}
:hidden:
:maxdepth: 2

00-what-it-is
01-evidence-first
02-tool-surface-and-safety
03-limits-and-boundaries
```
