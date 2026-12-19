---
okf_version: "0.2"
type: Reference
title: "openTPU 增量源码地图与信源固定（d84db557）"
description: "本轮增量复核的 G0 固定记录、ffe997e→d84db557 的 340 提交增量范围、模块地图变化与 C33-C44 计数台账（含旧新对照）"
tags: [openTPU, 源码地图, 信源固定, 增量复核, 计数台账, BCU1525, Bend, 时序闭合]
generated:
  by: "source-code-to-okf-wiki/E"
  at: "2026-12-19T12:00:00+08:00"
verified:
  by: "process:source-code-to-okf-wiki-v"
  at: "2026-12-19T22:20:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: opentpu-pinned-tree-delta
    resource: "https://github.com/FeSens/openTPU/tree/d84db55712aba0d40811d7762cb052f05d55b7e5"
    title: "openTPU 固定提交 d84db557 仓库树"
  - id: opentpu-readme-pinned-delta
    resource: "https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/README.md"
    title: "openTPU README，固定提交 d84db557"
  - id: opentpu-source-map
    resource: /references/source-code-map.md
    title: "上一轮源码地图与信源固定（ffe997e）"
---

## 信源固定记录（G0，本轮增量）

| 项 | 值 |
|---|---|
| 仓库 | [FeSens/openTPU](https://github.com/FeSens/openTPU)（Apache License 2.0） |
| 本轮固定提交 | [`d84db55712aba0d40811d7762cb052f05d55b7e5`](https://github.com/FeSens/openTPU/commit/d84db55712aba0d40811d7762cb052f05d55b7e5)（2026-11-11，`Merge pull request #11 from FeSens/fix-labels`） |
| 上一轮固定提交 | [`ffe997e9a8b8607b07b3d1bb3c1132db0faf044e`](https://github.com/FeSens/openTPU/tree/ffe997e9a8b8607b07b3d1bb3c1132db0faf044e)（2026-10-12，见[上一轮源码地图](source-code-map.md)） |
| 选型裁决 | 仍固定全 hash：本轮引用的全部增量内容（BCU1525 板级支持、Bend 模拟器、150 MHz 时序研究、ASIC 时序回路、批处理与观测）都不在原固定点，tag v0.5 更早，不可用 |
| 引用形式 | 本轮新文档的所有源码链接为 `https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/<path>#L<a>-L<b>` |
| 既有文档 | 首轮 17 概念 / 3 示例 / 4 参考文件保持原固定点 `ffe997e` 的 pinned 链接，不重写、不重排（多轮增量扩展规范） |
| 取证方式 | 静态阅读 + 对固定提交的 `git ls-tree` / `git grep` / Python 脚本计数；**未运行任何测试、未构建位流、未使用 FPGA/板卡、未运行 EDA** |

## 本轮增量范围（ffe997e → d84db557）

- **提交量**：340 个提交（`git rev-list --count ffe997e..d84db557`），706 个文件变更，+208,511 / −8,484 行。
- **主要合并/主题**：
  - `bcu1525-public` 系列：BCU1525（Virtex UltraScale+ VU9P）板级支持——4 条 DDR4 DIMM、两 slice 一卡、两卡 QSFP28 链接、权重分组、原生通道、SE 引擎、指令缓存、更宽 MXU 选项；
  - `timing-ffs` 系列：150 MHz 时序研究与板卡取证（r150a–r150o、loadcal 负载下读窗中心化、pblock 与布局开关）；
  - Bend 语言位精确模拟器（含法则证明、变异测试与 shadow 对拍）与 `--backend bend`；
  - ASIC 时序闭合回路文档与 tcl 增量；
  - 批处理（四个序列槽）、服务 dashboard 与可观测性；
  - 新增模型适配（MiniCPM-V 4.7 等）与若干研究记录（tmem_pump、tmem_nocopy、seq_vpu、dataflow、deltanet_chunk、dma_ldq、infra_hunt、pf500、wide_mxu）。

## 文档增量（docs/）

- `docs/*.md` 从 36 篇到 60 篇：新增 24 篇、修改 29 篇（`git diff --name-status ffe997e..HEAD -- docs` 口径，仅统计 `.md`）。
- 新增 24 篇：`asic_timing_loop`、`batch35`、`bcu1525_s2`、`bcu1525_sysmon`、`bcu1525_wg`、`bend`、`dashboard`、`dataflow`、`deltanet_chunk`、`dma_ldq`、`icache`、`infra_hunt`、`minicpmv`、`native_channels`、`pf500`、`se_engine`、`seq_vpu`、`timing_ffs`、`tmem_nocopy`、`tmem_pump`、`weight_groups`、`wide_mxu`、`x2`、`x2_link`。
- README 新增 `### On a BCU1525 (Virtex UltraScale+ VU9P)` 与 `## ASIC flow` 两节（见 [README](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/README.md)）。

## 模块地图增量

```text
openTPU/（d84db557）
├── bend/              # 新增：Bend 语言的位精确 ISA 模拟器（LAWS/PROOF、cache、prog、server 等，18 文件，16 个 .bend）
├── boards/bcu1525/    # 新的 FPGA 板工程：128 文件（chat35 26、vivado 24、constraints 18、scripts 14、x2 12、litedram/litedram_udimm 各 9、sim 8、link 5，根 3）
├── boards/ypcb-00338/ # 原板工程：本轮扩为 30 文件（150 MHz 时钟/pblock/loadcal 相关脚本）
├── rtl/               # 71 个 .sv/.svh（非 exp 52、rtl/exp 57 文件）；新增 rtl/link（5 文件）与 rtl/boards 的 bcu1525 顶层
├── sim/               # 42 文件（verilator 39、tech 2、yosys 1）
├── opentpu/           # 104 个 .py（host 40；新增 bend_sim.py、loadcal.py 等）
├── tools/             # 137 个 .py（本轮新增 offload 分析、qual、validate、tourney 等脚本）
├── targets/           # 7 个 TOML：bcu1525、bcu1525-wg、bcu1525-s2、bcu1525-x2、nangate45、nangate45-small、ypcb-00338
├── tests/             # 142 个 test_*.py（含 tests/data 夹具）
├── docs/              # 60 篇 .md（顶层 58 + superpowers/specs 2）与 6 张图片
└── asic/              # 51 文件（nangate45 流程新增 cts_latency/grt_repair/fastroute/io_latency/mxu_macros 等 tcl）
```

## 增量规模计数台账（C33-C44）

| 编号 | 口径 | 上一轮 ffe997e | 本轮 d84db557 | 计数命令（HEAD 固定提交） |
|---|---|---:|---:|---|
| C33 | 受跟踪文件总数 | 740 | 1138 | `git ls-tree -r --name-only HEAD` 行数 |
| C34 | `docs/` 下 `.md` | 36 | 60（顶层 58 + specs 2） | `git ls-tree -r --name-only HEAD docs` 过滤 `\.md$` |
| C35 | `rtl/` 下 `.sv/.svh` | 42（非 exp 34） | 71（非 exp 52，`rtl/exp` 57 文件） | `git ls-tree -r --name-only HEAD rtl` 过滤 `\.svh?$` |
| C36 | `sim/` 文件 | 18 | 42（verilator 39、tech 2、yosys 1） | `git ls-tree -r --name-only HEAD sim` 按二级目录分组 |
| C37 | `tests/` 下 `test_*.py` | 78 | 142（`tests/` 全部 `.py` 151） | `git ls-tree -r --name-only HEAD tests` 过滤 `test_.*\.py$` |
| C38 | `opentpu/` 下 `.py` | 75 | 104（`host/` 40） | `git ls-tree -r --name-only HEAD opentpu` |
| C39 | `tools/` 下 `.py` | 94 | 137 | `git ls-tree -r --name-only HEAD tools` |
| C40 | `targets/*.toml` | 4 | 7（bcu1525 系列 4、nangate45 系列 2、ypcb-00338 1） | `git ls-tree -r --name-only HEAD targets` |
| C41 | `boards/bcu1525/` 文件 | 32 | 128 | `git ls-tree -r --name-only HEAD boards/bcu1525`（V 阶段复核修正旧值：ffe997e 下为 32 个，不是 0） |
| C42 | `boards/ypcb-00338/` 文件 | 25 | 30 | `git ls-tree -r --name-only HEAD boards/ypcb-00338`（V 阶段复核修正旧值：ffe997e 下为 25 个，不是 16） |
| C43 | `bend/` 文件 | 0 | 18（16 个 `.bend` + 2 个 `.c`） | `git ls-tree -r --name-only HEAD bend` |
| C44 | `asic/` 文件 | 46 | 51 | `git ls-tree -r --name-only HEAD asic` |

> 旧新对照的口径统一为「固定提交的 `git ls-tree` 计数」，不使用工作区 `find`；两列都可在对应 fixed commit 上复跑同一命令验证。

## 本轮新增文档与事实的对应

| 新增文档 | 覆盖主题 | 事实区间 |
|---|---|---|
| [concepts/17-bcu1525-single-card.md](/concepts/17-bcu1525-single-card.md) | BCU1525 单卡：板卡、镜像与 target、结果表、SYSMON | F-124~F-141 |
| [concepts/18-two-card-x2-link.md](/concepts/18-two-card-x2-link.md) | 两卡 X2：QSFP28 链路、四 slice tensor-parallel、未决差异 | F-142~F-158 |
| [concepts/19-35b-on-card-hardware.md](/concepts/19-35b-on-card-hardware.md) | 权重分组、原生通道、SE 引擎、指令缓存、wide MXU 与 pf500 | F-159~F-177 |
| [concepts/20-bend-simulator-laws.md](/concepts/20-bend-simulator-laws.md) | Bend 模拟器：法则/证明、变异测试、shadow 对拍 | F-178~F-192 |
| [concepts/21-load-aware-timing-closure.md](/concepts/21-load-aware-timing-closure.md) | 150 MHz 时序闭合、负载下读窗、loadcal | F-193~F-208 |
| [concepts/22-asic-timing-loop.md](/concepts/22-asic-timing-loop.md) | ASIC 时序闭合回路与 tcl 增量 | F-209~F-220 |
| [concepts/23-batch-and-serving-dashboard.md](/concepts/23-batch-and-serving-dashboard.md) | 四序列槽批处理、dashboard 与可观测性 | F-221~F-232 |
| [concepts/24-engines-models-and-infra-hunt.md](/concepts/24-engines-models-and-infra-hunt.md) | 其余引擎/算子/模型研究记录 | F-233~F-248 |
| [examples/03-bend-laws-and-shadow.md](/examples/03-bend-laws-and-shadow.md) | 法则与 shadow 对拍的走读 | 引用 F-178~F-192 |
| [examples/04-150mhz-failure-gallery.md](/examples/04-150mhz-failure-gallery.md) | r150a→r150o 的失败档案走读 | 引用 F-193~F-208 |

## 相关参考

- 上一轮源码地图与 C01-C32 计数台账：[source-code-map.md](source-code-map.md)
- 上一轮事实表：[facts.md](facts.md)
- 本轮增量事实表：[facts-delta.md](facts-delta.md)
- 架构洞察（含本轮新增）：[insights.md](insights.md)
