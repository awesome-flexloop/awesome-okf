---
okf_version: "0.2"
type: Example
title: "示例：一条 law 杀死一个 mutant，一次 shadow 对拍走读"
description: "以 log2_sqrt2（3FB504F3 边界）与 pytest -p bend_shadow 为线索，按命令走读 Bend 模拟器的证明检查、变异捕获与差分对拍流程"
tags: [openTPU, 示例, Bend, 形式化证明, 变异测试, shadow对拍, ISA模拟器]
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

本示例对应事实 F-178~F-192，走读 openTPU 的 Bend 2 模拟器如何用一条 law 捕获 `log2` 边界 mutant，以及如何用 `pytest -p bend_shadow` 让每次 isasim 运行在 Bend 机器上重跑对拍。**本包为静态走读，未执行下列任何命令**；命令来自 [`docs/bend.md` L321-L343](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L321-L343)（F-191），时间与计数均为上游作者报告。

## 步骤 0：确认前置条件

- Bend 2 安装到 `~/.bend/bin/bend`，用 `OTPU_BEND` 可另指；运行时设 `BEND_NO_TELEMETRY=1`（F-191）。
- `--verdict` 需要 PATH 上有 Lean（elan）；没有 Lean 就跳过这一步（F-191）。
- 如果当前主机没有 Bend，可用 `OTPU_BEND_BIN` 指向别处生成的 server 二进制：先在带 Bend 的机器上 `bend bend/server.bend -o x.c`，再 clang 编译，`BendMachine` 直接使用它而不调用 `build()`（F-191）。

```sh
export BEND_NO_TELEMETRY=1
export OTPU_BEND=~/.bend/bin/bend          # 默认位置，可省略
export OTPU_BEND_BIN=/path/to/otpu_bend    # 仅无 Bend 主机：用别处 clang 出的 server
```

## 步骤 1：跑三个证明文件的检查

命令（[`docs/bend.md` L324-L328](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L324-L328)，F-191）：

```sh
bend bend/PROOF.bend --check-only            # word laws（可加 --verdict）
bend bend/prog/PROOF.bend --check-only       # program laws
bend bend/cache/PROOF.bend --check-only      # cache laws
PYTHONPATH=.:tests python3 -m pytest tests/test_bend.py
```

**看什么**：检查器打印通过（原文给出的提示串是 `ALL PROOFS CHECK`，见 [`bend/LAWS.bend` L1-L4](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/bend/LAWS.bend#L1-L4)），对应三组法则全部通过（F-180）。具体总账：fp32 算术与机器字 79 条 + 10 条引理（其中 19/89 对任意 word 或 control array 成立），整程序 7 条，缓存 15 条 + 1 条引理（F-180）。`--verdict` 用 BendTT 的 Lean-proven 内核复查：89 条 word laws 全部通过，15 条 cache laws 中 12 条通过；program laws 因内核内存放不下 `sim.bend` 而只由 Bend 检查器覆盖（F-180、F-188）。

`tests/test_bend.py` 每次运行都会检查全部三个证明文件（F-186）；在无 Bend 的机器上该套件会跳过，但有 `OTPU_BEND_BIN` 时只跳过检查器相关用例（见 [`tests/test_bend.py` L1-L6](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/tests/test_bend.py#L1-L6)）。

## 步骤 2：看一条 law 如何杀死 mutant——`log2_sqrt2`

先读法则本体 [`bend/LAWS.bend` L221-L224](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/bend/LAWS.bend#L221-L224)（F-190）：

```text
law log2_sqrt2:
  {F.log2(1068827891) == 1056964606 : U32}
```

**读法**（F-190）：Bend 没有十六进制字面量，注释把十进制换回位模式——输入 `1068827891 = 3FB504F3` 是 sqrt(2) 处的有效数，走低区间后 `log2` 得 `0.49999994`（`3EFFFFFE`，即 `1056964606`）；若把它当作 1.414... 则得 `0.5`。这正是 log2 范围归约的边界；把边界比较 `>=` 改成 `>` 的 mutant 会落错区间，于是被这条法则杀死（F-189、F-190）。

再看证明：[`bend/PROOF.bend` L340-L341](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/bend/PROOF.bend#L340-L341) 里 `def Laws.log2_sqrt2()` 的函数体是 `{==}`；证明器证明「两侧算到同一个值」的等式时，由检查器直接把两侧求值比较（F-188）。这也对应法则分层：这条 law 没有 `for`，针对命名输入，由检查器中的求值证明（F-188）。

**静态对照变异记录**：`docs/bend.md` 记录了一个早先幸存者——log2 的边界 `>=` 改成 `>`——它催生了 `log2_sqrt2`；同类还有粘滞位损坏的 mul 催生 `mul_sticky`（F-189）。在 15 个手工 mutant 中，法则捕获 14 个；剩下一个交换等幅 add 两个操作数、结果相同，与原实现等价（F-189）。

**可选练习（本包未执行）**：在自己的副本中把 `bend/fp32.bend` 里 log2 的边界比较改成 `>`，重跑 `bend bend/PROOF.bend --check-only`。按原文记录，预期 `log2_sqrt2` 失败（F-189、F-190）；这里只转述原文，不声称本包跑过。

## 步骤 3：跑一次 shadow 对拍

命令（[`docs/bend.md` L329-L330](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L329-L330)，F-191）：

```sh
PYTHONPATH=.:tests python3 -m pytest -p bend_shadow tests/test_isa.py \
  tests/test_kernels.py tests/test_mx.py tests/test_stream.py tests/test_vops.py \
  tests/test_gemma4.py
```

**看什么**：`pytest -p bend_shadow` 把套件中每次 isasim 运行从同一状态在 Bend 机器上重跑，要求结束时的 DRAM、TMEM、ACT RAM、寄存器、指令计数、stalls 与 chains 相同，或停在相同错误；会改变 host 状态的 WAITW host 运行被跳过（F-192）。文档表中这一组六个套件合计 **275 次一致、18 次相同错误、68 次跳过、0 mismatch**（作者报告，F-192）；同一张表还记录 laptop 上 test_qwen3 顺序 1,049 / 并行 1,102 次一致（各跳过 5），host A 的四个测试 2,908 次一致、10,994 跳过，host B 的八个测试 10,110 次一致、1 次相同错误、10,275 跳过、5 次 mismatch（F-192）。

**已知不一致项**：host B 的 5 次 mismatch 仅差 HALT CHAIN 计数（7 vs 0、9 vs 0），来自 gemma4 两个 PLE-on-host 测试与 chatkv 三个 MTP rollback 测试；原因是 isasim 跨 run 累计 chains，而 shadow 用单 run 计数比较（97ee4630 修复）。修复后同样 5 个测试在 laptop 上 531 次运行全部一致、0 mismatch（F-192）。

**记录与回放**：`OTPU_BEND_LOG` 文件追加每次运行的 JSON 行；`OTPU_BEND_DUMP` 把 mismatch run 的运行信息与状态 pickled 保存以便重放（F-191）。

## 步骤 4：把 Bend 当作 backend 而非 shadow

命令（[`docs/bend.md` L330-L333](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L330-L333)，F-191）：

```sh
PYTHONPATH=.:tests python3 -m pytest -p bend_backend tests/test_qwen35_moe.py
otpu-chat --backend bend --model qwen3 ...
```

**看什么**：`pytest -p bend_backend` 把默认跑在 isasim 上的 Engine 改为跑在 Bend 机器上（`BendBackend`，含 host hook）；测试自身按各自的参考检查结果（见 [`tests/bend_backend.py` L1-L23](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/tests/bend_backend.py#L1-L23)）。产品入口即 `--backend bend`：otpu-chat、otpu-serve、`tools/validate.py`、`tools/compare_hf.py` 均把 `BendBackend` 作为 drop-in backend 接入（F-185）。为什么需要这条路径：带 host hook 的运行在 shadow 里会被跳过，因为 host 改变了 host 状态，无法从同一状态重放。

## 步骤 5：缓存 sweep 与基准脚本

命令（[`docs/bend.md` L331-L332](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/bend.md#L331-L332)，F-191）：

```sh
python3 tools/bend_bench.py --model qwen3 --threads 0,1,4
python3 tools/offload/cachesim.py --bend ...
```

**看什么**：`cachesim.py --bend` 在 Bend 上跑 sweep，覆盖 static、lru、lru_layer、lfu、opt 五种策略；它没有 prediction coverage（Bend 返回每 token 的 misses 而非 miss 集合），Qwen3.5-35B 的整条 CLI run 从 57.0 降到 2.2 s 且 `--json` 行相同（作者报告，F-187）。`bend_bench.py` 用来在 isasim 与不同线程数 Bend 之间比较（F-191），汇总数字如 Qwen3-0.6B decode 15.0x、prefill 10.4x、缓存 sweep 58x/60x/65x 均按原文标注为作者报告（F-179）。

## 步骤 6：自检清单

- 三个 `--check-only` 均通过；若跑了 `--verdict`，89 条 word laws 与 12/15 条 cache laws 通过，program laws 不在内核内检查（F-180、F-188）。
- 能解释 `log2_sqrt2` 为何在边界 `>=` 改成 `>` 时失败，并说出 `3FB504F3 → 3EFFFFFE` 的判据（F-189、F-190）。
- shadow 对拍比较的字段、跳过规则、0 mismatch 的结论与 5 个 HALT CHAIN 框架伪差（已修复为 531 一致）都能对上原文（F-192）。
- `--backend bend` 的四类入口与 `OTPU_BEND_BIN` 的无 Bend 主机方案能对上原文（F-185、F-191）。

## 相关概念

- [Bend 语言里的 ISA 模拟器：法则、证明、变异测试与 shadow 对拍](/concepts/20-bend-simulator-laws.md)
- [fp32 数值契约（上）：RNE+FTZ、非完整 IEEE 754 与零/NaN 规则](/concepts/04-fp32-contract.md)
- [fp32 数值契约（下）：exp2/log2/recip/rsqrt 的固定序列与 ulp 边界](/concepts/05-elementary-functions.md)
- [位精确验证体系：validate 四行表、KL 判据与 78 文件测试金字塔](/concepts/16-verification-system.md)
- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
