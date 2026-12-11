---
okf_version: "0.2"
type: reference
title: 信源登记与事实清单
description: "《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》主信源元信息与 F-001~F-066 全部事实（O/V/S 三类），逐条核验状态"
tags: [信源登记, 事实清单, McuBuddy, MCP, MCU, 博文核验]
generated:
  by: "seven-concepts-cmd"
  at: "2026-12-11T10:40:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: mp-mcubuddy
    resource: "https://mp.weixin.qq.com/s/c_shHosWQDH80qzt-Ru3Gg"
    title: "McuBuddy：专为 MCU 开发打造的开源 AI 调试助手"
    author: "二进制人生（公众号「二进制人生」）"
    date: "2026-12-09T19:02+08:00"
    accessibility: "public"
  - id: gh-readme
    resource: "https://github.com/cunjun/McuBuddy"
    title: "McuBuddy — AI-Powered MCU and Embedded Firmware Debugging MCP Server（README）"
    accessibility: "public"
  - id: gh-tool-reference
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/tool-reference.md"
    title: "McuBuddy Tool Reference"
    accessibility: "public"
  - id: gh-tool-catalog
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/tool-catalog.generated.md"
    title: "McuBuddy Generated MCP Tool Catalog"
    accessibility: "public"
  - id: gh-support-matrix
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/support-matrix.md"
    title: "McuBuddy Support Matrix"
    accessibility: "public"
  - id: gh-architecture
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/architecture.md"
    title: "McuBuddy Architecture"
    accessibility: "public"
  - id: gh-changelog
    resource: "https://github.com/cunjun/McuBuddy/blob/main/CHANGELOG.md"
    title: "McuBuddy Changelog"
    accessibility: "public"
  - id: pypi-mcubuddy
    resource: "https://pypi.org/project/McuBuddy/"
    title: "McuBuddy · PyPI"
    accessibility: "public"
---

# 信源登记与事实清单

> 主信源：微信公众号「二进制人生」博文《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》（2026-12-09 19:02，原创）。
> 事实分类：**O**=客观事实（博文叙述）｜**V**=作者观点/判断｜**S**=官方/第三方口径。
> 核验：✅ 官方源一致 ｜ ⚠️ 口径/时效/性质差异 ｜ ❌ 与官方源冲突（勘误）｜ ➖ 无需外部核验。
> 计数说明：F-053 的「合计 118 项」为本包对官方生成目录逐行计数所得（派生值），在 spec `facts.md` 中标为 📐；其余 ✅ 均指可在官方源原文中直接复核。
> 本清单与 spec `facts.md` 保有**同编号集合**（F-001~F-066），V 阶段正则比对一致。

## 信源清单

| source_id | 类型 | 标题 | 可达性 | 用途 |
|---|---|---|---|---|
| mp-mcubuddy | 博文（主信源） | McuBuddy：专为 MCU 开发打造的开源 AI 调试助手 | public，无需登录/验证码/邀请码 | A–G 段事实来源 |
| gh-readme | 官方仓库 README | McuBuddy README（main） | public | 定位、安全模型、Quick Start、后端与验证 |
| gh-tool-reference | 官方文档 | Tool Reference | public | 工具分组清单、参数约束 |
| gh-tool-catalog | 官方生成物 | Generated MCP Tool Catalog | public | 工具集归属与 default 工具计数真值 |
| gh-support-matrix | 官方文档 | Support Matrix | public | 硬件验证记录、能力矩阵、已知限制 |
| gh-architecture | 官方文档 | Architecture | public | 三层结构、stdio-only、fail-closed 目录 |
| gh-changelog | 官方文档 | Changelog | public | 版本时间线、104 工具名保留记录 |
| pypi-mcubuddy | 包索引 | McuBuddy · PyPI | public | 已发布版本、安装命令、Alpha 标注 |

## A. 博文元信息（F-001 ~ F-005）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-001 | O | 博文标题《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》。 | ➖ |
| F-002 | O | 署名公众号「二进制人生」，带「原创」标记。 | ➖ |
| F-003 | O | 发布时间 2026-12-09 19:02，IP 属地广东。 | ➖ |
| F-004 | O | 正文分八节：一、能做什么；二、实用价值；三、如何连接；四、怎么用；五、安全；六、不足；七、可学什么；八、写在最后。 | ➖ |
| F-005 | O | 项目地址 `https://github.com/cunjun/McuBuddy` 在首段与文末各出现 1 次。 | ➖ |

## B. 博文对项目的定位陈述（F-006 ~ F-011）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-006 | O | 博文称 McuBuddy 是「面向 MCU 板级调试的本地 MCP Server」。 | ✅ |
| F-007 | O | 博文称它「不是一个新的 IDE，也不是一个 MCU 编译器，更不是用 AI 重新实现了一套调试器」。 | ✅ |
| F-008 | O | 博文列 9 个能力方向：调试探针、CPU 调试、寄存器与内存、故障分析、外设调试、RTOS 调试、日志采集、工程构建、固件烧录。 | ✅ |
| F-009 | V | 博文称最值得关注的是「McuBuddy 不只是让 AI 调用几个命令，而是尝试让 AI 获得真实 MCU 的运行状态」。 | ➖ |
| F-010 | V | 博文称 AI 给出的仍是「基于证据的辅助诊断，不能保证每次都能直接找到根因」。 | ✅ |
| F-011 | O | 博文第四节列 6 项基本使用条件：本地计算机、Python、MCU 开发板、调试探针、固件工程、AI 客户端。 | ✅ |

## C. 安装与配置（F-012 ~ F-018）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-012 | O | 博文安装命令为 `pip install "McuBuddy @ git+https://github.com/cunjun/McuBuddy.git"`。 | ✅ |
| F-013 | O | 博文 J-Link 可选依赖命令为 `pip install "McuBuddy[jlink] @ git+https://github.com/cunjun/McuBuddy.git"`。 | ✅ |
| F-014 | O | 博文 MCP 配置为 `{"mcpServers":{"McuBuddy":{"command":"McuBuddy","args":[]}}}`。 | ✅ |
| F-015 | O | 博文给出带 `env` 的配置示例，`MCUBUDDY_TOOLSETS` 取值 `"probe,diagnose"`。 | ✅ |
| F-016 | O | 博文称默认 `core` 配置只启用 `default` 工具集中的 19 个稳定工具。 | ✅ |
| F-017 | O | 博文列 7 个工具集及用途：default（环境检查/配置/连接/会话管理，始终启用）、probe、diagnose、build_flash、rtos、logs、experimental。 | ✅ |
| F-018 | O | 博文称工具集在 MCP Server 启动时确定，修改配置后需重启客户端或 MCP 服务。 | ✅ |

## D. 架构（F-019 ~ F-024）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-019 | O | 博文把系统分为四层：AI 客户端、MCP Server、Python Runtime、底层工具与硬件后端。 | ✅ |
| F-020 | O | 博文称「MCP 并不是用来直接调用 Keil 或操作 ST-Link 的底层协议」。 | ✅ |
| F-021 | O | 博文列 4 个底层后端：pyOCD、J-Link、Keil MDK、probe-rs（可选 Rust sidecar）。 | ✅ |
| F-022 | O | 博文称 ELF/AXF 与 CMSIS-SVD 是调试过程的辅助文件，不是调试工具后端。 | ✅ |
| F-023 | O | 博文称 Session 用于管理探针、ELF、SVD、日志和配置等状态，安全控制负责约束不同类型的操作。 | ✅ |
| F-024 | O | 博文称项目通过 `UV4.exe` 调用 µVision。 | ✅ |

## E. 场景与证据链（F-025 ~ F-032）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-025 | O | 博文列 HardFault 排查需查看的 5 类信息：CFSR/HFSR 等故障状态寄存器、堆栈中的异常现场、PC/LR/SP 等 CPU 寄存器、出错地址对应的函数与源码位置、当前任务的调用栈。 | ✅ |
| F-026 | O | 博文称 DWARF 可将机器地址映射回函数、源码行以及部分变量信息。 | ✅ |
| F-027 | O | 博文给出 HardFault 分析提示词，末句为「先分析问题，不要修改代码或烧录固件」。 | ✅ |
| F-028 | O | 博文列 FreeRTOS 4 类检查：运行了哪些任务、哪些处于运行/就绪/阻塞状态、任务栈使用情况、当前任务上下文。 | ✅ |
| F-029 | O | 博文称 RTOS 分析依赖与当前固件匹配的 ELF/AXF 调试符号，且项目目前主要针对 FreeRTOS。 | ✅ |
| F-030 | O | 博文称 CMSIS-SVD 文件需与目标芯片匹配，项目支持通过 CMSIS-Pack 等方式查找芯片描述文件。 | ✅ |
| F-031 | O | 博文列 Keil 六步：发现 `.uvprojx`/`.uvproj`、选择 Target、调用 Keil MDK 构建、获取构建日志、下载固件、校验 Flash 内容。 | ✅ |
| F-032 | O | 博文称完整链路为「问题分析 → 硬件证据采集 → 代码修改 → 工程构建 → 固件烧录 → 实机验证」。 | ✅ |

## F. 安全模型（F-033 ~ F-039）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-033 | O | 博文列 6 类风险：错误选择目标芯片、对正在运行的设备暂停或复位、写入错误的外设寄存器、擦除错误的 Flash 区域、烧录不匹配的固件、对连接电机/继电器等执行器的设备发送危险指令。 | ✅ |
| F-034 | O | 博文列 5 类操作分类：只读操作、执行状态变化、运行时写入、持久性破坏、主机进程操作。 | ✅ |
| F-035 | O | 博文称只读操作「仍需考虑读取是否会影响目标状态」。 | ✅ |
| F-036 | O | 博文称某些为获取稳定 CPU 上下文而执行的操作可能会暂停目标 MCU，不属于真正意义上的非侵入式只读操作。 | ✅ |
| F-037 | O | 博文列 5 条使用原则：先确认芯片型号与探针、优先收集证据再决定暂停或修改、修改代码前先分析原因、烧录前确认目标/固件/恢复方案、对执行器设置独立保护与安全恢复机制。 | ✅ |
| F-038 | O | 博文称涉及 Flash 擦除、固件下载等具有持久性影响的操作必须经过明确授权。 | ✅ |
| F-039 | O | 博文称目标板连接电机、继电器、执行器等外部设备时建议默认只进行只读检查。 | ✅ |

## G. 已知不足（F-040 ~ F-046）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-040 | O | 博文称重点验证的硬件组合为 STM32L496VETx + ST-Link/pyOCD、STM32F103C8 + J-Link。 | ✅ |
| F-041 | O | 博文称另提供 STM32F103ZE 与 PY32F030X8 的目标预检配置，并称「目标预检配置不等于完整的实机验证」。 | ✅ |
| F-042 | O | 博文称 Keil 构建和下载依赖 Windows 环境与已安装的 Keil MDK。 | ✅ |
| F-043 | O | 博文称 probe-rs 属扩展预览能力，已有协议和适配器测试，部分目标的实机验证与正式发布二进制仍有待完善。 | ✅ |
| F-044 | O | 博文称 McuBuddy 不等同于一套完整的产线测试系统，也不能代替专业硬件测试设备、测试夹具和独立安全保护。 | ✅ |
| F-045 | O | 博文称工具会区分硬件限制、固件不适用、配置问题、工具故障和证据不足五类情况。 | ✅ |
| F-046 | V | 博文第七节提出三个可迁移方向：把已有工具链封装成 MCP 工具、AI 调试以证据为基础、把思路扩展到 RK3588/BM1684X 等嵌入式 Linux 边缘 AI 设备。 | ➖ |

## H. 官方源核验补充（F-047 ~ F-066）

| F编号 | 类型 | 事实 | 核验 |
|-------|------|------|------|
| F-047 | S | GitHub README 标题为「McuBuddy — AI-Powered MCU and Embedded Firmware Debugging MCP Server」，副标题为「Extend AI from firmware analysis to real MCUs, closing the loop across diagnosis, code changes, build, flashing, and validation in verified environments.」 | ✅ |
| F-048 | S | 仓库 LICENSE 为 MIT；README 致谢段称 McuBuddy 基于 `SolarWang233/mcudbg` 并延续其 MIT 许可工作。 | ✅ |
| F-049 | S | CHANGELOG 最新条目为 0.6.1（2026-08-13）。 | ✅ |
| F-050 | S | CHANGELOG 0.6.0（2026-08-05）新增 probe-rs 的 ESP32 flashing、RTT capture、post-debug cleanup，以及 `collect_crash_evidence`/`collect_startup_evidence`/`collect_peripheral_evidence`/`collect_rtos_evidence` 四个证据包入口。 | ✅ |
| F-051 | S | CHANGELOG 0.5.0（2026-07-17）记录执行边界重构后「Preserved all 104 MCP tool names, parameters, and schemas」。 | ✅ |
| F-052 | S | `docs/tool-catalog.generated.md` 的 `default` 工具集列出 19 项：configure_elf、configure_probe、disconnect_all、doctor、elf_load、finish_debug_session、first_contact、get_runtime_config、get_target_info、inspect_project_memory、list_connected_probes、list_tool_safety、list_validation_records、match_chip_name、pack_diagnose、probe_connect、read_stopped_context、svd_load、write_project_memory。 | ✅ |
| F-053 | S | generated catalog 按工具集计数：build_flash 16、default 19、diagnose 11、experimental 6、logs 11、probe 51、rtos 4，合计 118 项。 | ✅ |
| F-054 | S | `docs/tool-reference.md` 的「Core tools」项目符号列表只列 18 项，未含 `get_runtime_config`。 | ⚠️ |
| F-055 | S | `docs/support-matrix.md` 记录 STM32L496VETx + ST-Link 已验证 ELF/DWARF 符号映射、源码级单步、SVD 寄存器检查与字段写、Flash 擦/写/校验、RTT 日志捕获、RTOS 任务列表与上下文、`diagnose_*` 流程、pyOCD GDB server。 | ✅ |
| F-056 | S | support-matrix 记录该板已验证 7 种 FreeRTOS 同步模式：queue、binary semaphore、software timer、event group、task notify、mutex、ISR-to-task notify。 | ✅ |
| F-057 | S | support-matrix 记录 STM32F103C8 + J-Link 的 RTOS 任务列表/上下文为「有实现覆盖但尚未成为该板主要硬件验证工作流」，SWO 文本捕获受板级 `PB3/TRACESWO` 限制。 | ✅ |
| F-058 | S | support-matrix 能力表记录：SWO log read 在 pyOCD 为「No current public path」、在 J-Link 为 Partial；DWT cycle counter 在 pyOCD 为「No current public path」、在 J-Link 为 Yes。 | ✅ |
| F-059 | S | support-matrix 记录 probe-rs sidecar 使用 `probe-rs` 0.31，覆盖 ARM/RISC-V/Xtensa 架构发现、核选择、核控制、寄存器、内存、硬件断点、Flash 与 RTT；ESP32 实机验证与打包发布二进制仍 outstanding。 | ✅ |
| F-060 | S | PyPI 页面显示包版本 McuBuddy 0.5.1，安装命令为 `pip install McuBuddy`，MCP 配置为 `{"command":"python","args":["-m","McuBuddy"]}`。 | ⚠️ |
| F-061 | S | PyPI 0.5.1 页面称 probe-rs sidecar「does not yet cover Flash, RTT, SWO, or an official binary release」。 | ⚠️ |
| F-062 | S | PyPI 页面标注「This project is still in Alpha」。 | ✅ |
| F-063 | S | README 安全模型表列 5 类：Read-only（无需确认）、Execution-changing（不写 Flash 但改变执行状态）、Runtime-state write（需显式确认）、Persistent destructive operation（需显式确认）、Host process（启停本机进程）。 | ✅ |
| F-064 | S | `docs/architecture.md` 记录三层结构：MCP 应用层（`McuBuddy.server`）、MCP 注册层（`McuBuddy.mcp_tools`）、领域工具层（`McuBuddy.tools`）；并称仅通过本地 `stdio` 暴露 MCP，不提供 HTTP/SSE/WebSocket 监听。 | ✅ |
| F-065 | S | architecture.md 称工具目录 fail-closed：新增 `@mcp.tool()` 回调在拥有显式策略与目录条目之前不会在任何 profile 中暴露。 | ✅ |
| F-066 | S | PROJECT_GUIDE 称「Installing only the Skill cannot debug hardware」，Skill 为可选工作流增强；报告顺序为 Evidence / Interpretation / Missing or uncertain evidence / Next safe check and impact。 | ✅ |

## 核验统计

| 计数项 | 值 |
|---|---|
| 事实总条数 | 66 |
| O（博文客观叙述） | 43 |
| V（作者观点/判断） | 3 |
| S（官方/第三方口径） | 20 |
| ✅ 官方源一致 | 56 |
| ⚠️ 口径差异 | 3 |
| ➖ 无需外部核验 | 7 |
| ❌ 冲突（勘误） | 0 |
