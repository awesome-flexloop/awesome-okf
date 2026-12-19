---
okf_version: "0.2"
type: Concept
title: "ASIC 时序闭合回路：用已布线时序反复改 RTL（openTPU 3.0 ns 与修复脚本）"
description: "以已布线时序为唯一反馈的 ASIC 时序闭合循环：可复用步骤、prompt 模板、3.0 ns 运行、四条 pitfalls，及本轮修复脚本与 asic.md 新 PPA 口径。"
tags: [openTPU, ASIC, 时序闭合, NanGate45, OpenROAD, CTS, 时序修复, PPA, AI智能体]
generated:
  by: "source-code-to-okf-wiki/E"
  at: "2026-12-19T12:00:00+08:00"
verified:
  by: "process:source-code-to-okf-wiki-v"
  at: "2026-12-19T22:20:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: opentpu-facts-delta
    resource: /references/facts-delta.md
    title: "openTPU 增量事实登记表 F-124~（d84db557）"
  - id: opentpu-pinned-delta
    resource: "https://github.com/FeSens/openTPU/tree/d84db55712aba0d40811d7762cb052f05d55b7e5"
    title: "openTPU 固定提交 d84db557"
---

openTPU 除了在 FPGA 卡上运行，也把同一份核 RTL 构建成芯片布局：NanGate45（45 nm）上的一个 ASIC 块。本轮（固定提交 `d84db557`）新增的 `docs/asic_timing_loop.md` 把这套物理设计从「跑一次流程拿 PPA」推进到「用已布线的时序反复改 RTL，直到时钟闭合」，并给出可以交给 coding agent 的完整 prompt。本文是对该文件、`docs/asic.md` 本轮变化与相关 tcl 脚本的静态走读，未运行任何 EDA、仿真或板卡；文中延迟、面积、功耗与通过数均为上游作者报告。

与上一轮的概念「ASIC 路径：NanGate45 + OpenROAD 流程与 PPA 数字」相比，本文关注的是**时序闭合的回路本身**：反馈从哪里来、每轮怎么改、哪些修复步骤属于流程而不是 RTL，以及 `asic.md` 的大核数字在本轮如何被改写。

## ASIC 在 openTPU 中的位置：AI 智能体端到端构建

README 新增的 `## ASIC flow` 一节（[README.md L213-L239](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/README.md#L213-L239)）给出最简口径：除 FPGA 卡外，openTPU 也构建一个 ASIC 块，位于开放 NanGate45（45 nm）单元库上，带 **33 个 SRAM 宏与约 56 万标准单元**（作者报告）；它由 AI 智能体从 SystemVerilog 源码端到端构建到已布线布局，只使用开源工具——Yosys 综合、OpenROAD 布局布线、以及 [OpenLayout](https://github.com/fenggev56/OpenLayout) 的 agent skills 做物理设计决策（F-209）。README 把这条流程画成一个闭环：RTL → synthesis → floorplan → macro placement（OpenLayout agents）→ place/CTS/route（timing repair）→ timing (STA) → 改 RTL 并位精确验证，再回到起点（F-209）。

每一步的职责在 README 中很具体（F-209）：

- **Synthesis**：RTL 变成库单元网表，SRAM 保持为硬宏；
- **Macro placement**：决定 33 个大型 SRAM 块在 die 上的位置，之后所有连线都受此影响，因此它既决定能否布通也决定能跑多快；
- **Place / CTS / route**：摆标准单元、建时钟树、画线，并沿途做时序修复（buffer、resize）；
- **STA**：静态时序分析，报告已布线布局最慢路径以及离时钟目标差多少。

README 把「逐步循环 + 可直接交给 coding agent 的 prompt + openTPU 运行记录 + pitfalls」指到 `docs/asic_timing_loop.md`（F-209）。上一轮的事实表已记下 target、工具版本与 freeze 口径（F-116）；本文不重复展开，只关注本轮增量。

## 可复用循环：已布线的时序是唯一反馈

[`docs/asic_timing_loop.md` L3-L13](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L3-L13) 开宗明义：布局阶段的估计或仅综合的时序不算反馈，只有已经布线的设计能说明延迟在哪里；在这个 block 上，最差路径一半以上的延迟来自综合阶段看不见的 repeaters；并且每个 RTL 改动在付出一次 P&R 代价之前要先做位精确验证（F-210）。该文档分三部分：第 1 节循环，第 2 节可交给 coding agent 的 prompt（任意项目、任意节点），第 3 节在 openTPU `nangate45-small` 上的运行记录——**3.0 ns 闭合：0 setup、0 hold 违例、布线后 0 DRC**（F-210）。

循环的步骤序列（F-211，[docs/asic_timing_loop.md L15-L51](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L15-L51)）：

| 阶段 | 要点 |
|---|---|
| Iteration 0（基线，不改 RTL） | ① Yosys 综合，SRAM 作硬宏；综合后检查宏数（RAM 被推断成触发器是经典静默失败）② 固定利用率/纵横比 floorplan 并摆 I/O pins ③ 规划 ≥2 个不同拓扑的宏放置，逐个过放置检查器（重叠、halo、pin 边朝向、对向 pin 间通道、核边缘），固定重试预算 ④ 每个通过候选跑 placement、CTS、routing，且必须做 timing repair（CTS 后与 global routing 后的 setup/hold repair；不可跳过，未修复的数字说明不了 RTL）⑤ 报告 routed WNS/TNS/违例端点总数并按下路径组（reg2reg、in2reg、reg2out、in2out）分解，另含 hold、DRC、area、power，以及每组最差路径逐 cell 的 fanout、cap、slew |
| Iteration N（改 RTL 或物理） | ① 读关键路径：把延迟拆成逻辑与 repeater（repair 插入的 buffer），命名路径首/中/尾的 RTL 信号，找出制造该路径的 RTL（仲裁后的高扇出、未寄存端口、长进位链、放置把通信单元拉远）② 决定改动（RTL 或宏/pin 放置）并预测效果；优先消除一类路径而非削一条路径 ③ 综合前严格验证：项目完整回归、对准参考模型位精确、每个模拟构建都启用了改动，结果必须与基线一致（同样的通过项与已知失败）；背压与顺序改动需要随机 stall 测试 ④ 其余保持不动重跑综合与 P&R（同 die、同宏放置、同约束、同脚本）⑤ 与上一轮比较、记录，回到 ① |
| Rules | 每轮只改一件事；保留每轮的 netlist、数据库、报告与 diff；每次跑同一组 STA view；并发 P&R 受机器限制（约 0.5 M-cell 的块每次约需 25 GB、2–3 小时） |

### Prompt 模板的结构

第 2 节先把 `<...>` 占位符填好，再把整段 prompt 交给 agent（F-212，[docs/asic_timing_loop.md L53-L92](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L53-L92)）。模板不是命令清单，而是把前节的契约压缩成五段：

1. **目标与回路定义**：`<TOP>`、`<REPO>`、`<CONFIG>`、`<CLOCK_NS>`；明确要求「routed timing report → 读关键路径 → 改 RTL 或宏放置 → 再跑综合与完整物理设计」，并写明 no placement-only or synthesis-only proxies。
2. **验证契约**：`<REGRESSION>` 对准 `<REFERENCE_MODEL>` 位精确，结果须与基线完全相同；若回归不模拟 ASIC top，就把改动做成参数并从模拟器的构建参数确认每个构建已启用。
3. **综合**：Yosys + 存储器宏作黑盒并在综合后检查数量；模板脚本 `<SYN_TEMPLATE>` 与工艺目录 `<PLATFORM_DIR>`。
4. **P&R**：使用 `<SKILLS>`；floorplan 用 `<UTIL>`% 与 `<ASPECT>`；生成 `<N_CANDIDATES>` 个宏放置候选，每个用 checker 预算 `<CHECK_BUDGET>` 次门禁；按 skills 模板跑 detailed placement、CTS、routing，不跳过 timing repair；逐候选报告各路径组 WNS/TNS/违例、hold、DRC、area、power 以及拆分逻辑与 repeater 的最差路径。
5. **迭代与产物**：迭代次数 `<N_ITER>`（0 表示只看初值）；后续迭代保持 die、最佳候选宏放置与约束不变，让差异只来自 RTL；并行上限 `<MAX_PARALLEL_PNR>`；结果、脚本与比较表 README 存到 `<RESULTS_DIR>`。

`<SKILLS>` 在 NanGate45 上取 OpenLayout 的 `skills/skills_Nangate45`：`1.macro_place/SKILL_planner.md` 与 `SKILL_checker.md`、`2.detail_place`、`3.post_detail_placement`（placement、CTS 与带 repair 的 routing 的 OpenROAD 模板）（F-212）。

## openTPU `nangate45-small` 的一次闭环：3.0 ns

被测块是 `rtl/asic/otpu_asic_top.sv` 配 `targets/nangate45-small.toml`（D 32、MCOLS 2、4 lanes、banked TMEM、`tools/asic/fakeram.py` 生成的 33 个 SRAM 宏），目标 3.0 ns，端口预算 20% 周期在块外，Yosys 0.69 + yosys-slang、OpenROAD v2.0-17598、NanGate45，利用率 60%、纵横比 1（die 2160 um 见方）（F-213）。

**Iteration 0（main `ffe997e`）** 给出两个宏放置候选，且都首次通过 checker：candA 把 TMEM 的 12 个宏放顶部无 pin 边的 2×6 带、三个 pin-to-pin 通道各围绕一个拷贝、DMA line buffer 在带下近 port B、quantizer RAM 在右下角、ACT RAM 与 MXU FIFO 在左下相对；candB 把 TMEM 放两个角块（F-213）。routed 3.0 ns 的结果（作者报告，F-213，[L94-L128](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L94-L128)）：

| routed, 3.0 ns | candA | candB |
|---|---|---|
| setup WNS / TNS / violators | -0.698 / -12.84 / 21 | -0.753 / -968.29 / 4170 |
| of which reg2reg | 0（worst +0.053） | 4149（worst -0.535） |
| of which reg2out（`sw_wdata`、`sw_req`） | 21（worst -0.698） | 21 |
| hold WNS / violators, DRC | -0.006 / 1, 1 | -0.034 / 16, 1 |

candB 输在放置：DMA 状态跨 die 到每个 TMEM 拷贝（最差路径 2.11 ns 为 repeaters）；candA 的寄存器路径满足，21 个违例全是 SW 端口（F-213）。关键路径上，`sw_wdata` 来自 quantizer 的 QST scale-row word（`otpu_quant` 的 `dword`，组 max 经 `dval`，约 1.3 ns 加法与比较），`sw_req` 来自 TMEM grant，两者都无寄存器直接出块，端口 0.6 ns 片外预算占余下部分（F-213）。

**Iteration 1（`SW_REG`）**（[L130-L148](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L130-L148)）只改一处 RTL：`otpu_slice` 把 SW 端口输出（`sw_req / sw_addr / sw_wdata / sw_be`）放到触发器后；寄存器在空或排空时接收写（仲裁看到 `sw_rdy_i = !sw_v || sw_rdy`），被持有的写算 DRAM 尚未接收的写（`wr_idle_i = wr_idle && !sw_v`），因此 QST、HALT CHAIN、WAITW 超时只在 DRAM 收到后结束，只有 loader 复位清除它（F-214）。这一轮先把它做成参数 `SW_REG`（仅 `nangate45-small` 的 target 打开，仿真 `OTPU_SW_REG=1`），如今已无条件：所有 target 构建（含卡 FPGA 构建）与所有仿真都启用，参数已移除（F-214）。验证记录（作者报告）：`tests/test_rtl.py` 131 passed 加 main 的 2 个已知失败（`test_additive_mask_block_rtl` 在该 target ACT RAM 上报 "QACT out of ACT RAM bounds"），全部 19 个模拟构建带 `-GSW_REG=1`（其中 3 个在 AXI 内存路径带随机 stall），`tests/test_quant_rtl.py` 30 passed（F-214）。

结果对比（candA routed，3.0 ns，作者报告，F-215，[L150-L167](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L150-L167)）：

| 指标 | iteration 0 | iteration 1（`SW_REG`） |
|---|---|---|
| setup WNS / TNS / violators | -0.698 / -12.84 / 21 | **+0.001 / 0 / 0** |
| worst reg2out | -0.698（`sw_wdata[25]`） | +0.36（`b_wmask[0]`） |
| hold WNS / violators | -0.006 / 1 | +0.039 / 0 |
| DRC | 1 | 0 |
| flip-flops / std-cell area / power | 106,887 / 2,823,324 um² / 0.691 W | 106,954 / 2,822,395 um² / 0.680 W |

同一 die、宏放置、约束与脚本，P&R 用时 2 h 12 min、25 GB；更早的实现（旧 RTL 加其他 P&R 脚本）只闭合到 3.3 ns，距 3.0 ns 差 0.107 ns（219 端点）（F-215）。当前的限制是 repair 停在 +0.001 的 grant fanout：`u_vpu.ic` → banked arbiter → TMEM copy 2 的 bypass `bh`，47 cells，其中 1.52 ns 逻辑、1.42 ns repeaters，正对应 `asic.md` 的 Grant fanout；下一轮杠杆是 registered grant 或 per-unit clock gating，替代数千触发器上的 stall enable（F-215）。

## 本轮新增的时序修复脚本与流程修正

本窗口（`ffe997e → d84db557`）在 `asic/nangate45/` 新增 5 个 tcl：`io_latency.tcl`、`cts_latency.tcl`、`grt_repair.tcl`、`fastroute.tcl`、`mxu_macros.tcl`；`tapcell.tcl` 在窗口之前已存在。它们修的是「流程让端口或修复工具误判」的问题，而不是 RTL。

| 脚本 | 作用与关键数字 |
|---|---|
| `io_latency.tcl`（`POST_CTS_TCL`） | 给 vclk 设 source latency = 寄存器时钟到达的中位数，使端口 slack 从 CTS 起 latency-neutral；CTS 前仍是理想时钟与 20% 预算（F-216） |
| [`cts_latency.tcl` L1-L20](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/asic/nangate45/cts_latency.tcl#L1-L20)（`PRE_CTS_TCL`） | 重命名 ORFS 的 `repair_timing_helper` 并包一层，先 source `io_latency.tcl` 再调用原 helper；把 CTS 步骤的 `repair_timing` 也放进 latency-neutral 视图（F-217） |
| `grt_repair.tcl`（`PRE_GLOBAL_ROUTE_TCL`） | 把 GRT 步骤的 `repair_design` 变为空操作，只保留针对失败路径的 `repair_timing`；main 卡 0.5 ns margin 下 100 s、41 buffers、295 cells upsized，reg-to-reg 2.497 → 2.000 ns（F-218） |
| `fastroute.tcl` | 卡点用 metal4 及以上 7% 的层调整（平台默认 25%），global routing 在 metal4–6 的 7% 下干净（F-219） |
| `mxu_macros.tcl` | 卡点 45% 利用率下 MXU 宏按 MXU 的列放、TMEM 宏按其读者放（F-219） |
| `tapcell.tcl` | 丢弃窄于 60 um 的标准单元行，避免被宏夹住的窄行拿不到 M4 strap；流程也不再在端口修 hold（F-220，[docs/asic.md L520-L524](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic.md#L520-L524)） |

**虚拟 I/O 时钟的坑（F-216、F-217）。** 传播后的核心时钟配理想虚拟时钟 vclk，会把时钟树插入延迟（此处约 0.95 ns）全部记在每条输出路径上；文档要求同时报告「SDC 原样」与「给 vclk 树延迟」两个视图，并在同一视图下比较迭代（F-216）。[`io_latency.tcl` L1-L20](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/asic/nangate45/io_latency.tcl#L1-L20) 在 CTS 后把调节后的 source latency 写进 `4_cts.sdc` 供后续阶段沿用；在 r2 卡上（1.95 ns 插入延迟、global-route parasitics），端口最差从 -2.19 ns（port B 写数据）变为 -0.25 ns，输出 TNS 从 -2180 变为 -31 ns；TMEM 在角落时 port B 写数据从 -2.47 变为 -0.52 ns，其 ready 输入 `b_rdy` 从 +0.13 变为 -0.16（F-216）。

但 ORFS 在 CTS 步骤自己的 `repair_timing` 之后才跑 `POST_CTS_TCL`，所以那个 repair 看到的仍是理想视图：main 卡上 1232 个违例每个都是端口，125 s 后放弃，寄存器路径完全没动（F-216、F-217）。`cts_latency.tcl` 把顺序调换过来——先 source `io_latency.tcl` 再调 `repair_timing_helper`；头部记录的结果是违例端点从 1232 个端口（最差 `b_addr[30]` -0.95 ns）降到 1 个（时序器 `ir_sync`，-0.12 ns），时间从 125 s 降到 61 s，CTS 结果的 register-to-register 周期从 2.62 ns 降到 2.59 ns（F-217）。

**Global route 后的修复（F-218，[docs/asic.md L463-L474](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic.md#L463-L474)）。** ORFS 自带的 global route 后修复是 `repair_design` 再 `repair_timing`（基于 route parasitics、单线程）；在 r3 上 `repair_design` 25 分钟只走了 1.52 M / 2.53 M nets，之后降到约 2,000 nets/分钟，`repair_timing` 开始前还要 8 小时以上，只能停止（F-218）。`grt_repair.tcl` 把 `repair_design` 掏空（placement 阶段已经跑过 `repair_design`），只留对失败路径的 `repair_timing`：main 卡（5873d298、r3 floorplan）在 0.5 ns setup margin 下 100 s、41 buffers、295 cells upsized，register-to-register 从 2.497 ns 到 2.000 ns；把 margin 提到 1.0 ns 时在约 3,000 moves 后停在 1.99 ns（VPU 的浮点级），细节见 `docs/timing_ffs.md` 第 4 节（F-218）。

**其余三条 pitfalls（F-216，[L169-L193](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic_timing_loop.md#L169-L193)）。** ① 回归必须模拟改动：openTPU 的测试模拟 `tb_top`/`otpu_top` 而不是 `otpu_asic_top`，只改 ASIC top 不会被测到，必须放到共享模块的参数后并由 target 打开；② 宏方向：fakeram45 宏全部 pin 在一条边，R90/R270 会让它横跨各层 preferred direction（OpenROAD MPL-0036），应当用 R0/MY 并让 pin 面向通道；③ OpenROAD 版本：`clock_tree_synthesis -repair_clock_nets` 不是每个构建都有（CTS 后补跑 `repair_clock_nets`），无显示环境里 `save_image` 会中止（需 `QT_QPA_PLATFORM=offscreen`）。

## asic.md 的 PPA 口径：本轮改动与 F-117 的关系

[`docs/asic.md` L178-L204](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/asic.md#L178-L204) 的 Results 表（作者报告，F-219）现在有三列：nangate45-small、card（r2、ACT_ROWS 8、TMEM by readers，r4）与 before（2026-10-11）。与上一轮 **F-117** 的关系需要分清：

- **nangate45-small 列未变**：仍是已布线最终报告口径——reg-to-reg 2.39 ns = **419 MHz**（2.5 ns 无违例），含端口 2.95 ns = **339 MHz**（单端点 `sw_req`），400 MHz vectorless **0.79 W**，16.2 m 线、0 DRC、0 antenna，die 2.65×2.65 mm = 7.02 mm²；同日 native ORFS（f395e4b6）复跑为 422/341 MHz、0.79 W、0 DRC，仍在工具噪声内（F-219）。
- **卡列被改写**：F-117 所记的「板卡架构大核仅到 CTS、未布线、178/156 MHz、3.34 W」现在出现在 **before 对照列**（5.60 ns=178 MHz、6.40 ns=156 MHz、3.34 W、30.6 mm²、113 macros）；新的 card 列是 release r2 arch、ACT_ROWS 8 的 r4 点——die 4.52×4.52 mm = 20.4 mm²，标准单元 4.59 mm² / 2.07 M instances（综合后 1.83 M），90 macros / 758 KiB / 4.98 mm²，reg-to-reg 2.67 ns = **375 MHz** 在 global route 上 repair 前（CTS 后 placement 估计 2.65 ns/377 MHz，clock skew 0.52 ns；最差路径是 MXU decoded weight scale 的一个未修触发器，去掉后 2.55 ns），含端口 2.67 ns = 375 MHz（端口 latency-neutral 且满足，out +1.24 ns、in +0.08 ns），400 MHz vectorless **4.38 W**（漏电 83 mW），global route 109.4 m、无 overflow（占 tracks 29.9%）、未 detail-route（F-219）。
- **同一轮的表注**：卡列 4.38 W 与 tm100 的 4.87 W 之间，文档注明差别来自 vectorless 估算本身，细节在下文 r4 小节（F-219）。

## 已知限制与下一步

- SW 端口寄存器把 `nangate45-small` 的 21 个端口违例清零（F-214、F-215）；`asic.md` 的新 Results 与 `asic_timing_loop.md` 的 pitfalls 共同说明：端口的异常多数是流程视图问题，修复脚本与 RTL 改动需要按顺序分开处理（F-216、F-217、F-218）。
- 3.0 ns 的下一轮杠杆指向 grant 扇出（registered grant 或 per-unit clock gating，F-215）；global route 的 `repair_timing` 在 1.0 ns margin 下停在 VPU 浮点级 1.99 ns（F-218）。
- 这些数字全部是上游作者报告；本包只做了文档与 `git` 元数据的静态核对，没有运行 Yosys/OpenROAD/OpenSTA 或任何回归。

## 相关概念

- [ASIC 路径：NanGate45 + OpenROAD 流程与 PPA 数字](/concepts/15-asic-nangate45.md)
- [板卡与多 target：YPCB-00338、镜像演进、bcu1525、Lens 与 scoreboard](/concepts/14-board-and-targets.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [MM 指令与四列脉动 MXU：48-bit 精确累加、epilogue 与 replay](/concepts/06-mm-and-mxu.md)
- [BCU1525 单卡：VU9P、DDR4-2400 与 150 MHz 核](/concepts/17-bcu1525-single-card.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
