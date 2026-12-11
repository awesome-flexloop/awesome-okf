---
okf_version: "0.2"
type: Example
title: 安装与配置 MCP 客户端
description: 两条安装路径（git 源码版 vs PyPI 发行版）的差异、MCP 配置写法，以及为什么两条路径能力不等价
tags: [McuBuddy, 安装, pip, MCP 配置, 工具集, 环境变量]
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
  - id: pypi-mcubuddy
    resource: "https://pypi.org/project/McuBuddy/"
---

# 安装与配置 MCP 客户端

> ⚠️ **本包未实测以下流程**。命令与配置来自博文（F-012~F-015）与官方 README / PyPI 页面，**未经本包在真实硬件环境复现**。执行前请自行确认环境。

## 前置条件

| 项 | 要求 |
|---|---|
| 操作系统 | 本地运行 McuBuddy 的计算机 |
| Python | 3.10 或更高版本 |
| MCU 开发板 | 需明确具体芯片型号 |
| 调试探针 | ST-Link、J-Link 或 CMSIS-DAP |
| 固件工程 | 建议准备带调试信息的 ELF/AXF 文件 |
| AI 客户端 | 支持 MCP 的 AI 编程客户端 |

使用 Keil 工程构建和下载能力还需要 Windows 和 Keil MDK（F-011、F-042）。

McuBuddy 是**本地** MCP 服务——运行它的计算机必须能直接访问目标工程、调试探针、串口和相关工具，不是远程云端调试服务（F-064）。

## 路径 A：从 git 安装（博文与 README main 的写法）

```bash
pip install "McuBuddy @ git+https://github.com/cunjun/McuBuddy.git"
```

使用 J-Link 的 Python 后端时需要额外安装可选依赖。为避免从不同来源装到不一致的版本，博文建议从同一个 Git 仓库安装（F-013）：

```bash
pip install "McuBuddy[jlink] @ git+https://github.com/cunjun/McuBuddy.git"
```

安装完成后确认 `McuBuddy` 命令已可在当前终端执行（即安装入口点已加入 PATH）。

## 路径 B：从 PyPI 安装

```bash
pip install McuBuddy
# J-Link 后端
pip install "McuBuddy[jlink]"
```

> ⚠️ **两条路径能力不等价**。核验发现：PyPI 当前页面显示版本为 **0.5.1**，而仓库 CHANGELOG 最新为 **0.6.1**（F-049、F-060）。两者在 probe-rs 能力范围上描述相反——main 分支称 sidecar 覆盖 Flash 与 RTT，PyPI 0.5.1 页面称「does not yet cover Flash, RTT, SWO」（F-059、F-061）。详见 [核验报告](../references/verification.md) V12/V13。

## 配置 MCP 客户端

**路径 A（git 安装）** 的配置形式（F-014）：

```json
{
  "mcpServers": {
    "McuBuddy": {
      "command": "McuBuddy",
      "args": []
    }
  }
}
```

**路径 B（PyPI 安装）** 的配置形式（F-060）：

```json
{
  "mcpServers": {
    "McuBuddy": {
      "command": "python",
      "args": ["-m", "McuBuddy"]
    }
  }
}
```

如果系统找不到 `McuBuddy` 命令，需要检查 PATH，或按项目文档配置 Python 虚拟环境和实际执行路径。Windows 源码检出场景下，官方建议显式配置虚拟环境的 Python 可执行文件与工作目录。

## 按需追加工具集

默认 `core` 配置只启用 `default` 工具集的 19 个稳定工具。需要额外功能时通过 `MCUBUDDY_TOOLSETS` 选择（F-015）：

```json
{
  "mcpServers": {
    "McuBuddy": {
      "command": "McuBuddy",
      "args": [],
      "env": {
        "MCUBUDDY_TOOLSETS": "probe,diagnose"
      }
    }
  }
}
```

三个约束（F-017、F-018）：

1. `core` 是默认工具配置，`MCUBUDDY_TOOLSETS` 用于**增加**领域工具，不是启用全部工具的开关。
2. 工具集在 MCP Server **启动时确定**，修改配置后需要重启客户端或重新启动 MCP 服务。
3. 可选值：`probe`、`diagnose`、`build_flash`、`rtos`、`logs`、`experimental`（`default` 始终存在）。

## 常见工具集组合

| 目的 | 建议追加 |
|---|---|
| 只做环境检查与只读诊断 | 不追加（19 个默认工具够用） |
| 读寄存器、内存、设断点、单步 | `probe` |
| HardFault / 启动失败 / 外设诊断 | `diagnose` |
| 查 FreeRTOS 任务与栈使用 | `rtos` |
| 读 UART / RTT / SWO 日志 | `logs` |
| Keil 构建、烧录、Flash 校验 | `build_flash`（需 Windows + Keil MDK） |

## 下一步

[02 首次只读检查](02-first-readonly-check.md)——环境配置正确后，先做一次不写 Flash 的检查。
