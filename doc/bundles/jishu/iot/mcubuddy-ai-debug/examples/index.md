---
okf_version: "0.2"
type: example-nav
title: 示例导航
description: "《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》可演练示例——安装配置、首次只读检查、HardFault 排查"
tags: [示例导航, McuBuddy, MCP, 安装, 只读检查, HardFault]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
---

# 示例导航

三个示例按实际使用顺序排列：装好 → 确认环境 → 排查问题。

| # | 示例 | 你会得到什么 | 依赖 |
|---|------|-------------|------|
| 01 | [安装与配置 MCP 客户端](01-install-and-configure.md) | 两条安装路径的差异、MCP 配置写法、工具集按需追加 | Python 3.10+、探针、开发板 |
| 02 | [首次只读检查](02-first-readonly-check.md) | 环境检查提示词模板、官方推荐工具序列、非侵入式改写 | 已完成 01 |
| 03 | [HardFault 排查](03-hardfault-diagnosis.md) | 完整排查提示词、五步决策顺序、证据与推断的边界 | 已完成 02、有带调试符号的 ELF/AXF |

> ⚠️ **三个示例均未经本包实测**。提示词模板来自博文，工具序列与决策顺序来自官方 README / PROJECT_GUIDE / Tool Reference。执行前请自行确认环境与硬件安全状态。
>
> **接了电机、继电器、执行器的板子请先读** [02 首次只读检查](02-first-readonly-check.md) 的「什么时候必须改成非侵入式」一节——`read_stopped_context()` 分类上是只读，但会 halt 目标。

```{toctree}
:hidden:
:maxdepth: 2

01-install-and-configure
02-first-readonly-check
03-hardfault-diagnosis
```
