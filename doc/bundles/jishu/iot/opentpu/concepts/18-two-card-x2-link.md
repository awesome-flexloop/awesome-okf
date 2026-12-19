---
okf_version: "0.2"
type: Concept
title: "两卡成一台机器：X2 链接与四 slice tensor-parallel"
description: "两张 BCU1525 各两 slice，经两条 QSFP28 连成四 slice tensor-parallel 机器：一份编译一个位流、X2_CARD 选卡、链路与对拍口径，以及 31k 上下文未决差异。"
tags: [openTPU, bcu1525-x2, QSFP28, Aurora, tensor-parallel, co-simulation, X2-link]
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

## 两台卡组成一台 S=4 机器

openTPU 的 x2 路径把两张 BCU1525 各两个 slice 连成四 slice tensor-parallel 机器：32 条 DDR4 通道合计 64 GiB，150 MHz 下 DRAM 带宽 153.6 GB/s；slice 的 collective 经两条 QSFP28 线缆跨卡（F-142，作者报告口径）。文档全程标注四种数字来源——**card** 是两卡运行、**co-sim** 是两板 RTL 仿真、**ISA** 是指令集模拟器、**estimate** 是算术估算（[docs/x2.md L3-L8](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L3-L8)）。本篇为静态走读，未运行仿真、未构建位流、未使用板卡；所有性能、延迟与综合数字均按原文口径标注为作者报告。

机器表（[docs/x2.md L33-L50](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L33-L50)，F-147）：单 FPGA 为 2 slice/32 GiB/16 通道，host 与 compiler 看到的机器为 4 slice/64 GiB/32 通道；两者 CFG_PLATFORM 均为 7，单卡 CFG_HASH=E331F79C、机器 CFG_HASH=D5239726，卡各自 core clock 150 MHz。card c 的本地通道 8j+k 是全局通道 16c+8j+k；slice DRAM 内地址两卡相同；card 1 的程序与 card 0 仅全局 slice id 不同；FPGA 内 slice 0 在 SLR0、slice 1 在 SLR2，hub/control/PCIe 在 SLR1，link 在 SLR2 靠近 QSFP quads（F-147）。

## 一份编译、一个位流与 target bcu1525-x2:st16

编译器以 S=4 编译一次；两张卡持有同一份两 slice 位流，由 X2_CARD 寄存器区分卡号，card c 运行全局 slice 2c 与 2c+1（F-143）。target 固定为 `bcu1525-x2:st16`（S=4）；构建在计算卡的哈希前先派生 S=2 的卡副本，因此卡上携带卡哈希、主机校验后再向 engine 宣告机器哈希（F-147）。

目标文件 [targets/bcu1525-x2.toml L1-L28](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/targets/bcu1525-x2.toml#L1-L28) 的注释与字段记录（F-148）：两卡由 QSFP28（Aurora 64B/66B，每线缆 4 lane）相连；每 slice 38.4 GB/s、系统 153.6 GB/s；150 MHz 构建；`[target]` name="bcu1525-x2"、kind="fpga"、platform_id=7；`[arch]` S=4、D=128、MCOLS=8、WG=8、ACT_BLOCKS=128、ACT_ROWS=16、TMEM_WORDS=131072、IMEM_WORDS=32768、AW=36、DRAM_BYTES=17179869184（16 GiB/slice）。`[platform]` 为 board="bcu1525-wg"、core_mhz=100.0（开发构建先跑 100 MHz）、mem="ddr4"/mem_mts=2400、pcie_gen=3/pcie_lanes=16、cards=2；`[variants.st16]` 设 ST16="e6m9"（[targets/bcu1525-x2.toml L100-L135](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/targets/bcu1525-x2.toml#L100-L135)，F-149）。

## QSFP28 链路与 X2 窗口

链路层（[docs/x2_link.md L10-L15](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2_link.md#L10-L15)，F-150）：每个 QSFP28 cage 承载一条 Aurora 64B/66B 通道，4 条 GTY lane、25.78125 Gb/s、streaming 模式、不使用 Aurora flow control 或 CRC；framing、credits 与两个 CRC-32 由 port 自己实现。作者报告卡上 IBERT 300 s 内 16 个 lane-direction 零错误（每方向 7.84e12 bits，BER <3.83e-13 at 95%），Aurora 两线缆双向 10 分钟 1.98e14 bits 零错误（BER <1.5e-14 at 95%），无 relock、无 channel drop（F-150）。

速率、延迟与面积（[docs/x2_link.md L16-L23](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2_link.md#L16-L23)，F-151）：作者报告每线缆每方向 payload 88.6 Gb/s（11.1 GB/s），hub 的 GATHER 最多 4.8 GB/s（150 MHz 下每秒 8 字），单线缆即可承载；空闲端口到端口 205-208 ns，即 150 MHz 下 31 core cycles；hub 到 hub 单程预算约 39 cycles（原文注明是预算不是实测）。综合估算（synth）通用 endpoint 两 port 为 19.9K LUT sites、8.8K flip-flops、8 RAMB36、58 RAMB18，不含 Aurora core 与收发器。链路无 link-level replay，多卡环形转发只有规格、未构建（F-151）。

RTL 关键参数：`rtl/link/otpu_link_pkg.sv` 定义 WW=256（一个 Aurora 用户字 ×4）、LMAX=32（单消息 payload 字数）、RXW=2048（每 link 的 RX FIFO 字数，64 KB）、PROTO=8'd1；消息类型含 T_DATA=0x44、T_CRED=0x43、T_IDENT=0x4E、T_ABORT=0x41；DATA 的 AUX 为 A_PIECE=1（GATHER piece）、A_BAR=2（BAR token，LEN=0）、A_END=3（保留给 ring）（[rtl/link/otpu_link_pkg.sv L31-L55](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/link/otpu_link_pkg.sv#L31-L55)，F-152）。`rtl/link/otpu_link.sv` 头注释记录两条 link：port 0=QSFP0/quad 231、port 1=QSFP1/quad 230，各为 Aurora 64B/66B x4 streaming core 的用户侧，位于 SLR2 靠近 quads；每 link 含 core clock 侧 `otpu_link_port`、TX FIFO（2^TAW 字）与 RX FIFO（RXW 字）、user_clk 侧 `otpu_link_lane`；模块参数 TAW=9、CFG=32'h0（hello 中发送的 design hash）（[rtl/link/otpu_link.sv L1-L22](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/rtl/link/otpu_link.sv#L1-L22)，F-153）。

## 主机、collective 与两板仿真

hub 与主机路径（[docs/x2.md L52-L119](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L52-L119)，F-154）：

- 远端消息留在 link 的 RX FIFO，直到本地 slice 发出同一 collective，故两卡无需共同起点，RUN=0 不复位 link。
- 多卡机器上 host 清除 wait entry 的 FOLLOW；文档记录首个真实模型运行发现了这一点，否则 tiny 模型的 logits 错误。
- 链路检查失败、header 乱序、对端 ABORT 或 watchdog（COLL_WD 默认 2^26 core cycles，150 MHz 下 0.447 s）会 abort 所有 collective 并广播 ABORT，直到两卡停止后做 link reset。
- X2_SEQ 统计 link reset 以来本地各 slice 发出的 collective 数（mod 65,536，跨 run 累计）；host 的 `CardsTransport` 把寄存器写发往两卡（先 card 1 后 card 0），STATUS 以 AND 合并且 ERROR 以 OR，ICOUNT 按全局 slice 路由；打开时写 X2_CARD、双卡 LRST、等两卡两 port up、读 hellos 检查 cable map 对称；每次 run 后要求两卡 X2_SEQ 相等且按已知动态 collective 数恰好前进。

仿真侧（[docs/x2.md L52-L119](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L52-L119)，F-154）：`IsaCards` 在 S=4 ISA 机器前模拟两卡的寄存器与 DMA 接口；`X2SimTransport` 基于 `sim/verilator/tb_x2.sv`，含两块板 RTL（每板两 slice、memory bridges、MIG 对与 DDR4 模型）、两 hub、两条 `otpu_link_sim` 线缆（L=40 cycles）；`otpu_link_pair` 用真实 link endpoint 换掉线缆模型。co-sim 对 S=4 ISA 参考检查每个 fp32 logit 位、argmax、生成 token 与每 slice 指令计数：tiny Qwen3（3 decode steps、6 生成 token、11,296 cycles/token）与完整 28 层 Qwen3-0.6B（3 decode steps 727,621-728,537 cycles、3 生成 token、每 slice 每步 4,815 条指令、仿真 1 h 18 min、16 GiB）（F-154）。

## 对拍口径：x2_cosim_results.json

`docs/data/x2_cosim_results.json` 是两板 co-sim 的结果记录，顶层写入 `hardware_measurement: false`、`clock_hz: 150000000`、`link_latency_cycles: 40`、`integration_base: "42c0b3b9"`、`tested_core_checkpoint: "d788abade0610786064ce832ea4d3ed72b004e13"`，并记录 mac 结果 passed 172/skipped 2/deselected 7（[docs/data/x2_cosim_results.json L1-L11](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/data/x2_cosim_results.json#L1-L11)，F-155）。

`cuts` 数组按 cut 记录逐项结果，以 q36 项为例：point 为 `cuts/q36-4:fp4:int8:r60`，cycles=191,491、四个 slice 的 instructions 均为 1,845、collectives_mod65536=31、sequences=[31,31]、collective_delta=[31,31]、checked_low_bytes_per_slice=14,568,448、logit_words_checked=4,096、argmax=0、board_projection_cycles=191,851、one_card_cycles=367,844、one_card_speedup=1.9209、projection 的 repeats=10、full_cycles=2,341,665.5、full_tok_s_150mhz=64.057、useful_bytes=1,957,000,000、useful_bandwidth_fraction=0.81614、useful_gb_s=125.36（[docs/data/x2_cosim_results.json L76-L148](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/data/x2_cosim_results.json#L76-L148)，F-156）。须注意 JSON 的 q36 `cycles`=191,491 与 docs/x2.md 三 cut 表中的 co-sim 182,598 并非同一组数字，引用时应带各自文件口径（F-156、F-157）。

## 卡上测量：cuts 与 35B chat

卡上三 cut（作者报告，每 cut 3 次取中位数，[docs/x2.md L190-L200](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L190-L200)，F-157）：

| cut | 卡上 cycles（中位数） | 范围 | co-sim | 卡对 co-sim | 整模型投影 | 占两卡 DRAM |
|---|---:|---:|---:|---:|---:|---:|
| q36-4（Qwen3.6-35B-A3B） | 181,853 | 181,702-181,925 | 182,598 | -0.41 % | 66.8 tok/s | 85.2 %（130.9 GB/s） |
| q38-4（Qwen3.8-27B） | 945,116 | 943,062-946,071 | 940,031 | +0.54 % | 9.30 tok/s | 88.4 %（135.8 GB/s） |
| goss-2（GPT-OSS-20B） | 801,617 | 801,234-801,871 | 809,560 | -0.98 % | 52.8 tok/s | 86.3 %（132.6 GB/s） |

相对单卡 S=1 的 cuts 为 2.02x/1.95x/1.97x；单卡 cycles（367,844/1,839,124/1,580,314）来自早前 study 的程序、非同日构建，作者注明 ratios 仅作 indicative（F-157）。相对单卡自身 DRAM 份额（35B 88.5%、27B 90.6%、GPT-OSS 约 88%），两卡保持 96%/98%/98%（F-157）。

35B chat（作者报告，[docs/x2.md L25-L27](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L25-L27)，F-145）：两卡 decode 65.1 tok/s、单卡 33.3（1.96x）；2,689-token paste 设备端 prompt 97.6 tok/s、单卡 43.0（2.27x）；31k 上下文时 3.10 Mcycles/token、单卡 7.37。每次 qualification 与每个 cut 末尾的指令计数、logits、DRAM 字节与 ISA 模拟器相等，两 hub 的 collective 计数相等，链路无 CRC 或 soft error（F-144）。

## 未决差异：31k 上下文的回复偏离（作者记录为 open）

确定性记录（[docs/x2.md L261-L273](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L261-L273)，F-146）：31k session 在两卡上跑两次，回复逐词相同；按 35B 形状构造的 tiny 模型（16 query heads、2 KV heads、一层 DeltaNet、一层 attention、8 experts top 2）沿 30,870-token prompt 在 S=1 ISA、S=4 ISA、`IsaCards` 与两卡上 logits 逐位一致（21/21 比较）。

作者记录为 **open** 的差异（[docs/x2.md L261-L273](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L261-L273)，F-146）：真实 35B 在 31k 时，prompt 与首个回复前 7 个词与单卡一致；到第 8 个词（约 decode token 9、position ~30,880，位于一个 generate bucket 内），两卡输出 "the details regarding the vault and the guild's seal"，单卡输出 "the answers to your questions"；两句后续都能到正确事实。该差异在比较的两次 run（repeat 与 runwords session）上相同，作者据此记录为非 race、也非间歇链路错误；tiny probe 在 S=4 精确，作者据此记录不是 split 算术的一般问题。原文写明尚未定位（It has not been localized），下一步是对首个不同 logit 位置与真实模型的 ISA 参考（缩短模型或中等规模 proxy）对拍（F-146）。

## 源码与测试计数

按固定提交脚本计数（F-158）：`git ls-tree -r --name-only HEAD rtl/link` 得 5 个文件（`boards/bcu1525/x2/sources_x2.f` 前 5 行同序列出 otpu_link_pkg.sv、otpu_link_cdc.sv、otpu_link_lane.sv、otpu_link_port.sv、otpu_link.sv，[boards/bcu1525/x2/sources_x2.f L1-L5](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/boards/bcu1525/x2/sources_x2.f#L1-L5)）；`git ls-files 'sim/verilator/otpu_link*'` 得 4 个（otpu_link_chan.sv、otpu_link_pair.sv、otpu_link_sim.sv、otpu_link_stub.sv）；`git ls-files 'tests/test_x2*'` 得 3 个（test_x2_card.py、test_x2_fpga.py、test_x2_link.py）；`git ls-files '*x2*'` 得 49 个受跟踪文件；`git ls-files 'boards/bcu1525/x2/*'` 得 12 个文件。文档第 9 节另列 7 个测试文件清单（[docs/x2.md L278-L290](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/x2.md#L278-L290)）。

## 相关概念

- [板卡与多 target：YPCB-00338、镜像演进、bcu1525、Lens 与 scoreboard](/concepts/14-board-and-targets.md)
- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
- [位精确验证体系：validate 四行表、KL 判据与测试金字塔](/concepts/16-verification-system.md)
- [STREAM/DSTEP/CAPS：双通道状态引擎与能力位](/concepts/12-stream-dstep-caps.md)
- [sequencer：顺序派发、WIN=16 足迹窗口与 HALT CHAIN 常驻程序](/concepts/03-sequencer-and-chaining.md)
