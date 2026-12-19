---
okf_version: "0.2"
type: Concept
title: "Bend 语言里的 ISA 模拟器：法则、证明、变异测试与 shadow 对拍"
description: "openTPU 把 ISA 与专家缓存模拟器移植到 Bend 2：U32 softfloat、79+7+15 条法则与证明、14/15 变异捕获、shadow 逐运行对拍与 --backend bend 接入。"
tags: [openTPU, Bend, ISA模拟器, 形式化证明, 变异测试, shadow对拍, fp32, 专家缓存]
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

openTPU 把两个 Python 模拟器移植到了 [Bend 2](https://bend-lang.com)（2.0.38）：ISA 模拟器（`opentpu/isasim.py` 及其 `opentpu/fp32.py` 算术）与专家缓存重放（`tools/offload/cachesim.py` 的 `simulate`）。移植结果与 Python 逐位一致，法则写成 Bend 的类型、证明写成该类型的项，其余等价性由差分运行负责（F-178）。本文是对固定提交 `d84db557` 的静态走读，未运行 Bend、Lean 或任何测试；文中时间与加速比均为上游作者报告。

## 移植的是可运行代码，不是模型

Bend 里 law 是类型、proof 是项；证明直接针对 `sim.bend`、`fp32.bend`、`cache.bend` 本身，测试运行的二进制也由同一批文件构建（F-182）。`--verdict` 会用 BendTT 的内核再次检查证明，而该内核自身有 Lean 证明（F-182）。纯度由 `test_pure` 守住：除 `simpar.bend` 外，每个模拟器文件都不允许 `@unsafe`，于是每次运行都是输入的函数，关于函数的法则对每次调用成立（F-182）。并行不写线程：Bend 运行时把独立调用 fork-join 到所有核，MXU 的行/输出与 sweep 的重放都按此展开；`bend -o` 则把程序编译为 C，去掉解释器（F-182）。

## ISA 模拟器分片：六个数组与文件清单

[`docs/bend.md` L64-L72](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L64-L72) 给出 ISA 侧文件与行数（F-183）：

| 文件 | 行数 | 职责 |
|---|---:|---|
| `bend/fp32.bend` | 456 | `opentpu/fp32.py` 的 U32 softfloat：add、mul、max/min、exp2、log2、recip、rsqrt、整数转换、int8 量化器；RNE、输入输出 FTZ、canonical NaN |
| `bend/word.bend` | 66 | 机器字助手：符号扩展、32 位回绕处的范围检查、64 位乘积高字 |
| `bend/sim.bend` | 3,313 | 一个 slice：全部 ISA 指令（NOP、HALT/HALT CHAIN、LI、ADDI、LOOP、BAR、RLD、WAITW、LD、ST、MM、QACT、QST、VOP、GATHER、DSTEP、STREAM）及 isasim 的检查与错误码 |
| `bend/simpar.bend` | 118 | MXU 行与输出块的并行版本（`Array.fork`/`join`，唯一 `@unsafe` 文件） |
| `bend/machine.bend` | 497 | 多 slice 的轮次、collective（BAR/GATHER）、WAITW 的 host 轮次、超时与死锁 |
| `bend/server.bend` + `bend/srv.c` | 303 / 100 | 在多次运行间保留机器的 server 进程 |
| `opentpu/bend_sim.py` | 386 | 驱动：`BendMachine`（isasim.Machine 的 API）、`BendBackend`（Engine backend） |

一个 slice 的状态是六个 `Array<U32>`：`c` 控制字（寄存器、状态字、循环栈、运行参数、IMEM）、`t` TMEM、`a` ACT RAM 与尺度记录、`d` DRAM、`h` VPU hazard stamps、`x` scratch；每条指令是 slice 到 slice 的函数，数组因单一所有者而原地更新（F-184）。机器按轮推进：每个可运行 slice 跑到 halt、等待 collective 或轮询未成立的 WAITW；当所有可运行 slice 都在轮询，server 把轮次交给 host 并回复 HOSTS，host 之后 HOST 重读轮询字，若都不成立则以 isasim 的 timeout 结束（F-184）。

## 服务端协议与 `--backend bend`

`build/otpu_bend` 由 `bend/server.bend` 构建，`bend/*.bend` 或 `*.c` 更新时重建；host 通过两条管道与 server 通信，fd 由 `OTPU_BEND_IN`/`OTPU_BEND_OUT` 传入（F-185）。每条命令是 16-word header（F-185）：

| 命令 | 作用 |
|---|---|
| INIT | 按 `isasim.Config` 建机器 |
| DATA | 单个 slice 的 DRAM、TMEM、ACT RAM 或控制字进出 |
| LOAD | 载入程序到 IMEM 及 8 个运行参数 |
| RUN | 运行机器（顺序或并行 MXU） |
| HOST | host 轮次结束后重新轮询并继续 |
| QUIT | 停止 server |

机器在两次运行之间留在 server 内，因此 Engine 的权重只需写一次；`BendBackend` 是 Engine 的 drop-in backend，入口为 `Engine(..., backend=bend_backend())`，或 otpu-chat、otpu-serve、`tools/validate.py`、`tools/compare_hf.py` 的 `--backend bend`（F-185）。MXU 是模板参数 `~mm`：server 选 `sim.bend` 的 `mm.seq`（顺序）或 `simpar.bend` 的 `mm.par`（把行与输出按 4,096-word 块拆到多核，结果相同）；8 线程下并行 MXU 把 Qwen3-0.6B prefill 从 1.24 降到 1.00 s，单个 1x8192x1024 MM 相对 isasim 的 NumPy 为 17.4x（顺序版 8.3x，作者报告）（F-185，[docs/bend.md L97-L118](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L97-L118)）。

## 法则与证明：证明器收什么，检查器跑什么

法则总账：fp32 算术与机器字 79 条 + 10 条引理（其中 19/89 对任意 word 或 control array 成立，由 case splits 与对字位的归纳证明），整程序 7 条，缓存 15 条 + 1 条引理（F-180）。全部检查通过；89 条 word laws 在 BendTT 的 Lean-proven 内核中再次通过，15 条 cache laws 中 12 条通过（F-180）。

分层写在 [`bend/LAWS.bend` L6-L11](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/bend/LAWS.bend#L6-L11)：带 `for` 的法则对变量每个值成立（每个 32 位字、每个 control array）；其余法则针对命名输入，由检查器中的求值证明——包括与 `opentpu/fp32.py` 一致的 IEEE-754 角点、每个字节、32 位回绕处的范围检查；整程序法则放在 `prog/LAWS.bend`，因为它们导入整个 `sim.bend`，`--verdict` 的内核内存放不下（F-188）。这也解释了「证明覆盖」与「求值覆盖」的边界：`for` 法则覆盖全字域，角点与程序法则靠检查器把两侧算到同一值。

但法则不证明 Bend 模拟器在每个程序上等于 isasim；该等价性依赖差分运行。法则钉住算术角点与机器不变量，并随代码变化继续成立；`tests/test_bend.py` 每次运行检查全部三个证明文件（F-186）。

## 变异测试：14/15 与两条被补出的法则

对 `fp32.bend` 与 `word.bend` 的 15 个手工 mutant，法则捕获 14 个；剩下一个交换等幅 add 的两个操作数，结果相同、与原实现等价（F-189）。两个更早的幸存者留下了可复用的补强方式：粘滞位损坏的 mul 催生 `mul_sticky` 法则；log2 的边界 `>=` 被改成 `>` 催生 `log2_sqrt2` 法则（F-189）。

`log2_sqrt2` 的具体数值是这条法则的钥匙：sqrt(2) 处的有效数 `3FB504F3` 取低区间，log2 得 0.49999994（`3EFFFFFE`）；若当作 1.414... 则得 0.5（即边界 `>=` 写成 `>` 的情形）；法则写作 `F.log2(1068827891) == 1056964606`（F-190，见 [`bend/LAWS.bend` L221-L224](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/bend/LAWS.bend#L221-L224)）。

## shadow 对拍：每次 isasim 运行都重跑一遍

`pytest -p bend_shadow`（`tests/bend_shadow.py`）把测试套件中每次 isasim 运行从同一状态在 Bend 机器上重跑，要求结束时的 DRAM、TMEM、ACT RAM、寄存器、指令计数、stalls 与 chains 相同，或停在相同错误；会改变 host 状态的 WAITW host 运行被跳过（F-192）。表列结果（作者报告）：laptop 上 test_qwen3 顺序 1,049、并行 1,102 一致（各跳过 5）；test_isa、test_kernels、test_mx、test_stream、test_vops、test_gemma4 合计 275 一致、18 相同错误、68 跳过、0 mismatch（F-192）。

已知不一致项只有一类：host B 的 5 个 mismatch 仅差 HALT CHAIN 计数（7 vs 0、9 vs 0），来自 gemma4 两个 PLE-on-host 测试与 chatkv 三个 MTP rollback 测试；原因是 isasim 跨 run 累计 chains，而 shadow 拿单 run 计数来比（97ee4630 修复）。修复后同样 5 个测试在 laptop 上 531 次运行全部一致、0 mismatch（F-192）。

## 专家缓存：更独立的并行形状

缓存的 Bend 实现单独成目录：`bend/cache/cache.bend` 1,062 行做一次 router trace 的重放（与 `cachesim.simulate` 一致，覆盖 static、lru、lru_layer、lfu、opt，含 warm list 与 profile prior），`bend/cache/main.bend` 155 行把一个 sweep 的 job 列表 fork-join，`tools/offload/cache_bend.py` 85 行封装 `sweep(req, jobs)`（F-187）。标量 CLI `tools/offload/cachesim.py --bend` 在 Bend 上跑 sweep，没有 prediction coverage（Bend 返回每 token 的 misses，而非 miss 集合）；Qwen3.5-35B 的整条 CLI run 从 57.0 降到 2.2 s 且 `--json` 行相同（作者报告；Python run 另算 coverage）（F-187）。在 200 replays/模型的汇总表里，三个模型的 sweep 加速为 58x、60x、65x（作者报告）（F-179）。

## 性能数字怎么读

汇总表里 Bend 列是 ISA 模拟器在 4 线程下的最佳值、cache sweep 在 runtime 默认线程数下（所有核）的数值（F-179）。代表数字：Qwen3-0.6B decode 1.339→0.089 s/token（15.0x，单线程 0.181 / 7.4x）、prefill 9.75→0.94 s（10.4x）；Qwen3.5-0.8B decode/prefill 12.4x/10.1x；LFM2.5-230M 15.1x/7.6x；test_qwen3 的 1,102 runs 316.1→23.9 s（13.2x）（F-179）。这些均为上游作者在 Apple M5 laptop 上的报告，不是本包实测。

## 跑起来与无 Bend 主机

Bend 2 默认装在 `~/.bend/bin/bend`（`OTPU_BEND` 可另指），需设 `BEND_NO_TELEMETRY=1`；`--verdict` 需 PATH 上有 Lean（elan）（F-191）。命令入口包括三个 `bend .../PROOF.bend --check-only`、`pytest tests/test_bend.py`、`pytest -p bend_shadow`、`pytest -p bend_backend`、`tools/bend_bench.py --model qwen3 --threads 0,1,4`、`cachesim.py --bend`、`otpu-chat --backend bend`（F-191）。

无 Bend 主机靠 `OTPU_BEND_BIN`：在一台有 Bend 的机器上执行 `bend bend/server.bend -o x.c` 再 clang 成 server 二进制，`BendMachine` 直接使用这个二进制而不调用 `build()`；`OTPU_BEND_THREADS` 指定线程数，`OTPU_BEND_SEQ=1` 切顺序 MXU，`OTPU_BEND_LOG` 记录 shadow 每 run 的 JSON 行，`OTPU_BEND_DUMP` 把 mismatch run 的 state pickled 保存（F-191）。

## 相关概念

- [fp32 数值契约（上）：RNE+FTZ、非完整 IEEE 754 与零/NaN 规则](/concepts/04-fp32-contract.md)
- [fp32 数值契约（下）：exp2/log2/recip/rsqrt 的固定序列与 ulp 边界](/concepts/05-elementary-functions.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
- [示例：一条 law 杀死一个 mutant，一次 shadow 对拍走读](/examples/03-bend-laws-and-shadow.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
