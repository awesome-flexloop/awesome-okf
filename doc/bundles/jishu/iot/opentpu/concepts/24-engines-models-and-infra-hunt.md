---
okf_version: "0.2"
type: Concept
title: "本轮其余增量：分块 DeltaNet、DMA 二次发射、TMEM 减拷贝、sequencer/VPU、VPU 折算、MiniCPM-V 与基础设施清理"
description: "汇总 8 篇上游增量文档：分块 DeltaNet、DMA LDQ2/LDA、TMEM 泵送与单拷贝、WAITC/VPU 与多行 DSTEP、VPU 折进 MXU、MiniCPM-V 上卡与基础设施裁剪。"
tags: [openTPU, DeltaNet, DMA, TMEM, WAITC, VPU, MXU, KV, MiniCPM-V, 基础设施]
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

本页汇总固定提交 `d84db557` 中其余 8 篇增量文档：分块 DeltaNet（`deltanet_chunk`）、DMA 二次发射与 LDA（`dma_ldq`）、TMEM 泵送（`tmem_pump`）、TMEM 单拷贝（`tmem_nocopy`）、sequencer 与 VPU 及多行 DSTEP（`seq_vpu`）、VPU 折进 MXU 的数据流研究（`dataflow`）、MiniCPM-V 4.7 上卡（`minicpmv`）、基础设施裁剪（`infra_hunt`）。

这些文档是静态走读对象：本包未运行任何 EDA、仿真或板卡；文中周期、面积、dKL 等数字均为上游作者报告，且每篇状态各不相同（有的在实验分支、有的已作为 next-release 提案、有的仅是研究记录）。它们分别延展了既有束里的 DSTEP/STREAM、量化器、MXU、VPU 与板卡/主机链路概念。

## 1. deltanet_chunk：把 DeltaNet 递推按块搬上 MXU

- **问题**：Gated DeltaNet 的 prefill 递推按行跑在 stream engine 的 DSTEP 上，每 value head 每行 2,048 周期，8 个 value head 的 slice 每行 16,384 周期，与 MXU 宽度无关（F-233）；对应既有 [STREAM/DSTEP 状态引擎](/concepts/12-stream-dstep-caps.md)。
- **机制**：WY/UT 分块形态把 C 行一块的递推写成 MXU 上 M1–M8 八个 MM，状态以 fp32 驻留 TMEM 整趟传递；尺度放在量化器 QACT 的 RSCALE/CSCALE 与 epilogue 的 ASCALE，流式操作数经 QST 进 DRAM scratch，状态两端用 STREAM 的 ST16R/ST16W 转换 16-bit 槽位（F-233，[docs/deltanet_chunk.md L23-L37](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/deltanet_chunk.md#L23-L37)、[同文件 L40-L51](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/deltanet_chunk.md#L40-L51)）。
- **数字与结论（作者报告）**：内核选形 C=64、M1 单次 int8、M2–M8 split；该选形每行 MXU 1,808 / VPU 2,580 / 量化器约 5.1K / DRAM 1,078 周期、TMEM 峰值 97K words，数值 dKL 4.566%、相对生产递推 −0.224 ± 0.068 pt（F-234，[docs/deltanet_chunk.md L105-L136](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/deltanet_chunk.md#L105-L136)）。
- **状态**：实验形态。`DNCHUNK`/`DNMERGE` 不进 `CFG_HASH`、没有 target 默认设置，与递推不位精确；所需 RTL 只在 `bcu1525-x2:wmx` 与 `:b2`，未进生产镜像、未上卡（F-233）。

## 2. dma_ldq：DMA 的第二个在飞命令与量化一次 LDA

- **问题**：长 chunk 的 prefill 里 expert-major 运行受 DMA 限制：R 512 时一个 slice 约 8,700 条短 LD 与 4,096 条 ST，每条都付 DRAM 首拍延迟，而 DMA 一次只持有 1 条命令（F-235）；对应 [主机软件栈与 MoE 专家流](/concepts/13-host-stack-serve-moe.md)。
- **机制**：`LDQ 2`（`DMA_LDQ=2`）让第二条命令在飞，下一条命令的 DRAM 读可在上一条的 TMEM 写或 ST 等写回期间发出；`LDA`（`QONCE`，opcode 0x14）把量化器存过一次的行从 DRAM 直接读入 ACT RAM，替代该行的 fp32 `LD` 加 `QACT`（F-235）。
- **数字与结论（作者报告）**：QONCE 下 expert-major 运行 80% 的量化器时间（R 512 每层 1.05M / 1.31M 周期）花在重读已量化行，loads 33.6 MB fp32；LDA 行到 16 B/周期，约 144 周期/entry（QACT 为 256），运行 loads 降至 8.9 MB；模拟 35B R 512 从 164.7 到 191.4 tok/s（+16.2%），两条 DMA 命令在飞时 207.6（F-236，[docs/dma_ldq.md L98-L108](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dma_ldq.md#L98-L108)、[同文件 L124-L140](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dma_ldq.md#L124-L140)）。
- **状态**：只在 `bcu1525-x2:wmx`（LDQ 2）与 `:b2`（LDQ 2 + QONCE），单元 testbench/Verilator 位精确；无生产镜像、未上卡，提速数字是模拟而非实测（F-235）。

## 3. tmem_pump：TMEM 减拷贝、泵送与扩容

- **问题**：一个 slice 的 TMEM 是 64K fp32 words、8 bank，8 个读口与 4 个写口在 FPGA 上各配副本：6 份 8×8K×32 bits 共 384 RAMB36，占卡上块 RAM 的 64%，`u_tmem` 实测 6,158 LUT / 4,060 FF（F-237，[docs/tmem_pump.md L21-L40](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/tmem_pump.md#L21-L40)）；承接 [板卡与多 target](/concepts/14-board-and-targets.md) 与 [ASIC 路径](/concepts/15-asic-nangate45.md) 的存储预算。
- **机制与结论**：每块板“最少副本数”给出的答案是——YPCB 取 3 份泵送 2×（P3），与原卡逐周期同行为；BCU1525 取 3 份（200 MHz，块 RAM 或 UltraRAM）；ASIC 保留 3 份 banked 1R1W（F-238，[docs/tmem_pump.md L718-L722](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/tmem_pump.md#L718-L722)）。
- **为什么不是 1 份**：当前读延迟下，一份副本每个核心周期最多给 2 次读，无论泵多快；改 2 周期读后一份有 2K−1 个读槽，五槽（3×）够用但 YPCB 3× 比时序差 27 ps、4× 差 0.66 ns（作者报告）（F-238）。
- **收益**：P3 同行为下省一半块 RAM（192 RAMB36，20% 的器件）与 22% TMEM LUT；作者建议与 128K TMEM 一起并入 MX column 的 MCOLS 8 构建（F-238，[MM 与四列 MXU](/concepts/06-mm-and-mxu.md)）。**状态**：实验记录，旋钮默认仍为今天的 6 份 TMEM，没有任何数字来自板卡（F-237）。

## 4. tmem_nocopy：不要副本的单拷贝 TMEM

- **机制**：不改 ISA 的单拷贝方案——每个 lane-bank 用一份真双口副本泵送 2×（每核心周期两次读加一次写）、拆成 2 块 RAM；板载仲裁器保留，读冲突在下一周期重放且单元保持，QUANT 3 与 COLL 做 DMA 的访客，读口按实测冲突摆放（QUANT 与 VPU A 同端口 A）（F-239，[docs/tmem_nocopy.md L12-L28](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/tmem_nocopy.md#L12-L28)）。
- **数字与结论（作者报告）**：64K words 下 64 RAMB36，对比今天 384、P3 192；额外 TMEM 读 2.8–8.2%，周期几何均值 +0.70%（最差 p8_q3 +1.66%），13.3K LUT、+0.232 ns（133.33/266.67 MHz）；叠加 WAITC v2 后为 +0.66%（F-239）。
- **选型与 ASIC 代价**：用户选择单拷贝而非 P3 与双拷贝；`r2pgRs` 被定为选择（64 RAMB36、2.8–8.2% 额外读、13.3K LUT、+0.70%）；ASIC 形式（双口 macro、核心时钟）为 24.7–42.2% 额外读、+2.75% 周期，代价是泵送版的五倍（F-240，[docs/tmem_nocopy.md L796-L807](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/tmem_nocopy.md#L796-L807)）。
- **与 dataflow 的联动**：原文称若叠加 dataflow 的折算与 drain 量化，重放下降 98–99%，单拷贝在 4 行/8 行下代价约 −0.00%/−0.15%（F-239）。**状态**：实验（`TMEM_IMPL 0` 仍默认），FPGA 单拷贝尚未全构建（F-239）。

## 5. seq_vpu：sequencer 的 WAITC、VPU 宽度与多行 DSTEP

- **问题与机制**：sequencer 的动态 hazard check 是其 70% LUT、56% FF 与全部 7 个 DSP，也是 banked-TMEM/MX 构建的最差路径；程序是静态的，编译期已知依赖，故用每条指令 64-bit wait entry 的 WAITC v2（顺序单元计数 + VPU 31-bit VOP mask）替换检查（F-241，[sequencer](/concepts/03-sequencer-and-chaining.md)）。
- **数字与结论（作者报告）**：WAITC v2 为 6,797 LUT / 5,722 FF / 0 DSP / 2,682 slices，对比 14,375 / 10,729 / 7 / 5,429（−53%/−47%/−100%/−51%），另加 7 RAMB36 元数据；18 个负载平均 +0.06% 周期（−0.60% 到 +1.52%），位精确；MCOLS 8 构建采用、默认关闭；更便宜的保守检查 +0.9% 到 +61%，被否（F-241，[docs/seq_vpu.md L18-L27](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/seq_vpu.md#L18-L27)）。
- **VPU 与多行 DSTEP**：VPU 有 61% 是 DSTEP 数据通路，composite 4 lane 省 2.9K LUT 却最多 +8.9% prefill、2 lane 最多 +25%，故保 8 lane；多行 DSTEP 将状态 DRAM 字节除以 R（0.8B 在 R=4 时 37.7→9.4 MB），周期 −1.8% 到 −3.7%，双引擎链接上限 −19%（实建 −18.6%），链条已暂缓，ASIC 的 prefill 步交给 MXU 分块 delta rule（F-242，[docs/seq_vpu.md L28-L40](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/seq_vpu.md#L28-L40)，[VOP/VPU](/concepts/07-vop-vpu.md)）。

## 6. dataflow：把 VPU 的逐元素工作折进 MXU 两端

- **问题与机制**：项目问“能否把 VPU 折进 MXU 而不损 decode/prefill”。答案是折在 MXU 两端：量化器输入（QACT/QST 的 EXP+SUM softmax、GLU、NORM、RoPE、mask）、drain 的 ACC（现有 residual）、多行 DSTEP 的 stream engine 输入（DeltaNet 的 conv/L2/SiLU）；drain lane 不变，每个融合算子保持今天 fp32 的顺序（F-243）。
- **数字与结论（作者报告）**：没有任何 co-sim 上限比基线慢超过 0.2%；收益在今天小卡上不大、随列数和上下文增长——decode 0.6–3.1%，prompt 3–12%，MoE 1.6–3.3%，Qwen3-0.6B 的 16 行 prompt tile 在 MCOLS 8 为 −21%、MCOLS 16 为 −37%（4000 上下文 −26%/−49%）；项目 2026-10-12 采纳为扩展 MCOLS 的前置条件；TMEM words −53 到 −75%，单份泵送 TMEM 的代价消失；r2 只带 ACT gating 与夹具/工具，其余为下一版本（F-243，[docs/dataflow.md L27-L75](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dataflow.md#L27-L75)）。
- **数据流主账**：decode 一 token 移动 0.16–2.8 GB DRAM，片上（TMEM/ACT/IMEM）仅占 2–11%（prefill 与 batched 为 17–29%），DRAM 占数据搬运能耗约 75%（HBM 级）到 93%（DDR 级）（F-244）。
- **KV 与格式**：KV 是长上下文/多用户的首要项——Qwen3-0.6B 在 4K 占 38.6%、batch 8 每用户占 83%；4-bit K 在所有模型失败（+0.3 到 +14.8%），6-bit V 仅在部分模型/服务点通过，6-bit K 仍在 K 重要处失败、K 保持 int8；N-pair 为 LFM2.5-230M 4K token 省 6.4%；V^T append 是第二梯队（F-244，[docs/dataflow.md L48-L57](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dataflow.md#L48-L57)，[权重格式族](/concepts/09-weight-formats.md)）。**状态**：研究记录+部分采纳（“折进 MXU”为方向，未见完整 RTL；本包未运行）（F-243）。

## 7. minicpmv：MiniCPM-V 4.7（35B-A3B）上一张位流

- **模型与映射**：MiniCPM-V 4.7-35B-A3B = SigLIP2 视觉塔（ViT 内置 LLaVA-UHD v4 token 压缩）+ projector + Qwen3.5-MoE 语言模型（即 `qwen35-35b` 架构）；映射到一个位流、不加新硬件 op（F-245，[docs/minicpmv.md L3-L18](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/minicpmv.md#L3-L18)）；对应 [35B 上卡硬件](/concepts/19-35b-on-card-hardware.md) 与 [主机软件栈与 MoE offload](/concepts/13-host-stack-serve-moe.md)。
- **检查点**：16 个 safetensors 分片、70.43 GB、1,152 张量；视觉塔+projector 61 张量、0.553 B、1.11 GB；没有 `mtp.*` 张量（尽管配置写了 1 层），因此 MTP 投机解码对该模型不可用（F-245）。
- **格式选择（作者报告，2000 token ppl/dKL）**：选定且默认的 `minicpmv` 格式为 fp4 experts、head int8、DeltaNet 0–19 层 int8、shared expert（mlp）int8：dKL +3.68%（SE 0.14）、常驻 1,520 MiB、35/27 slots、每 token +31 ms，按 formats 规则净值 +3.5；对比 `qwen35-35b` 自身文字模型 +4.00%（SE 0.16）；DeltaNet 层承载大部分损失，早层区间比晚层值钱（F-246，[docs/minicpmv.md L487-L517](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/minicpmv.md#L487-L517)，[量化器](/concepts/08-quantization-unit.md)）。
- **状态**：`minicpmv-35b` 已进入模型表，但注意点里仍写明“视觉权重 int8、无 MTP 头、DSpark 留待后续”；本页为静态走读，未运行模型（F-245、F-246）。

## 8. infra_hunt：基础设施裁剪与重复搬运清单

- **问题与结论**：除 MXU、TMEM、sequencer/VPU 外，YPCB 还准备了哪些工作负载用不到的东西？答案是：工作负载碰到的内存路径按用量配置（decode 控制器达峰值 93–94%，所以不是冗余），余量在从不触碰的诊断、校准与 collective（F-247）。
- **被否的削减**：B FIFO 64、credits 32、A FIFO 32 等深度削减使 decode 付 0.25–1.0% 且降低 DRAM 效率；DMA stream runs 32/16 使 Qwen3.5 decode 付 +0.27%/+0.93%，均被否；XDMA 配置已最小；LiteDRAM 约三分之一核心（约 7K LUT）是配置后闲置的校准硬件，共享是未来杠杆（F-247）。
- **现成杠杆**：`TRACE_DEPTH=0` 释放 32 RAMB36、约 2.3K LUT、约 3.9K FF（0 周期代价）；`COLL_GATHER=0` 在 S=1 下释放约 2.0K LUT、0.9K FF，r2 起为卡默认构建；两者都是构建旋钮，生产默认不变（F-247，[docs/infra_hunt.md L46-L52](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/infra_hunt.md#L46-L52)）。
- **重复搬运**：每次 DRAM 读在途中被预留/缓冲 2–3 次；V^T append 读写每字节一个 64 字节 beat，占 Qwen3-0.6B 一 token 写入的 73%、实测 1.0–1.4% 时间（3–4B 模型 0.2–0.3%）；DeltaNet 状态每 token 进 DRAM 再回，占 Qwen3.5-0.8B DRAM beats 的 6.6%；S>1 的 collective 是经由单一 hub 的串行阻塞 all-gather，PUT/PUTADD 链接引擎被批准为方向（估计 Qwen3-0.6B collectives 从约 175K 周期/token 降到 S=2 的约 8K）（F-248，[docs/infra_hunt.md L57-L65](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/infra_hunt.md#L57-L65)，[两卡 X2 链接](/concepts/18-two-card-x2-link.md)）。**状态**：已合并的只有两个构建旋钮，分析脚本与插桩留在分支；ASIC 侧方向尚无 RTL（F-247、F-248）。

## 相关概念

- [STREAM/DSTEP 状态引擎、WAITW 轮询与 CAPS 能力位](/concepts/12-stream-dstep-caps.md)
- [量化器：QACT/QST、行尺度 Sa/da 与 q8 公式](/concepts/08-quantization-unit.md)
- [MM 指令与四列脉动 MXU：48-bit 精确累加、epilogue 与 replay](/concepts/06-mm-and-mxu.md)
- [VOP 向量指令：20 个功能码、四种广播与归约/OUTER/ARGMAX](/concepts/07-vop-vpu.md)
- [ASIC 路径：NanGate45 + OpenROAD 流程与 PPA 数字](/concepts/15-asic-nangate45.md)
- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
