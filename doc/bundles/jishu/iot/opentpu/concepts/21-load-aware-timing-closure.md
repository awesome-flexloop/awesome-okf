---
okf_version: "0.2"
type: Concept
title: "150 MHz 时序闭合与负载下的 DDR 读眼图：r150a–r150o、loadcal 与量产裁决"
description: "openTPU 把 m8 卡推到 150 MHz：r150a–r150o 构建、负载下 DDR 读窗口与 loadcal 眼图搜索，与 r150o 量产裁决。"
tags: [openTPU, 150MHz, 时序闭合, pblock, 读眼图, loadcal, DDR3, ECC, 量产裁决]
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

openTPU 的 m8 卡（Kintex-7 板卡 ypcb-00338）从 133.33 MHz 推到 150 MHz 的过程中，先解决的是 FPGA 布线延时，随后卡上的 DDR3 在读回时出现 ECC 错误。上游文档 `docs/timing_ffs.md` 第 8 节与 `docs/litedram.md` 第 10 节记录了从 r150a 到 r150o 的构建、pblock 与数组列位实验、负载下的读窗口扫描，以及最后把 r150o 判为量产的标准（F-193~F-208）。

本文是对固定提交 `d84db557` 的静态走读，**未运行任何 EDA、仿真或板卡**；文中的 slack、ECC 计数、吞吐与时间点全部为上游作者报告（F-193 等）。ASIC 侧的时序闭环属另一篇概念，本文不展开。

## 为什么是 150 MHz：收益与时钟来源

同一次运行上，150 MHz 换来 prefill 约 4%（Qwen3-0.6B 173.1 → 180.1 tok/s，LFM2.5 569.1 → 595.1 tok/s），decode 低于 1%（24.70 → 24.76 tok/s；66.53 → 67.08 tok/s）；decode 等的是 DRAM，而 DRAM 在两个时钟下同为 17 GB/s（作者报告，F-193）。卡的时钟自 2026-10-19 起为 150 MHz（r150o），同一 RTL 也用 Vivado 默认实现闭合 133.33 MHz（b_t9_def，F-193）。

时钟本身的改动很小：`bd_native.tcl` 固定的 800 MHz VCO 没有给 150 MHz（配 pumped TMEM 的 core_clk2x）的偶数分频；`core_clock.tcl`（18168e94）改选 150 MHz 所需的 VCO——900 MHz / 6、clk2x 300 MHz，并在分频可用处保留 800 MHz（133.33、100）；存储控制器保留自己的 133.33 MHz sys 时钟（F-194，见 [`core_clock.tcl` L1-L29](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/ypcb-00338/vivado/core_clock.tcl#L1-L29)）。

## 从 r150a 到 r150o：slack 表与失败面

`docs/timing_ffs.md` 第 8 节的构建表（m8、production strategy；作者报告，单位 ns；MARGIN 为 core 组 setup margin，F-195）：

| build | RTL | margin | core | clk2x | 变更 |
|---|---|---|---:|---:|---|
| r150a | 18168e94 | - | -0.087 | +0.006 | 时钟 |
| r150b | 198e535c | - | +0.008 | +0.021 | b_t9_150 的最后路径 |
| r150c | 6501e15e | - | -0.007 | +0.041 | r150a 的路径 |
| r150d | 671b4265 | 0.15 | +0.037 | +0.043 | XDMA 写打包；margin |
| r150f | 1da7d3b9 | 0.15 | +0.033 | +0.113 | MXU 按 bank 的读、`rpv` 每 bank |
| r150fp | 1da7d3b9 | 0.15 | +0.130 | +0.154 | r150f 在 userclk1 reroute 前 |
| r150h | f5eb87c5 | 0.15 | -0.286 | -0.086 | TMEM 硬 pblock X0Y3:X1Y4 |
| r150i | f5eb87c5 | 0.15, sys 0.3 | -0.167 | -0.062 | r150h 的 pblock 加 `OTPU_SYS_MARGIN` 0.3 |
| r150m | 1da7d3b9 | 0.15 | -0.686 | -0.447 | 数组 DSP X4-X11 |
| r150n | 1da7d3b9 | 0.15 | +0.066 | +0.124 | 数组 DSP X2-X9 |
| r150o | 1da7d3b9 | 0.15 | +0.079 | +0.151 | 数组 DSP X3-X10，ExtraPostPlacementOpt |
| E3（生产） | 039b34d5 | - | +0.007 | +0.019 | 133.33 MHz |

Setup margin 由环境变量实现：`OTPU_SETUP_MARGIN` 加到 core_clk 与 core_clk2x 之间的每次检查，`OTPU_SYS_MARGIN` 加到 LiteDRAM sys 时钟自身；两者生成 `otpu_margin.tcl` 到 OUT_DIR，构建报告以 SUMMARY.txt 的 MARGIN 行给出带 margin 的 slack，并在 reroute、报告与 bitstream 前归零（F-196；[`docs/timing_ffs.md` L502-L506](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L502-L506)）。`create_project.tcl` 还定义两个硬 pblock 开关：`OTPU_TMEM_PBLOCK`（`u_slice/u_tmem`）与 `OTPU_XDMA_PBLOCK`（`otpu_bd_i/xdma_0`），区段写作 `CLOCKREGION_XaYb:CLOCKREGION_XcYd`（F-196）。

## 卡上的证据：inference 下的 ECC 与二分

r150fp 的 slack 最舒服（core +0.130、clk2x +0.154），但卡上并不干净：qual 窗口通过 selftest 与 scrub 之后，首个 inference（`perf.py qwen3 int8`）以 uncorrectable ECC 结束；fast qual 的 channel 1 计到 1,747 corrected 与 293 uncorrectable words、channel 0 计到 1，随后 token-exact 运行分叉（作者报告，F-197）。同一序列上的二分表把范围压缩到 150 MHz 的 inference：E3（133.33）、b_t9_def（133.33）与 r150b 的空闲/压力阶段均 0/0，而 r150b、r150d、r150fp、r150h（次载 15,563 corrected / 293 uncorrectable）在 inference 后出现 corrected/uncorrectable；30 秒的回转型压力（150–170 GB）在每个 bitstream 上都干净（F-197）。供电不是区分项：所有 bitstream 的 VCCINT 最低都在 0.978–0.981 V（XADC 约 4 µs 采样），die 66–73 C（F-197）。

排除项按顺序有两条（F-198、F-199）：

- **不是校准**：r150fp 跑后热重校准仍在 channel 1 计 110/9；该次校准测得 channel 0 的公共写窗口 485 ps（冷 703 ps；E3 753 ps），读窗口在 150 MHz 加载上仍为 9–11 taps（F-198）。
- **不是 RTL，也不是 TMEM 位置**：b_t9_def 是 r150b 的 RTL 去掉 150 MHz 提交在 133.33 MHz；`otpu_mem_ch` 只把整 beat 交给 LiteDRAM（`c_wdata_we` 全 1、部分写先合并），上游逻辑无法产生校验位不一致的字；错误落在 LiteDRAM 的 encoder 与 decoder 之间，core 在 150 MHz 时其开关以 9/8 的比例扫过存储时钟边沿（F-198）。把 pumped TMEM 放进硬 pblock X0Y3:X1Y4 的 r150h 仍不闭合时序，卡上首载干净、次载失败（F-199）。每次加载重新校准，150 MHz 各次加载的 channel 0 read framing 都有位比其 lane 差一 CLK，但 framing 本身不裁决对错，写侧窗口也没有移动（F-199）。

## 负载下的读眼图：LiteDRAM 第 10 节与 loadcal

真正的定位来自 BIST：LiteDRAM 的 BIST 无 ECC、逐 lane 校验自身数据，它在 `perf.py lfm2` 旁读到 channel 1 的 lane 0、1 错 beat，而 core idle 或运行不碰 DRAM 的 TMEM/VPU 工作时读到 0（作者报告，F-200）。在 MXU + DMA 负载下扫描每个 lane 的 read taps，150 MHz 的窗口从 7–9 taps 缩到 4–6（主要从右侧），133.33 MHz 在校准 tap 附近为 6–8，于是 idle 下选出的中心比负载下中心靠右 1–2 taps（F-200）。

`opentpu.host.loadcal` 的 `center()` 把校准搬到负载下：它在 core 上跑一段 prefill 的 MXU 工作——16 行激活对 fp4 权重（权重从 DRAM 流入），旁边是 64 KiB DMA 存储与加载——同时用 BIST 在每通道最后一刻钟轮流扫描每个 lane 的每个 tap（F-206）；每 tap 每通道 `REPS, MIB = 10, 128` 次 BIST 读，约 12 秒一次扫描（F-207）。18 个 lane 窗口之和（r150fp，作者报告）：idle 138、仅 TMEM/VPU 135、仅 DMA 128、MXU 一行 91、16 行 85、与 DMA 并列 76（F-206）。`Board.scrub` 在一个配置的首次 scrub 区间、两遍零写之间调用它（窗口条件是 core 时钟不是控制器时钟；`OTPU_LOAD_CENTER=1`/`0` 强制开/关），第二遍零写与计数清零把 BIST 数据与扫描期间的 ECC 计数都清掉（F-206，[`board.py` L1570-L1620](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/opentpu/host/board.py#L1570-L1620)）。

窗口与中点规则（F-206、F-207）：窗口是 32 个 IDELAYE2 tap 上最长的一段无错读；偶数窗口取两个中点中**偏左**者，因为负载总从右侧收窄；负载下窗口窄于 `MIN_WINDOW = 3` 的 lane 保留其校准 tap 并打印出来。校准在 idle 下选等宽中的首个眼；同一数据在下个 bitslip 沿延迟线约 12 taps 处也读对，所以扫描还跑每个 lane 校准 bitslip 的 ±1（`SLIPS = (0, -1, 1)`、`NSLIPS = 8`），每 lane 取负载下最宽的窗口、等宽时取最低 tap；`OTPU_LOAD_SLIPS=0` 只扫校准 bitslip（F-206、F-207）。`wanted()` 的判定是 `core_khz` 与控制器 `sys_hz` 之差超过 1 kHz（或由 `OTPU_LOAD_CENTER` 强制，F-207）。

仅按 MXU 一行 + DMA 的负载居中还不够。r150fp 带 loadcal 的窗口（r150fpl）直到 heavy xl quals 才暴露：phi4-mini 的 1,400-token prompt 在 channel 1 读 1 corrected / 1 uncorrectable，gemma4-e4b 再读 5 corrected（ECC WINDOW FAIL，不 soak）；逐负载窗口测试把成因定在 MXU 开关，最差的是 prefill 的 16 行与 DMA 并行，18 个窗口之和 76 taps 对 E3 的 105（作者报告，F-201）。loadcal 随后改在该负载下居中；h152（r150fp 的 routed 设计、MMCM 1066.67 / 7 = 152.38 MHz、core −0.013 ns）只取回一行 MXU 的损失（83 taps）；prefill 下居中的 h152 重 xl quals 读 1、1、0 corrected words——少三十倍，仍非零；数组在 X1-X8 时更快的 core 在 prefill 下每 lane 多花约 1.4 taps（110 ps）读窗口（F-201）。

## placement screen 与数组位置

数组位置决定了 prefill 从 idle 拿走多少窗口。文档第 10 节「The array's place」给出各布局下 18 窗口之和（作者报告，F-205）：

| load | E3（133.33，X1-X8） | r150fp（X1-X8） | r150n（X2-X9） | r150o（X3-X10） | r150m（X4-X11） |
|---|---:|---:|---:|---:|---:|
| idle | 144 | 138 | 134 | 137 | 133 |
| DMA | 136 | 128 | 123 | 129 | 127 |
| MXU 一行 | 119 | 91 | 99 | 101 | 107 |
| MXU 一行 + DMA | 121 | 87 | 97 | 99 | 102 |
| MXU 16 行（prefill） | 107 | 85 | 91 | 95 | 106 |
| prefill + DMA | 105 | 76 | 84 | 88 | 98 |
| 最窄 lane（窗口，tap 左右） | 4，-2+1 | - | 2，-1+0 | 4，-1+2 | 3，-1+1 |

prefill 与 DMA 并行从 idle 拿走的量随数组落在时钟区 X0（DSP X0-X5，PHY 的半边 die）的列数变化：X1-X8 五列 62 taps、X2-X9 四列 50、X3-X10 三列 49、X4-X11 两列 35，E3 五列 39（F-205）。`OTPU_MXU_DSP_COLS`、`OTPU_MXU_BRAM_COLS`、`OTPU_MXU_WRAM_COL` 负责搬动数组；`otpu_mxu_place.tcl` 跳过 PCIe 旁缺失的块 RAM 位（RAMB36_X11Y40-44）与被 XDMA 占用的位（F-202，[`otpu_mxu_place.tcl` L217-L229](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/ypcb-00338/constraints/otpu_mxu_place.tcl#L217-L229)）。代价是时序：X4-X11 不闭合 150 MHz（r150m core −0.686 ns），因为约 200 个数组外 DSP 落到 PHY 旁，用 `OTPU_XDMA_PBLOCK` 固定 XDMA 只会更糟（F-202）。X2-X9 与 r150n（+0.066）、X3-X10 与 r150o（+0.079）闭合，且 prefill 下居中时 r150m、r150n 的 heavy xl quals 均读 0/0（F-202、F-205）。

placement screen 用约 20 分钟、不 route 的预测筛布局：从 r150m 的 opt checkpoint 起重放数组并跑 place_design 与 phys_opt_design，after phys_opt 的估计能预测最终 route——r150fp 的 −0.221 ns / TNS −35 最终闭合，r150m 的 −1.182 / −2,779 失败，X2-X9 的 −0.105 / −29 成为 r150n 的 +0.066，X3-X10 的 −0.053 / −2.8（ExtraPostPlacementOpt）成为 r150o 的 +0.079（作者报告，F-203）。`OTPU_PLACE_DIRECTIVE` 单独设置 placer directive 并保留 production strategy 的其余部分（F-203，[`build.tcl` L59-L64](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/ypcb-00338/vivado/build.tcl#L59-L64)）。

## r150o 的复核与量产裁决

r150o 首个 deploy 窗口在 channel 1 读 56 corrected words（每个 token 仍正确，ECC WINDOW FAIL、不 soak）：该次校准把 channel 1 lane 6 放在 tap 26，prefill 下仅 2 taps（F-204）。loadcal 随即加入眼位搜索（1c4b3bf8）：除 tap 外，还为每 lane 在其校准 bitslip 及两侧中选负载下最宽的窗口（F-204、F-206）。第二个窗口（production 的 host ec87de44，loadcal 6b8d9d4c 与 1c4b3bf8）在两个 channel、每个 qual 上读 ECC 0/0（156 reads，含 fast qual、E2B、chats、MoE、stresses 与 heavy xl quals），并在 5 h soak（20 quals、1,161 reads）同样 0/0；同日晋升为 production（`deploy_r150o_1da7d3b9`，E3 成为 production-prev），晋升自身的加载窗口在 prefill 与 DMA 并行下和为 94 taps、每 lane 4 taps 或更多（对 E3 的 105、最窄 4）（F-204）。

文档的裁决记录到此为止：`docs/timing_ffs.md` 第 8 节以「卡的时钟自 2026-10-19 起为 150 MHz（r150o）」收束，没有记录量产后的回落；r150o 是被晋升的生产位流，E3 被记为 production-prev（F-193、F-204）。对 150 MHz 的保留项都移入「Next」一节：r150o 的 prefill 窗口和仍低于 E3（94 对 105），最弱 lane 是 bitslip 0 而下眼低一个 bitslip 的 lane（搜索无法移动），另有校准取眼、Rtt_Nom 关闭、X4-X11 与区域时钟/DQS 的 PHY 改动、逐位读延迟、ASIC 下一步与协议改动等待办（F-208）。

## 被验证的行为与走读边界

`tests/test_loadcal.py` 的 9 个测试钉住本主题的规则：窗口中心是偶数段左侧中点、`wanted()` 在 core 时钟与控制器不同时成立、扫描找到每 lane 的窗口并取其中心、窄于最小值的 lane 保留校准 tap、负载下跨 bitslip 选最宽的眼并在等宽时取低 tap、bitslip 两端不回绕、窄 lane 同时保留校准 tap 与 bitslip、`OTPU_LOAD_SLIPS=0` 只扫校准 bitslip，以及负载内核在 ISA 模拟器上运行的写回一致性（[`tests/test_loadcal.py` L15-L114](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/tests/test_loadcal.py#L15-L114)，行为依据 F-206、F-207）。`tests/test_ddrcal.py` 与 `tests/test_selfcal.py` 则覆盖主机端校准与片上 CPU 固件的一致性、逐位 framing 与写入时钟组（F-198、F-199 所述 framing 与写窗口的背景）。以上均为静态读到的测试代码，本包未执行。

## 文档记录的下一步

`docs/timing_ffs.md` 第 9 节列出的下一步（F-208）：FPGA 侧包括校准改取最靠近延迟线起点的眼（而非等宽时的首个）、DRAM 的 Rtt_Nom 关闭（MR1 0x2，保留 Rtt_WR）尚未试、X4-X11 用任何筛选过的 placer directive 都不闭合 150 MHz，以及区域时钟（BUFIO / BUFR）或 DQS 读捕获需要改 PHY、逐位读延迟至多加半个 tap；ASIC 侧是把该流程跑到 detailed routing、时钟取 2.0 ns、把 copies 收到 target 参数之后；协议侧是把 `t_ren` 做成独立寄存器、`rpv` 每 bank 一份，之后再推 sequencer 的 dispatch-order queue。

## 相关概念

- [板卡与多 target：ypcb-00338、bcU1525 与构建开关](/concepts/14-board-and-targets.md)
- [MM 与 MXU：脉动阵列、权重格式与列位约束](/concepts/06-mm-and-mxu.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [示例：一次 150 MHz 尝试如何被卡上的 ECC 证据收束](/examples/04-150mhz-failure-gallery.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
