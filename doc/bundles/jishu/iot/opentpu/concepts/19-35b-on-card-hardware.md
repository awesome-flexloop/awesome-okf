---
okf_version: "0.2"
type: Concept
title: "35B 上卡加的硬件与没付费的探索：WG 8、8 通道适配器、SE 引擎、ICACHE、wide_mxu 与 pf500"
description: "为让 Qwen3.6-35B-A3B 在 BCU1525 上跑，openTPU 加了权重分组 WG 8、8×128 原生通道、独立 SE 引擎与指令缓存；wide_mxu 与 pf500 仍是未上卡的研究结论。"
tags: [openTPU, 35B, weight-groups, native-channels, wide-MXU, se-engine, icache, pf500]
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

## 让 35B 上卡：围绕权重字节流与状态步所加的硬件

Qwen3.6-35B-A3B 要在单张 BCU1525 上解码，作者的着力点是让权重流以 DIMM 带宽进入 MXU、并让 DeltaNet 状态步不再独占总线与 VPU。为此形成了几组硬件增量：权重分组 WG 8 把 MXU 权重口从每步一个 D-byte chunk 扩到 1 KiB；8×128 字节的原生通道适配器让一个切片每周期从 8 个通道取回这个 1 KiB 块；独立的 SE 引擎把状态步从 VPU 旁路出去；指令缓存解除 4,096 条指令上限。另有两项停在文档里的探索：更宽的 MXU（wide_mxu）有 RTL 与板模型数据但没有位流，pf500 是尚未建成的 500 tok/s prefill 研究。本篇只做静态文档与源码走读，未运行 EDA、仿真或板卡。

## 1. 权重分组（WG）：一步 1 KiB 的权重流

**它是什么。** `WG` 是 MXU 每步并排处理的权重行数：`WG > 1` 时一步读 `P = WG × D` 字节（BCU1525 构建为 8 × 128 = 1 KiB，即 8 个通道车道各一拍 128 字节），持有 `WG` 个连续权重行的一个 K-block；MXU 的每个 `MCOLS` 列各取其中一行，与所有列共享的一行激活相乘，结果相对 WG 1 逐位不变（F-159）。WG 8 是 BCU1525 的机器：`targets/bcu1525-wg.toml`、`bcu1525-s2`、`bcu1525-x2` 三个 target 为 WG 8，其余 target 仍为 WG 1；在 ISA 模拟器与 Verilator 上对 WG 1 位精确（F-160）。

**解决哪一类瓶颈。** WG 1 下 MXU 端口 B 每步只取 D = 128 字节，150 MHz 时 19.2 GB/s，约为整卡四个 DIMM 峰值 76.8 GB/s 的四分之一；WG 8 的端口 W 每步取 1 KiB，150 MHz 时 153.6 GB/s，高于 DIMMs（[bcu1525_wg.md L47-L52](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bcu1525_wg.md#L47-L52)）。调度上，decode 的权重 MM（`M = 1`）以 P 字节/周期推进，batch 或 prefill MM 以 `P / M` 推进，每个 group 对所有 M 行只从 DRAM 读一次（F-161）。

**代价与限制（文档原文）。** 分组只改变字节所在位置与调度，不改变 MM 输出的任何一位；约束为 `WG <= MCOLS` 且 `WG × D = NCH × CB`，4-bit 格式下 `R = 2 WG`（[weight_groups.md L23-L32](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/weight_groups.md#L23-L32)）。WG > 1 时所有 MM 必须分组（GALL），自然模式与其端口 B 不再构建（[weight_groups.md L156-L161](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/weight_groups.md#L156-L161)）。源码默认 `WG = 1`，并以 `$fatal` 断言 WG 只能为 1 或 `MCOLS = 8`（[rtl/mxu/otpu_mxu.sv L121-L151](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/mxu/otpu_mxu.sv#L121-L151)、[L280-L289](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/mxu/otpu_mxu.sv#L280-L289)）。

## 2. 原生通道：8 × 128 字节的切片内存适配器

**它是什么。** `rtl/mem/otpu_native_dram.sv` 是切片通向 DRAM 的原生适配器：每通道一条命令流，写数据按写命令顺序、读数据按读命令顺序且无背压。切片通道由 `NCH`（切片通道数，2 的幂且至少 2）与 `CB`（每通道拍字节数，64 或 128）描述：YPCB-00338 与 LiteDRAM 版 BCU1525 为 `NCH 2 × CB 64`；BCU1525 的 WG 构建为 `NCH 8 × CB 128`，即每周期 1 KiB 宽块，由 MXU 在端口 W 整块接收；本章 `NAT_*` 旋钮都不进 Config 或 `arch_hash`，各设置之间位精确（F-162）。

**解决哪一类瓶颈。** 权重流与旁路流量的通道仲裁。每通道端口优先级为 A（MXU scales）1、SW（quantizer QST）2/3、B（DMA 与 natural-mode MXU）4、W（WG > 1 的权重组）5；W 最后，因为 WG 8 的权重流始终有积压，而 B 的需求有界（每周期一个 D-byte chunk）（F-163）。Posted beats 进一步把核心侧等待去掉：`NAT_XPOST` 让控制器的 AXI 数据通道直接把端口 W 的读拍交给 MXU 的 chunk FIFO 车道，`NAT_WPOST` 在取数时接收 B 与 SW 的写数据；XPOST 要求 WG > 1 且 D chunk 为单拍（F-164）。BCU1525 WG target 表将 `NAT_WPOST`、`NAT_SWG`、`NAT_XPOST`、`NAT_RHB` 置 true，`NAT_FILL` 置 false（[native_channels.md L73-L87](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/native_channels.md#L73-L87)）。

**代价与限制（文档原文）。** 关闭 `NAT_FILL`（部分 SW beat 改用字节掩码写出，不做先读后整写）在 NCH 8 / CB 128 切片（yosys，UltraScale+）上把适配器从 42.2K LUT + 3.3K LUT RAM / 26.0K 触发器降到 26.1K + 2.7K / 21.9K，节省约 21K LUT 与 4.2K 触发器每 slice（F-165）。端口 A 的读 run 在 8 通道下会过量取数：`APF 32` 时分组 int8 MM 的 run 抓取近 3 倍于所需 scale 字节，`APF 8` 约 1.45 倍；该测量在 Verilator 上用比 BCU1525 DIMM 更快的 8 通道内存模型完成，**未在 BCU 内存路径上复测**，宽目标取 `APF 8`、`AD 16`（F-166）。`NAT_WHB` 在 BCU1525 上没有 target 使用（[native_channels.md L128-L131](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/native_channels.md#L128-L131)）。

## 3. SE 引擎：把 DeltaNet 状态步从 VPU 旁路出去

**它是什么。** DSTEP 与 STREAM 是步进 Gated DeltaNet 状态的指令。默认情况下其 stream engine 属于 VPU，一次 state step 会占用 VPU 全程。`SE_R` 把流移到独立引擎 `otpu_se_eng`（`rtl/vpu/otpu_se_tail.sv`）并按 `SE_R` 行组运行：`SE_R = 0` 用 VPU 引擎、每周期 1 行、state step 期间 VOP 等待；1 为独立引擎每周期 1 行、VOP 可运行；2 为独立引擎每周期 2 行、VOP 可运行。它仅影响时序，各取值下 ISA、编译器程序与结果逐位相同；`targets/bcu1525-wg.toml`、`bcu1525-s2`、`bcu1525-x2` 设 `SE_R = 2`，YPCB-00338 与 ASIC 保持 0（F-172）。

**解决哪一类瓶颈。** 每个 DSTEP 很长（每周期 8 个 state word：一个 128 × 128 head 需 2,048 周期），其间 VPU 无法做别的事，mixer 的 VOP 与下一层的队列都堵在后面（[se_engine.md L23-L26](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/se_engine.md#L23-L26)）。文档记录另外三种形态被协同仿真排除：更宽的 DSTEP 通道（16 或 32 个/行）不精确，因为部分和加法顺序会变；把 state step 与 VOP 重叠的调度需要 VPU 在 step 期间空闲，也就是独立引擎本身；加宽 state 的 DRAM 请求无收益，因为把 state 流量整个移除后 token 也只移动百分之零点几（[se_engine.md L27-L38](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/se_engine.md#L27-L38)）。

**效果数字（作者报告）。** 在 BCU1525 150 MHz 单卡、Qwen3.5-4B（fp4、int8 head）、位置 60：SE_R 1 + `DMA_DEPTH 128` 为 20.43 tok/s，SE_R 2 + 128 为 21.93，SE_R 2 + 512 为 22.15，再加 `pair_loop=1` 为 22.26 tok/s；相对 SE_R 1 为 +9.0% tokens/s，达到 DIMM 实测流率下界 24.7 tok/s 的 90%；单个 DSTEP 每 head 由 2,303（SE_R 1）降到 1,448（SE_R 2）、1,273（加 `DMA_DEPTH 512`）cycles（F-173）。

**代价与限制（文档原文）。** 切片综合中 SE_R 1 比 SE_R 0 增加约 15K LUT 与 82 DSP，SE_R 2 增加约 39K LUT、38K 触发器与 164 DSP（F-173）。文档正文记录 SE_R 1 还到不了下界：一对 head 的 DSTEP 需 4.6K 周期，而 DIMMs 搬运其字节只需 3.8K；SE_R 2 的剩余瓶颈不是引擎而是写路径——权重流旁一个 head 的 128 KiB state 流量在卡上花约 935 周期，而其字节只需约 300，因为 state 写少量到达 DDR4 控制器且每组都要付总线读写转向代价（[se_engine.md L110-L114](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/se_engine.md#L110-L114)）。

## 4. 指令缓存（ICACHE）：从 4,096 条到 16,384 条指令

**它是什么。** 启用 ICACHE 后，sequencer 的 IMEM 成为对 DRAM 中程序（每条行 32 条指令 = 1 KiB，及其 wait entries 区域）的直接映射指令缓存，程序本身留在 DRAM；不启用时 IMEM 存放整份程序，BCU1525 上是 4,096 条指令，编译器拒绝更长的程序。启用后程序长度只受位流地址位（`CFG_IMEM`）限制，`bcu1525-wg:ic` 为 16,384 条指令；ICACHE 默认关闭（F-174）。源码参数与分区在 [rtl/seq/otpu_seq.sv L92-L94](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/seq/otpu_seq.sv#L92-L94) 与 [L908](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/seq/otpu_seq.sv#L908)。

**解决哪一类瓶颈。** 4,096 条指令上限会拒绝 35B 的更长程序，也迫使程序通过重载切换。文档记录的设计选择是在 2026-10-31 用 bcu1525-wg（4 × DDR4-2400，150 MHz）对全模型指令流回放缓存模型后定的：16 KiB 指令、1 KiB 行（32 条指令及其 256 B wait entries）、直接映射、沿循环栈提前 2 行预取（[icache.md L23-L26](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/icache.md#L23-L26)）。作者报告：该预取下 27B 每 token 停顿 0.0006%、35B-A3B 与 GPT-OSS-20B 为 0.004%（无预取为 0.3-2.2%）；大循环体 1,127-7,945 条指令大于任何所考缓存，每轮都重新取；64 KiB 把 35B 的填行从 796 降到 355（约值 0.04% token）；27B prefill 的 8,971 条指令程序以 0.0001% 停顿重放（F-175）。

**代价与限制（文档原文）。** 实建 `bcu1525-wg:ic` 取 64 行；`otpu_seq` 上 ICACHE 增加约 1,500 LUT 与 1,140 FF，临界路径仍是 sequencer 自身路径。BCU1525（VU9P）每 slice 估算由 IMEM 28.5 RAMB36 + wait entries 4 URAM288 变为 18 RAMB36，节省约 10.5 RAMB36 与 4 URAM 每 slice；代价是 RAM 行宽受填充写 1,024-bit chunk/周期约束，因此 64 行与 16 行耗用相同的 14.5 RAMB36，更窄的行是未做的后续项（F-176、[icache.md L146-L152](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/icache.md#L146-L152)）。

## 5. 更宽 MXU（wide_mxu）：有 RTL、没上卡的探索

**它是什么。** wide_mxu 是不加第二阵列而加宽核心的一组选项：MXU 各列在 2 倍时钟上运行（`MXU_PUMP`）、每 bank 两次 TMEM 写（`WPB 2`）、VPU 复合函数与 softmax（`VPU_CNS 5`、`FSUM`、`VSIG`、`VMAC`）。所有选项要么只改时序，要么是定义精确的新 VOP，token 与未 pumped 机器一致（[wide_mxu.md L7-L10](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/wide_mxu.md#L7-L10)）。pumped 阵列源码参数见 [rtl/mxu/otpu_mxu.sv L121-L151](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/mxu/otpu_mxu.sv#L121-L151)（`PUMP` 在第 151 行），复合函数的 `SIG` 开关见 [rtl/vpu/otpu_se_comp.sv L82](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/vpu/otpu_se_comp.sv#L82)。

**解决哪一类瓶颈。** 长上下文时 decode token 不再只是权重：每个 attention 层都要对整份 KV 缓存打分，相关 MM 与 softmax 随位置增长，BCU1525 上从短上下文到 31k 位置由 4.5 增到 7.4 M cycles/token（每 attention 层每位置约 9.3 cycles，线性到 262k），而 prefill 在任何上下文下都是 MXU 工作（F-168）。文档给出的 bounds 表也写明：MXU 与 VPU 在长上下文共同受限，TMEM 写居次，没有一项单独见效；被排除的方案是 MCOLS 16、D 256 或第二阵列（+1,024 DSP，而 VU9P 一个 die 的 2,280 个 DSP 已用了 1,505 个）以及 16 条 VPU 通道（+28K LUT）（[wide_mxu.md L32-L38](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/wide_mxu.md#L32-L38)）。

**效果数字（作者报告，板模型）。** `bcu1525-wg:wmx` 相对 `bhw16` 在 31,000 位置：35B cut **-9.4%**、27B cut **-4.2%**、GPT-OSS-20B cut **-9.3%**；35B cut 在位置 60 差距在 0.2% 以内（decode 仍在 DRAM 速率）（F-170）。其中 pumped 阵列的机理是：每列为 `otpu_mxpc`，128 个 DSP48E2 跑在 `clk_f = 2 × clk` 下，一个位置在相邻快沿处理两行激活，一次分组 pass 为行 2p 与 2p+1，每 group 需 `ceil(M/2)` 次 pass 而非 M 次，decode 的 M = 1 不变（F-169）。

**代价与限制（文档原文，须按未采用理解）。** 面积（yosys，`otpu_mxu` 单独，`bcu1525-x2` 参数）：56,284 -> 63,098 LUT、57,791 -> 76,486 触发器，约 +6.8K LUT 与 +18.7K 触发器每 slice，无 DSP（F-169）。状态：RTL 在 Verilator 上对 ISA 位精确、在板模型上测过，载体只有 `bcu1525-wg:wmx`、`bcu1525-x2:wmx`（及 `x2:b2`）；生产镜像 `bcu1525-wg:bhw16`、`bcu1525-x2:st16` **不带它**，且**不存在 pumped 位流**：唯一一次 100 MHz 开发构建在布线后时序失败，150 MHz 构建未启动（F-167）。失败细节：setup WNS -2.949 ns（78,832 个失败端点）、hold WHS -0.860 ns、pulse width -0.177 ns；从 checkpoint 找到一个 setup-clean 放置起点（placement 后 WNS +0.048 ns）但该起点构建在布线前暂停；同 RTL 去掉 pump 按 150 MHz 全指令综合比 100 MHz 开发指令多 11.8% LUT，布局后 slice die 多 7.4-7.8% LUT 与 1.7-1.8 个 CLB site 百分点（F-171）。作者也未把它说成已交付：第七节开头就写 **“No bitstream yet.”**，即尚无位流。

## 6. pf500：500 tok/s 的研究，不是结果

**它是什么。** [pf500.md](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/pf500.md) 标题即「Prefill at long chunks: the path toward 500 tok/s on two BCU1525s」，正文开头明确写「A study, not a result」：研究 Qwen3.6-35B-A3B 在两卡 `bcu1525-x2`（4 slice，150 MHz）上的 prefill 受限点、每个 lever 的收益、以及在 ≥2,048 token prompt 上达到 500 tok/s 还需要什么。文献给出的短结论是：当前卡上 prefill 为 **97.6 tok/s**；分阶段设计在板模型上逐阶段达到约 **177 tok/s**；150 MHz 下 500 tok/s 需要器件没有面积容纳的架构；只有第 1 节的卡上行是实测，分阶段设计没有位流（F-177）。

**它报告了什么、以及没有买账的方向。** 文档把数字按来源分级（card / board / model / ISA / proxy），并记录两条标定的口径不同、不可混用；其中第二标定的 `bcu1525-x2:b2` 在板模型上全部阶段串联为 846,592 cycles/token 即 177.2 tok/s，并把 177.2 视为对 prompt 的代理而非整 prompt 协同仿真（[pf500.md L89-L113](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/pf500.md#L89-L113)）。第 4 节结论指出：MXU 是天花板（其工作 233K cycles/token，150 MHz 四 slice 最多 644 tok/s，500 需要它忙 78% token），第二 MXU 放不下（wide-MXU 设计占一个 slice 的 2,280 DSPs 中约 1,660 个），500 tok/s 需要 RTL 达到模型速度且要么每 slice 四个 VPU 要么两个 MXU，二者都不 fit 一个 slice 的 die（[pf500.md L161-L174](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/pf500.md#L161-L174)）。第 5 节「What did not help」列出：超过 512 的 chunk 无收益；更大的 tile（32-row attention tile 310,474 MXU cycles 对两个 16-row 的 311,186）；更多 DMA 命令只 +1.4%；减少 `NAT_XD`（32/16）仅 +0.2/+0.5%；在 SE 引擎上跨多 token row 做 DSTEP 为 -3.0%/-0.9%；TMEM bank-aware 放置上限约 0.5%；更快的 stream engine 已关闭（[pf500.md L176-L189](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/pf500.md#L176-L189)）。这些是作者原文记录的否定/未采用结论，本包不将其当作已实现能力。

## 数量核对（脚本命令）

- `git grep -l '^WG = 8' -- targets` → 3（`targets/bcu1525-s2.toml`、`targets/bcu1525-wg.toml`、`targets/bcu1525-x2.toml`）。
- `git grep -l 'MXU_PUMP' -- rtl` → 5 个文件（`otpu_mxu.sv`、`otpu_board.sv`、`otpu_tech_dsp.sv`、`otpu_slice.sv`、`otpu_top.sv`）。
- `git grep -l 'ICACHE' -- rtl` → 6 个文件。

以上计数均在 openTPU 固定提交 `d84db55712aba0d40811d7762cb052f05d55b7e5` 上执行；文中性能、面积与时序数字均为作者文档/脚本报告，未在本包复测。

## 相关概念

- [项目与六层结构：从模型到板卡的六个抽象层](/concepts/00-project-and-six-layers.md)
- [MM 与 MXU：分组矩阵乘、列复用与权重流](/concepts/06-mm-and-mxu.md)
- [STREAM、DSTEP 与容量：DeltaNet 状态步的指令面](/concepts/12-stream-dstep-caps.md)
- [板卡与多 target：YPCB-00338、镜像演进、bcu1525、Lens 与 scoreboard](/concepts/14-board-and-targets.md)
- [位精确验证体系：validate 四行表、KL 判据与测试金字塔](/concepts/16-verification-system.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
