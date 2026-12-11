---
okf_version: "0.2"
type: reference
title: P0 核心声明核验报告
description: "对《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》15 项 P0/P1 声明簇的官方源交叉核验——12 ✅ / 3 ⚠️ / 0 ❌，含口径四清单与残余不确定性"
tags: [核验报告, McuBuddy, MCP, MCU, 调试探针, Keil, FreeRTOS, probe-rs]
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
  - id: gh-readme
    resource: "https://github.com/cunjun/McuBuddy"
    title: "McuBuddy README（main）"
  - id: gh-tool-catalog
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/tool-catalog.generated.md"
    title: "McuBuddy Generated MCP Tool Catalog"
  - id: gh-support-matrix
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/support-matrix.md"
    title: "McuBuddy Support Matrix"
  - id: gh-architecture
    resource: "https://github.com/cunjun/McuBuddy/blob/main/docs/architecture.md"
    title: "McuBuddy Architecture"
  - id: gh-changelog
    resource: "https://github.com/cunjun/McuBuddy/blob/main/CHANGELOG.md"
    title: "McuBuddy Changelog"
  - id: pypi-mcubuddy
    resource: "https://pypi.org/project/McuBuddy/"
    title: "McuBuddy · PyPI"
---

# P0 核心声明核验报告

**核验日期**：2026-12-11　**核验方法**：WebFetch 官方仓库文档（README / Tool Reference / Generated Catalog / Support Matrix / Architecture / Changelog / PROJECT_GUIDE）+ PyPI 页面交叉核验
**信源距离总评**：博文为**技术自媒体对开源项目的介绍性综述**（信源距离第三类「第三方综述」），作者未声称亲手实测；项目方为**开源项目自述**（第一方文档）。因此核验目标是「博文转述是否忠实于官方文档」，而非「官方声明是否被独立第三方证实」——后者不在本包可核范围内，硬件实测结论一律标注为**项目方自述**。

> ⚠️ **本包不含任何独立硬件实测**。所有「已验证」表述均指项目方在 `docs/support-matrix.md` 与 `src/McuBuddy/validation/*.json` 中登记的自述记录。

---

## 一、核验结论总表

| 编号 | 声明 | 结论 | 关键依据 | 对应 F |
|------|------|-----|---------|-------|
| V1 | McuBuddy 是面向 MCU 板级调试的**本地** MCP Server，非 IDE / 编译器 / 自研调试器 | ✅ verified | README 首段定义；architecture.md 明确「exposes MCP only over local `stdio`」，不提供 HTTP/SSE/WebSocket 监听；PROJECT_GUIDE 称「McuBuddy is not a compiler, probe driver, or complete production-line test system」 | F-006 / F-007 / F-064 |
| V2 | 默认 `core` 配置只启用 `default` 工具集的 **19 个**稳定工具 | ✅ verified | `tool-catalog.generated.md` 的 `default` 段逐行计数为 19，与 README「starts with 19 stable tools in the `default` toolset」、support-matrix「19 stable discovery, configuration, connection, lifecycle, and stopped-context tools」三处一致 | F-016 / F-052 |
| V3 | 共 **7 个**工具集，`MCUBUDDY_TOOLSETS` 用于追加而非全量开关 | ✅ verified | tool-reference 与 generated catalog 均列 `default`/`probe`/`diagnose`/`build_flash`/`rtos`/`logs`/`experimental`；README 明示「there is no aggregate compatibility profile for the complete compatibility catalog」 | F-017 / F-018 |
| V4 | 工具集在 MCP Server 启动时确定，修改后需重启 | ✅ verified | README「The selection is fixed for the MCP server process lifetime」；architecture.md「the registered surface is immutable for that process」 | F-018 |
| V5 | 底层后端为 pyOCD / J-Link / Keil MDK / probe-rs（Rust sidecar） | ✅ verified | README「Backends and Hardware Validation」表四行；architecture.md 记录 sidecar 经 stdio 交换版本化 newline-delimited JSON-RPC，协议 v2 | F-021 / F-059 |
| V6 | MCP 不是直接调用 Keil 或操作 ST-Link 的底层协议 | ✅ verified | README 原文「MCP is not a protocol for invoking Keil. The AI calls `McuBuddy` through MCP; `McuBuddy` then uses Keil MDK through `UV4.exe`, pyOCD, J-Link, or another internal backend」 | F-020 / F-024 |
| V7 | Keil 构建与下载依赖 Windows + Keil MDK，经 `UV4.exe` 调用 | ✅ verified | README「Keil build and download features require Windows with Keil MDK installed. McuBuddy invokes µVision through `UV4.exe`, including in Keil MDK v5 installations」；support-matrix 已知限制同述 | F-024 / F-042 |
| V8 | 重点验证硬件为 STM32L496VETx + ST-Link/pyOCD、STM32F103C8 + J-Link；STM32F103ZE 与 PY32F030X8 仅为预检配置 | ✅ verified | support-matrix「Hardware-validated targets」两节 + 「Target preflight support」四 profile；README 原文「"Implemented in code" does not mean "validated on every board."」 | F-040 / F-041 |
| V9 | 安全模型分 **5 类**操作，持久性破坏类须显式确认 | ✅ verified | README「Safety Model」表五行（Read-only / Execution-changing / Runtime-state write / Persistent destructive operation / Host process），与博文五类一一对应 | F-034 / F-038 / F-063 |
| V10 | 「只读」不等于零影响：读取稳定停止上下文可能暂停目标 | ✅ verified | README「Reading a stable stopped context may halt the target, so it is still execution-changing」——与博文 F-036 完全一致 | F-035 / F-036 |
| V11 | 工具会区分硬件限制 / 固件不适用 / 配置问题 / 工具故障 / 证据不足五类边界 | ✅ verified | tool-reference「Evidence Packages」：`category` 取值 `hardware_limit`、`firmware_not_applicable`、`configuration`、`tool_failure`、`insufficient_evidence`，并称「Treat a missing capability as an explicit result, not as evidence that the firmware is defective」 | F-045 |
| V12 | probe-rs 为扩展预览能力，实机验证与正式二进制待完善 | ⚠️ **口径随版本漂移** | support-matrix（main）：sidecar 基于 probe-rs 0.31，覆盖 Flash 与 RTT，ESP32 实机验证与打包二进制 outstanding；**但 PyPI 0.5.1 页面称「does not yet cover Flash, RTT, SWO, or an official binary release」**——两处对 Flash/RTT 覆盖的表述相反 | F-043 / F-059 / F-061 |
| V13 | 项目提供 Python 安装方式 | ⚠️ **两条安装路径并存** | 博文与 README（main）给 `pip install "McuBuddy @ git+https://github.com/cunjun/McuBuddy.git"`；**PyPI 页面给 `pip install McuBuddy`（0.5.1）**，且 MCP 配置写 `{"command":"python","args":["-m","McuBuddy"]}` 而非 `{"command":"McuBuddy"}` | F-012 / F-013 / F-014 / F-060 |
| V14 | 「19 个稳定工具」在官方文档内部存在一处计数不一致 | ⚠️ **文档内部漂移** | `tool-reference.md` 的「Core tools」列表只列 **18** 项（缺 `get_runtime_config`），而 generated catalog 的 `default` 段为 **19** 项、README 亦称 19。generated catalog 为运行时生成物，应以它为准 | F-052 / F-054 |
| V15 | 项目成熟度与许可 | ✅ verified（补充事实） | PyPI 标注「This project is still in Alpha」；LICENSE 为 MIT，基于 `SolarWang233/mcudbg` 延续；CHANGELOG 最新 0.6.1（2026-08-13） | F-048 / F-049 / F-062 |

**汇总**：15 项中 **12 ✅ / 3 ⚠️ / 0 ❌**。无勘误项——博文对官方文档的转述忠实，三项 ⚠️ 全部源于**官方自身在不同版本/不同文档间的口径漂移**，不是博文的错误。

---

## 二、口径四清单

### 清单 ① 日期/版本表

| 项 | 博文口径 | 官方源口径 | 处理 |
|----|---------|-----------|------|
| 博文发布时间 | 2026-12-09 19:02 | 公众号页面时间戳一致 | 无差异 |
| 项目版本 | 博文未给版本号，只说「截至本文参考的项目版本」 | CHANGELOG 最新 0.6.1（2026-08-13）；PyPI 显示 0.5.1 | 正文并列两口径：**仓库 main 为 0.6.1，PyPI 已发布版本为 0.5.1**，两者能力描述不同（见 V12/V13） |
| 项目起始 | 博文未提 | CHANGELOG 0.1.0（2026-03-31）首次在 STM32L496VETx + ST-Link 上做真实硬件验证 | 作为补充事实登记 F-049 段 |

### 清单 ② 成效数字溯源表

| 项 | 博文口径 | 独立出处 | 处理 |
|----|---------|---------|------|
| 「19 个稳定工具」 | 博文称默认启用 19 个 | 官方 generated catalog / README / support-matrix 三处一致 | ✅ 可核，保留 |
| 「104 个 MCP 工具名」 | 博文未提 | CHANGELOG 0.5.0 自述「Preserved all 104 MCP tool names, parameters, and schemas」 | ⚠️ **项目方自述的历史快照**，非当前计数；当前 generated catalog 合计 118 项（F-053）。正文不得把 104 当作当前工具总数 |
| 「118 项工具」 | 本包派生 | generated catalog 按工具集逐行计数 | 📐 派生值，标注来源为生成物目录 |
| 提效倍数 / 节省工时 | **博文全文无任何成效数字** | — | 无需核验；本包不引入任何效率承诺 |

### 清单 ③ 口径对照表

| 项 | 博文口径 | 官方口径 | 差异性质 |
|----|---------|---------|---------|
| probe-rs 能力 | 「部分目标的实机验证以及正式发布二进制仍有待完善」 | main：覆盖 Flash 与 RTT，ESP32 实机验证 + 打包二进制 outstanding；PyPI 0.5.1：不覆盖 Flash/RTT/SWO | **版本漂移**，非冲突。读者按哪条装，结论就不同 |
| 安装入口 | `pip install "McuBuddy @ git+..."` + `"command": "McuBuddy"` | PyPI：`pip install McuBuddy` + `"command": "python", "args": ["-m", "McuBuddy"]` | **两条路径**，博文只写了 git 路径 |
| 「已验证」的范围 | 博文称「重点验证的硬件组合包括……」 | support-matrix 原文强调「Implemented in code does not mean validated on every board」 | 口径一致；本包正文保留这句限定 |
| RTOS 支持 | 博文称「项目目前主要针对 FreeRTOS」 | support-matrix：pyOCD Yes / J-Link **Partial**；裸机固件返回 `firmware_not_applicable` | 博文未提 J-Link 为 Partial，本包在 concepts/03 补齐 |
| SWO | 博文称「部分 J-Link SWO 日志」 | support-matrix：pyOCD「No current public path」、J-Link Partial，且文本捕获受板级 `PB3/TRACESWO` 限制 | 博文表述偏简，本包补齐 pyOCD 无公开路径这一条 |

### 清单 ④ 引文逐字核对表

| 引文 | 出处 | 核对 |
|------|------|------|
| 「MCP 并不是用来直接调用 Keil 或操作 ST-Link 的底层协议」 | 博文第三节 | 官方 README 英文原句「MCP is not a protocol for invoking Keil.」——博文为**中文意译**，未加引号冒充原文，✅ |
| 「目标预检配置不等于完整的实机验证」 | 博文第六节 | 官方 README「"Implemented in code" does not mean "validated on every board."」——意译且未加引号，✅ |
| 「AI 可以帮助执行调试操作，但不能替代开发者对真实硬件的安全责任」 | 博文第五节 | 官方 README「Automation does not replace engineering responsibility. Humans remain responsible for goals and acceptance criteria, wiring and power safety, high-risk operation approval, code review, and new environment validation.」——博文为压缩意译，✅ |
| 项目地址 `https://github.com/cunjun/McuBuddy` | 博文首段与文末 | 与仓库实际地址一致，✅ |

> 博文全文**未出现加引号的官方原文引用**，也未把项目方自述改写为第三方实测结论，引文层面无失真。

---

## 三、残余不确定性

1. **无独立硬件实测**：本包所有硬件能力结论均来自项目方自述文档与 `validation/*.json` 登记记录，未经本包复现。STM32L496VETx 与 STM32F103C8 之外的芯片组合一律视为**未验证**。
2. **版本口径未冻结**：仓库 main（0.6.1）与 PyPI（0.5.1）在 probe-rs 能力、安装命令、MCP 配置三处描述不同。读者按博文命令从 git 安装得到的是 main 快照，按 `pip install McuBuddy` 得到的是 0.5.1，二者能力不等价。
3. **工具数量随版本变化**：博文自己也提示「工具数量、名称和能力可能随版本变化」。19（default）与 118（全目录）均为主文档当前快照值，104 为 0.5.0 的历史快照值。
4. **官方文档内部存在一处计数漂移**：`tool-reference.md` 的 Core tools 列表为 18 项，generated catalog 为 19 项。本包以生成物为准，并在 concepts/02 明示该差异。
5. **Windows 依赖未在非 Windows 环境验证**：Keil 路径（`UV4.exe`）无法在本包环境复现，pyOCD / J-Link 后端亦未实测。
6. **Alpha 阶段**：PyPI 明确标注 Alpha，接口与工具集可能发生破坏性变更。

## 四、状态裁决

| 维度 | 裁决 |
|------|------|
| status | **draft**（0 ❌、12 ✅、3 ⚠️ 且 ⚠️ 全部源于官方自身版本漂移；核心声明全部成立，但缺独立实测） |
| 是否 flagged | **否**——无核心声明核验失败；⚠️ 项均已在正文与本报告落实双口径 |
| stale_after | **2027-06-30**；触发提前复核：① PyPI 发布版本与 main 的 probe-rs 能力描述收敛或继续分叉；② default 工具集数量变化；③ 项目脱离 Alpha；④ 出现独立第三方的硬件实测报告 |
