---
okf_version: "0.2"
type: Example
title: "示例：一次 150 MHz 尝试如何被卡上的 ECC 证据收束"
description: "按时间线走读 r150fp–r150o 的 ECC 证据：bisect150、BIST 扫描、loadcal.center() 与眼位搜索；静态走读未执行。"
tags: [openTPU, 示例, 150MHz, 时序闭合, ECC, loadcal, DDR3, 读眼图]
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

本示例对应事实 F-193~F-208，按时间线走读「一次 150 MHz 尝试如何被卡上的 ECC 证据否决、再被负载下的读眼图校准收束」。**本包为静态走读，未执行下列任何命令、脚本或测试**；命令名、文件名与行段均来自固定提交 `d84db557` 的文档与源码，数字均为上游作者报告（F-193~F-208）。

## 步骤 0：确认换的是哪一块时钟

先读 [`docs/timing_ffs.md` L479-L482](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L479-L482)（F-194）与 [`boards/ypcb-00338/vivado/core_clock.tcl` L1-L29](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/ypcb-00338/vivado/core_clock.tcl#L1-L29)：`bd_native.tcl` 固定的 800 MHz VCO 没有给 150 MHz（配 pumped TMEM 的 core_clk2x）的偶数分频，`core_clock.tcl`（18168e94）改选 900 MHz / 6、clk2x 300 MHz；存储控制器保持 133.33 MHz sys 时钟。

**看什么**：`core_clock.tcl` 的 `core_mmcm` 先尝试 800 MHz 整数偶分频，不成立才在 600–1200 MHz 内找 `CORE_MHZ * 偶分频` 的 VCO；150 落到 `6` 与 `900 MHz`（F-194）。

再读收益数字（[`docs/timing_ffs.md` L644-L649](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L644-L649)，F-193）：prefill 约 +4%（Qwen3-0.6B 173.1 → 180.1 tok/s、LFM2.5 569.1 → 595.1），decode <1%（24.70 → 24.76；66.53 → 67.08），因为 decode 等的是两个时钟下同为 17 GB/s 的 DRAM。这一步只为记住目标：卡在 2026-10-19 后是 150 MHz（r150o）。

## 步骤 1：读 r150fp 窗口的第一批 ECC 证据

读 [`docs/timing_ffs.md` L487-L500](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L487-L500)（F-195）找到 r150fp：RTL 1da7d3b9、margin 0.15、core +0.130 / clk2x +0.154，是表里 slack 最舒服的一版。然后翻开同文件 L524-L546（F-197）：

- r150fp 的 qual 窗口通过 selftest 与它的 scrub 后，首个 inference（`perf.py qwen3 int8`）以 **uncorrectable ECC** 结束；
- fast qual 的 channel 1 计 **1,747 corrected / 293 uncorrectable** words，channel 0 计 1；之后 token-exact 运行分叉；
- bisect150 二分表（每条序列：scrub；idle 10 s；30 s DRAM 回转型压力；`perf.py qwen3` 与 `perf.py lfm2 int8`）：E3 与 b_t9_def 0/0；r150b 读 17/0、28/0；r150d 读 1/0；r150fp 读 25/1 0/0、431/1 133/10；r150h 首载四序列干净，次载 19/0、489/5、**15,563/293**；
- VCCINT 最低在各 bitstream 上 0.978–0.980 V（全范围 0.978–0.981 V，XADC 约 4 µs 采样），die 66–73 C；30 s 回转型压力在每个 bitstream 都干净，只有 150 MHz 的 inference 不干净。

**读法**：同一 RTL 去掉 150 MHz 提交的 b_t9_def 在 133.33 MHz 读 0/0，而 150 MHz 的所有布局都在 inference 下读错——先把怀疑锁定在「150 MHz + inference」这个组合，而不是供电下垂或压力（F-197）。

## 步骤 2：逐项排除校准、RTL 与 TMEM 位置

继续读 [`docs/timing_ffs.md` L547-L570](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L547-L570)（F-198、F-199），逐条对照：

- **校准**：r150fp 跑后热重校准（`memcal selfcal`）仍在 channel 1 计 110/9；该次校准测得 channel 0 公共写窗口 **485 ps**（冷 703 ps；E3 753 ps），读窗口在所有 bitstream 上仍是 9–11 taps。
- **RTL**：`otpu_mem_ch` 只向 LiteDRAM 交整 beat（`c_wdata_we` 全 1、部分写先合并），上游逻辑造不出校验位不一致的字；错误在 encoder 与 decoder 之间（PHY 与 DRAM）。core 在 133.33 MHz 时相对存储时钟保持一个相位，在 150 MHz（9/8）时扫过边沿。
- **TMEM 位置**：r150h 把 TMEM 放进硬 pblock X0Y3:X1Y4，时序仍失败（core −0.286、clk2x −0.086；r150i −0.167 / −0.062），卡上首载四序列干净、同 bitstream 次载在 channel 0 读 15,563/293。
- **read framing**：每次加载重新校准，150 MHz 各次加载都有位比其 lane 差一个 CLK（E3 的 channel 0 每位在其 lane 的 bitslip、lane 1 在 4；r150h 首载 lane 5/6/8 共五位、次载 lane 4/6/8 共七位且 lane 2 在 bitslip 6 tap 27 对 5/14；r150fp lane 4/8）；但 framing 本身不裁决对错，写侧窗口也没动。

**读法**：这一段的作用是把「校准、逻辑、TMEM 位置、framing」逐个排除；剩下唯一没被排除的是 PHY 的读捕获对 core 开关敏感（F-198、F-199）。

## 步骤 3：用 BIST 扫描定位读捕获

读 [`docs/timing_ffs.md` L571-L580](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L571-L580)（F-200），再对照 [`docs/litedram.md` L1290-L1318](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/litedram.md#L1290-L1318)：

- LiteDRAM BIST 无 ECC、逐 lane 校验自身数据；在 `perf.py lfm2` 旁它读到 channel 1 的 lane 0、1 错 beat，同时该 channel 的 ECC 在计数；core idle 或运行不碰 DRAM 的 TMEM/VPU 工作时它读到 0。
- 在 MXU + DMA 负载下扫描每个 lane 的每个 read tap（每 tap 10 × 128 MiB）：150 MHz 窗口从 7–9 taps 缩到 **4–6**（主要从右侧），133.33 MHz 在校准 tap 附近为 6–8；idle 中心比负载下中心靠右 1–2 taps。
- `opentpu.host.loadcal` 在 core 时钟不是控制器时钟时，在配置的首次 scrub 在负载下居中每个 lane；三个新的 r150fp 加载（校准 tap 下 inference 读 ECC 错）经它之后，inference 旁的 BIST 以及压力与两个模型上的 ECC 都读 0。

## 步骤 4：走读 loadcal.center() 的负载、扫描与选法

读 [`opentpu/host/loadcal.py` L1-L38](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/opentpu/host/loadcal.py#L1-L38)（F-206）与同文件 L51-L74（F-207），再按函数跳读：

- **负载**：`center()` 在 core 上跑一段 prefill 的 MXU 工作——`ROWS = 16` 行激活对 fp4 权重（权重从 DRAM 流式读入），旁边 64 KiB DMA 存储与加载（`_kernel()`，loadcal.py L224-L245）。
- **扫描口径**：`NTAPS = 32` 个 IDELAYE2 tap × `REPS, MIB = 10, 128`（每 tap 每通道 10 次 128 MiB BIST 读，约 12 s 一次扫描，F-207）；扫描只占每通道最后四分之一（`center()`，loadcal.py L323-L348）。
- **窗口与中点**：`window()`（loadcal.py L93-L97）取最长无错段并返回左侧中点；`choose()`/`choose_slips()`（loadcal.py L187-L215）在负载下窗口 ≥ `MIN_WINDOW = 3` 时取该中心，否则保留校准 tap（`narrow`）；跨 bitslip 时取最宽窗口、等宽取最低 tap。
- **bitslip 搜索**：`SLIPS = (0, -1, 1)`、`NSLIPS = 8`；`OTPU_LOAD_SLIPS=0` 只扫校准 bitslip（`slips_wanted()`）；`OTPU_LOAD_CENTER=1`/`0` 强制开关（`wanted()`，loadcal.py L68-L74）。
- **调用时机**：`Board.scrub()` 在一个配置首次 scrub 的两遍零写之间运行它，之后清零 ECC 计数（[`opentpu/host/board.py` L1570-L1620](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/opentpu/host/board.py#L1570-L1620)）。
- **被测试钉住的规则**：照 [`tests/test_loadcal.py` L15-L114](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/tests/test_loadcal.py#L15-L114) 的 9 个测试名逐条核对（窗口左中点、`wanted()`、扫描取中心、窄 lane 保留校准 tap、负载下取最宽眼、bitslip 不回绕、窄 lane 保留 bitslip、`OTPU_LOAD_SLIPS=0`、负载跑在 ISA 模拟器上）。本包未运行 `pytest tests/test_loadcal.py`。

**读法**：18 个 lane 的窗口之和在 r150fp 上 idle 138、仅 TMEM/VPU 135、仅 DMA 128、MXU 一行 91、16 行 85、与 DMA 并列 76（F-206）——负载越重窗口越窄，且较轻负载的窗口落在较重者之内，所以必须在最重负载下居中。

## 步骤 5：prefill 负载、数组位置与眼位搜索

读 [`docs/timing_ffs.md` L581-L592](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L581-L592)（F-201）、L593-L606（F-202）与 [`docs/litedram.md` L1380-L1412](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/litedram.md#L1380-L1412)（F-205）：

- 只按 MXU 一行 + DMA 居中仍不够：r150fpl 在 heavy xl quals 读到 channel 1 的 1 corrected / 1 uncorrectable（phi4-mini 1,400-token prompt），gemma4-e4b 再读 5 corrected；逐负载窗口把成因定在 MXU 开关，最差是 prefill 16 行与 DMA 并行，18 窗口之和 76 对 E3 的 105。
- 表列各布局的 18 窗口之和（`docs/litedram.md` L1385-L1393，F-205）：idle 144 / 138 / 134 / 137 / 133，prefill 与 DMA 并行 105 / 76 / 84 / 88 / 98（列依次 E3、X1-X8 r150fp、X2-X9 r150n、X3-X10 r150o、X4-X11 r150m）。
- h152（r150fp routed 设计、MMCM 1066.67/7 = 152.38 MHz，core −0.013 ns）只取回一行 MXU 的损失（83 taps）；prefill 下居中的 h152 重 xl quals 读 1、1、0 corrected——少三十倍、仍非零。
- 数组列位：X4-X11 不闭合 150 MHz（r150m core −0.686）；X2-X9（r150n）与 X3-X10（r150o，ExtraPostPlacementOpt）闭合且 prefill 下 heavy xl quals 读 0/0；`OTPU_PLACE_DIRECTIVE` 只换 placer directive（F-202、F-203）。

再看 r150o 的首个 deploy 窗口（[`docs/timing_ffs.md` L634-L643](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/timing_ffs.md#L634-L643)，F-204）：channel 1 读 56 corrected words（token 全对、ECC WINDOW FAIL、不 soak），因为该次校准把 channel 1 lane 6 放在 tap 26、prefill 下仅 2 taps。loadcal 加入眼位搜索（1c4b3bf8）：每 lane 在其校准 bitslip 及两侧中选择负载下最宽的窗口（F-204、F-206）。

## 步骤 6：卡上复测数字与收束判据

逐项对照 r150o 最终窗口的数字（F-204）：

```text
host: production ec87de44   loadcal: 6b8d9d4c + 1c4b3bf8
second window : ECC 0/0 on both channels, every qual (156 reads)
5 h soak      : 20 quals, 1,161 reads, ECC 0/0
promotion     : 2026-10-19, deploy_r150o_1da7d3b9; E3 -> production-prev
promotion load: prefill+DMA windows sum 94 taps, every lane >= 4 (E3 105, narrowest 4)
```

（以上为上游作者报告中的数字，不是本包实测。）

**自检清单**：

- 能说出 r150fp 为何有 +0.130/+0.154 ns 的 slack 却在 inference 下读 ECC（F-195、F-197）。
- 能解释 VCCINT 0.978–0.981 V 与 66–73 C 为何不是区分项，以及 `perf.py qwen3 int8` 与 30 s 回转型压力的差别（F-197）。
- 能列出三个被排除项（校准、RTL、TMEM 位置）与各自的数字（F-198、F-199）。
- 能复述 `center()` 的负载（16 行 fp4 权重旁 DMA）、扫描口径（32 taps × 10 × 128 MiB ≈ 12 s）、左中点规则与 `MIN_WINDOW = 3`（F-206、F-207）。
- 能解释为何要改到 prefill 的 16 行与 DMA 并行下居中，以及眼位搜索（1c4b3bf8）补上了什么（F-201、F-204）。
- 能区分「文档记录的裁决」（r150o 为 production、E3 production-prev，无后续回落记录）与「Next」里的待办（F-193、F-204、F-208）。

可选验证（本包未执行）：在有测试依赖的环境里跑 `pytest tests/test_loadcal.py tests/test_ddrcal.py tests/test_selfcal.py`，核对 F-206/F-207 所述窗口、bitslip、`wanted()` 与逐位 framing 行为。

## 相关概念

- [150 MHz 时序闭合与负载下的 DDR 读眼图：r150a–r150o、loadcal 与量产裁决](/concepts/21-load-aware-timing-closure.md)
- [板卡与多 target：ypcb-00338、bcU1525 与构建开关](/concepts/14-board-and-targets.md)
- [MM 与 MXU：脉动阵列、权重格式与列位约束](/concepts/06-mm-and-mxu.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
