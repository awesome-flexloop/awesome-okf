---
okf_version: "0.2"
type: Concept
title: "BCU1525 单卡：Virtex UltraScale+ VU9P 上的 WG 8 单 slice 镜像与双 slice 变体"
description: "BCU1525 单卡：bcu1525-wg:bhw16 以 WG 8 在 150 MHz 达 88–91% DIMM 峰值，附双 slice 变体与监控。"
tags: [openTPU, FPGA, BCU1525, VU9P, DDR4, MIG, SYSMON]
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

BCU1525 是 openTPU 除生产卡 YPCB-00338 之外的第二块 FPGA 板卡目标：一块 Virtex UltraScale+ VU9P 卡，四条 DDR4-2400 DIMM，经 PCIe Gen3 x16 连主机。上一轮本束把它记为 bring-up 计划（见 [板卡与多 target](14-board-and-targets.md)）；本提交的上游文档记录了单卡 WG 镜像、两 slice 单卡镜像与两卡机器的实机状态。

本文为静态走读，材料来自固定提交的 `docs/bcu1525*.md`、`boards/bcu1525/` 与 `targets/bcu1525*.toml`；未构建位流、未运行仿真或板卡。文中性能、时序与带宽数字均为上游文档与会话日志的**作者报告**。

## 硬件底座与峰值带宽口径

- 板卡与器件：BCU1525（Bitmain）与 XCU1525（SQRL）是 Xilinx VCU1525 的变体；FPGA 为 Virtex UltraScale+ VU9P `xcvu9p-fsgd2104-2L-e`，4 个 DDR4 DIMM 槽、PCIe Gen3 x16、2 个 QSFP28 笼（F-124；[boards/bcu1525/README.md L3-L5](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/bcu1525/README.md#L3-L5)）。
- 本卡内存条：四根 GOODRAM GR2400D464L17S/8G——8 GB 无缓冲 DDR4-2400 CL17、单 rank、八颗 8 Gb x8 器件、无 ECC，共 32 GB（F-125；[docs/bcu1525.md L36](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525.md#L36-L36)）。
- 峰值带宽口径：四 DIMM 峰值 4 × 19.2 GB/s = 76.8 GB/s；86% 目标即可用字节 66.05 GB/s（F-126；[docs/bcu1525_wg.md L11-L16](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L11-L16)）。

## 目标族：命名与各自定位

| 镜像 | Target | 内存 / 时钟 | 形态与状态（作者报告） |
|---|---|---|---|
| WG | `bcu1525-wg:bhw16` | AMD DDR4 MIG @ DDR4-2400、32 GiB | 单 slice、WG 8、150 MHz；单卡镜像，三模型 decode 88–91% 峰值、8 token 位精确（F-127） |
| WG 两 slice | `bcu1525-s2:st16` | 同上 | a slice a die、150 MHz；卡上测试全过，decode 与单 slice 持平（F-127） |
| 两卡 | `bcu1525-x2:st16` | 8 DIMM、64 GiB | 四 slice over QSFP28、150 MHz；cuts 位精确（F-127） |
| full（镜像 F） | `bcu1525` | LiteDRAM @ DDR4-1200 | 两 slice、MCOLS 4、100 MHz；2026-10-27 上卡（F-127） |
| mem（镜像 M） | — | LiteDRAM、无加速器 | DIMM bring-up 与内存测试（F-127） |

上表出自 [docs/bcu1525.md L12-L18](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525.md#L12-L18) 的状态表；参数以 target 文件为准：

- `targets/bcu1525-wg.toml`（platform_id 5）：`[arch]` S=1、D=128、MCOLS=8、WG=8、ACT_BLOCKS=128、ACT_ROWS=16、TMEM_WORDS=131072、IMEM_WORDS=32768、AW=36、DRAM_BYTES=34359738368（32 GiB）、BHW=0（F-130；[targets/bcu1525-wg.toml L9-L28](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/targets/bcu1525-wg.toml#L9-L28)）。
- 变体：`[variants.bhw]` 置 BHW=33、WIN=32、KT=true；`[variants.bhw16]` 在 bhw 之上加 ST16="e6m9"（F-131；[targets/bcu1525-wg.toml L141-L157](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/targets/bcu1525-wg.toml#L141-L157)）。`WG_TARGET` 可选 `bcu1525-wg`、`bcu1525-s2`、`bcu1525-x2`，并可带 `:variant`（F-141；[docs/bcu1525_wg.md L178-L181](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L178-L181)）。
- 两 slice 目标 `targets/bcu1525-s2.toml`（platform_id 6）：描述为 2 slices × 8 channels、2 DIMMs a slice；S=2、D=128、MCOLS=8、WG=8、AW=36、DRAM_BYTES=17179869184（16 GiB/slice）、BHW=33、SEXACT=true、KT=true（F-137；[targets/bcu1525-s2.toml L13-L50](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/targets/bcu1525-s2.toml#L13-L50)）。

## 单卡内存路径与 150 MHz 收敛

- WG 8 的动机：D=128 时 MXU 端口 B 每步 128 字节（150 MHz 下 19.2 GB/s，仅为卡的四分之一）；权重分组后端口 W 每步读 P = WG × D = 1 KiB，即 8 通道各 128 字节一拍，150 MHz 达 153.6 GB/s、100 MHz 为 102.4 GB/s，两种时钟都高于四 DIMM（F-128；[docs/bcu1525_wg.md L47-L50](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L47-L50)）。
- 存储控制器：AMD DDR4 MIG，AXI4 512 位、DDR4-2400（833 ps、CL 17 / CWL 12），以 Micron MTA8ATF1G64AZ-2G3 作为本卡 GOODRAM 条的时序等价件，每个 MIG 自校准、无软 CPU（F-129；[docs/bcu1525_wg.md L77-L81](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L77-L81)）。
- `:bhw` 三项（BHW 33、WIN 32、KT）再加 16 位 state 构成 `:bhw16`（F-131、F-132）。其中 bank-half window（BHW 33）按地址划分 bank：`[0, 4 GiB)` 的 I/O、KV、state、窗口、表、程序取 bank-high 0 的 8 个 bank，`[4, 8 GiB)` 的 DeltaNet mixer 权重取另外 8 个，`≥8 GiB` 的其余权重与常驻专家池使用全部 16 个 bank；该窗口在 `otpu_mig_pair`、顶层 host remap 与 DIMM 模型中实现（F-132；[docs/bcu1525_wg.md L349-L361](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L349-L361)）。
- 时序（作者报告）：150 MHz 以单个 MMCM 收敛，slice 位于 SLR2，`:bhw16` 构建 WNS +0.019 ns、WHS +0.007 ns（F-133；[docs/bcu1525_wg.md L28-L29](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L28-L29)）。
- 其余三项（F-132；同锚点）：sequencer 窗口 32（wait entry 计数在 15 饱和）在 board model 把 35B 84.97%→86.01%、27B 89.61%→89.70%、GPT-OSS 86.99%→88.16%，代价 5,923 LUT 与 3,330 FF；MM 的 K tail 供 K 在块中结束的模型（GPT-OSS hidden 2880），1,264 LUT；16 位 state（e6m9，6 位指数 bias 31、9 位尾数，最近偶数舍入并饱和）使 DeltaNet state 每向读写字节减半，由镜像按模型选择（CAPS2 bits 14:13）。

## 作者报告的单卡结果

`bcu1525-wg:bhw16`、150 MHz、单卡、真实权重的 decode 结果（作者报告，F-134；[docs/bcu1525_wg.md L397-L401](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L397-L401)）：

| 模型 | 每 token 周期 | tok/s | 占 76.8 GB/s | 零权重镜像（11-01） |
|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 4,317,734 | 34.7 | 88.53%（重复 88.50%） | 88.39%（4,324,318） |
| Qwen3.8-27B | 31.47 M | 4.77 | 90.6% | 90.74%（31,415,701） |
| GPT-OSS-20B | 未记录 | — | ~88.0% | 88.60%（5,533,374：27.1 tok/s） |

- 位级一致（作者报告）：每个模型的 8 个 token 与 logits 都与 ISA 模拟器逐位一致（11-01），ISA 模拟器的 8 个 token 也与参考实现一致（F-135；[docs/bcu1525_wg.md L403-L404](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L403-L404)）。
- 在用 chat（作者报告）：35B 以整个 262,144-token 上下文常驻卡上，decode 33.3 tok/s（4.5 Mcycles/token），短 prompt 首 token 在 1.1–1.6 s 后产生（F-136；[docs/bcu1525_wg.md L410-L411](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L410-L411)）。
- 两 slice 单卡（作者报告）：`bcu1525-s2:st16` 150 MHz（WNS 0.000、WHS +0.006 ns）通过 diag、memory 与 two-slice selftest；卡上 cuts 周期相对单 slice `:bhw16`：35B -2.1%（344,641）、27B +0.4%（1,851,127）、GPT-OSS 0.0%（1,590,018）；零权重 decode loops 为 89.4%（4,275,436 cycles/token）、90.3%（31,585,706）、87.4%（5,606,744）；S=2 未运行真实权重（F-138；[docs/bcu1525_s2.md L232-L237](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_s2.md#L232-L237)）。

## 板卡监控：热管理与 SYSMON 温度总线

- 监控路径：热管理器（`rtl/boards/bcu1525/otpu_bcu_gov.sv`）从 AMD System Management Wizard（system_management_wiz v1.3 rev 25、Vivado 2026.1）的 `temp_out` 总线读取 die 温度；该总线在任一 DRP 寄存器经 AXI 读或写后可能永久停住并保持最后码值，文档记录的概率约每 994 次访问一次（F-139；[docs/bcu1525_sysmon.md L3-L18](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_sysmon.md#L3-L18)）。
- 上游归因与处置：wizard 的 DRP 仲裁器在总线 FSM busy 首拍收到 AXI DRP 请求时丢掉温度总线自己的读，FSM 等待永不到来的 DRDY 且无超时，主机读仍可用；热管理器把 60 s 未变化的 die 码视为无读数（`TEMP_STALE_MS`、STATUS cause bit23、TEMP_AGE 0x48），结束 RUN 并阻止 GO；SYSMON 的 alarm 与过温线不经过该总线、始终有效；主机工具默认不读 DRP 寄存器，冻结总线在 SAFE 下用 wizard 的 SYSMONRR 重启（F-139）。
- 卡上观察（作者报告，2026-10-29）：一张 WG 镜像上 governor 的 TEMP 一直读 code 656（46.05 C）约 3.5 h，同时 SYSMON 自身的温度寄存器（BAR0 0x30400）读出 34、76、40 C，主机对 SYSMON 的 AXI 读仍可用；日志显示冻结开始于 bring-up 脚本经 BAR0 读五个 SYSMON DRP 寄存器的同一秒（F-139；[docs/bcu1525_sysmon.md L22-L33](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_sysmon.md#L22-L33)）。

## 目录组成与数量事实

- `boards/bcu1525/` 在固定提交 HEAD 共 128 个文件：根 3（Makefile、README.md、run_vivado.sh），chat35 26、vivado 24、constraints 18、scripts 14、x2 12、litedram 9、litedram_udimm 9、sim 8、link 5（F-140；[boards/bcu1525/README.md L1-L13](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/bcu1525/README.md#L1-L13)）。
- `targets/` 共 7 个 TOML，其中 bcu1525 系列 4 个（`bcu1525.toml`、`bcu1525-wg.toml`、`bcu1525-s2.toml`、`bcu1525-x2.toml`）；`WG_TARGET` 取值 `bcu1525-wg`/`bcu1525-s2`/`bcu1525-x2`（F-141）。

## 相关概念

- [板卡与多 target：YPCB-00338、镜像演进、bcu1525、Lens 与 scoreboard](/concepts/14-board-and-targets.md)
- [STREAM/DSTEP 状态引擎、WAITW 轮询与 CAPS 能力位](/concepts/12-stream-dstep-caps.md)
- [MM 指令与四列脉动 MXU：48-bit 精确累加、epilogue 与 replay](/concepts/06-mm-and-mxu.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
- [openTPU 增量事实登记表 F-124~F-141](/references/facts-delta.md)
