---
okf_version: "0.2"
type: Example
title: 首次只读检查
description: 第一次使用时先做环境与硬件连接检查的提示词模板，以及「只读」为什么仍可能暂停目标
tags: [McuBuddy, 只读检查, 提示词, 探针, 环境检查, 安全]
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
---

# 首次只读检查

> ⚠️ **本包未实测以下流程**。提示词模板来自博文（F-027 及第四节），工具序列来自官方 README，**未经本包在真实硬件环境复现**。

## 为什么第一次不要直接改代码

博文第四节明确建议：第一次使用时，**不建议直接让 AI 修改代码或烧录固件**。更稳妥的方式是先检查环境和硬件连接。

理由在 [02 工具面与安全模型](../concepts/02-tool-surface-and-safety.md) 里说过：工具按五类分级，持久性破坏类（Flash 擦除、固件下载）必须显式确认（F-034、F-038）。先确认环境正确，再谈动手。

## 提示词模板（博文原样）

```text
使用 McuBuddy 检查当前 MCU 调试环境。

首先检查：
1. McuBuddy 是否正常工作。
2. 当前连接了哪些调试探针。
3. 当前工程和目标芯片信息是否明确。
4. 是否能够识别目标 MCU。

先执行环境检查和必要的只读操作，
不要修改内存，不要复位目标，不要擦写 Flash。

如果缺少必要信息，请先告诉我。
```

这个模板有三个可复用的写法：

1. **把检查项编号列出来**——AI 有明确的完成标准，不会自行扩大范围。
2. **把禁止动作写死**——「不要修改内存，不要复位目标，不要擦写 Flash」比「请小心」有效得多。
3. **允许 AI 报告缺失信息**——「如果缺少必要信息，请先告诉我」避免它靠猜补全。

## 官方推荐的首轮工具序列

README 给出的只读检查序列（目标芯片以 `py32f030x8` 为例）：

```text
doctor()
list_connected_probes()
match_chip_name("py32f030x8")
configure_probe(target="py32f030x8", backend="pyocd")
probe_connect(target="py32f030x8")
read_stopped_context()
```

其中 `probe_connect` 与 `read_stopped_context` 在默认 `core` profile 中可用——不需要追加工具集。

> ⚠️ **注意**：`read_stopped_context()` 在安全分类里是 `read-only`，但官方明确说「Reading a stable stopped context may halt the target, so it is still execution-changing」（F-036）。如果设备正在执行重要任务，这一步会打断它。

## 什么时候必须改成非侵入式

博文给的判据（F-039）：目标板连接电机、继电器、执行器等外部设备时，建议**默认只进行只读检查**。

这种场景下应把提示词改成：

```text
使用 McuBuddy 检查当前 MCU 调试环境。

只做非侵入式探针发现和环境检查：
- 列出已连接的调试探针
- 确认目标芯片型号与工程信息
- 检查 McuBuddy 自身配置

严格禁止：暂停目标（halt）、复位目标、读取停止上下文、
写入任何寄存器或内存、擦除或烧录 Flash。

设备正在驱动电机，任何执行状态变化都可能导致危险。
如果需要读取 CPU 上下文，请先告诉我影响，我确认后再执行。
```

关键差别是**显式排除 `read_stopped_context`**——它在分类上只读，但会 halt 目标。

## 期望的输出

按官方 PROJECT_GUIDE 的四段式报告顺序（F-066）：

```text
Evidence:                          ← 观察到什么（探针列表、芯片匹配结果、配置状态）
- ...

Interpretation:                   ← 怎么理解
- ...

Missing or uncertain evidence:     ← 还缺什么（ELF 路径？SVD 文件？芯片型号？）
- ...

Next safe check and impact:        ← 下一步安全动作与影响
- ...
```

如果 AI 只给结论不给「缺什么」，说明它可能用猜测补全了空白——这是需要追问的信号。

## 下一步

[03 HardFault 排查](03-hardfault-diagnosis.md)——环境检查通过后，尝试一个实际的调试任务。
