---
okf_version: "0.2"
type: Concept
title: "多请求批处理与观测：35B 的四序列槽、serve dashboard 与寄存器映射 v5"
description: "35B 四序列槽批处理的作者报告、槽与程序键设计、调度和下限，以及 serve dashboard、/metrics 与寄存器映射 v5 新增的 CAPS2 与 BMC 功率观测面。"
tags: [openTPU, Qwen3.6-35B, batching, sequence-slots, serve, dashboard, Prometheus, CAPS2, observability]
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

上一轮本束记录了 35B 的两卡 chat 与单序列 decode（见 [35B 上卡加的硬件](19-35b-on-card-hardware.md) 与 [两卡成一台机器](18-two-card-x2-link.md)）；本提交的上游文档新增了 35B 的多请求批处理（`docs/batch35.md`）与 serve 的观测页面（`docs/dashboard.md`），并在 `docs/observability.md` 中把寄存器映射升到版本 5。本文按固定提交的这三份文档与相关源码入口做静态走读；未构建位流、未运行仿真或板卡，文中所有性能与测量数字均为上游文档的**作者报告**。

## 四个序列槽与两卡数字（作者报告）

- 槽的形态：`Image(batch=N)` 为 N 个等长上下文的槽；上游文档摘要称两张卡上四个 131,072-token 槽放得下、一张卡上两个（F-221；[docs/batch35.md L13-L14](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L13-L14)）。
- 卡上数字（两张 BCU1525、150 MHz，作者报告）：单序列 decode 65.3 tok/s；四个请求同时时设备侧合计约 103 tok/s（103 / 4 约每序列 26 tok/s），为 64-token 一条 leg、每步 3.88 行、不含 prefill 与主机时间的步进速率；按墙钟，同一四请求 256-token 调度上四项合计 decode 速率由 75.6 升到 81.3 tok/s（F-221；[docs/batch35.md L18-L24](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L18-L24)）。
- 瓶颈（按原文）：每行自己的工作（路由专家按 DRAM 速率、DeltaNet 状态在 DMA 上、softmax 在 VPU 上）不会像单元下界假设那样藏在共享权重流之下；四行时 ISA 下界 138 tok/s，仅 DRAM 160 tok/s（F-221；[docs/batch35.md L25-L27](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L25-L27)）。一张卡更早受限：两行起受 DeltaNet 状态引擎限制，随后是 MXU，两个槽是有用规模（F-221；[docs/batch35.md L28-L29](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L28-L29)）。
- 与单请求 65.1 tok/s 的关系：上游在第 4 节卡上表里把单行 decode loop 记为 65.3 tok/s（2.30 Mcycles 一 token），第 5 节 A/B 卡上实测则记 decode alone 在每条 leg 上为 65.1–65.2 tok/s——它跑的是 decode loop 而不是批处理步（F-224、F-225；[docs/batch35.md L169-L175](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L169-L175)、[L257-L258](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L257-L258)）。批处理并不提高单请求速率：每行成本 1.40 Mcycles，而单元下界按约 0.5 倍 DRAM 给它的份额；状态引擎与 MXU 的工作跑在共享流之后而非之下（作者报告，F-224；[docs/batch35.md L180-L181](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L180-L181)）。

## 槽的内存划分与上下文容量

- 低区：一 slice 的 decode 写入全在镜像低区 3,840 MiB；除 KV 与 state 外的 I/O、prefill 行、查找表占一张卡 592 MiB / 两卡 289 MiB；每槽的 DeltaNet state 与窗口为 32.9 MiB（单卡）/ 8.2 MiB（两卡）；每槽每 token 的 KV 为 10.48 KB / 5.24 KB（10 个 attention 层）；有采样的槽另需 sampler words 2.84 MiB（F-222；[docs/batch35.md L83-L91](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L83-L91)）。
- 按上下文 C 的槽数表（上游文档值）：C=262,144 时单卡 1 / 两卡 2；131,072 时 2 / 5；65,536 时 4 / 10；32,768 时 9 / 20；16,384 时 16 / 39（F-222；[docs/batch35.md L93-L101](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L93-L101)）。该表的 131,072 两卡为 5，与摘要“四个 131,072-token 槽放得下”是上游文档两处各自的写法。
- 服务器默认按 262,144 / N 分配每个槽的上下文，除非用 `--cap` 另行指定；槽的数目与上下文是镜像键的一部分，镜像是按它们构建的（F-222；[docs/batch35.md L103-L104](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L103-L104)）。

## 一步的程序：按（槽集，采样种类）键控

- 一步由 `opentpu/llm/batch35.py` 的 `qwen35_batch_step` 承担（F-223；[docs/batch35.md L106-L109](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L106-L109)）。一个程序对应一个（槽集、采样种类）组合：行由其槽与种类（greedy、sampled、带 penalty 的 sampled）命名，每行的位置是五个运行期字——位置、attention 分组、V^T tile 与列、扁平偏移；attention 按分组字循环块、每块按行掩码，整块越过位置的块不改变 online softmax，结果与单序列逐位相同（F-223；[docs/batch35.md L125-L129](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L125-L129)）。
- `BatchWorker35.warm_steps` 在服务器监听前把每个槽集的程序都编译好（两槽三种采样种类最多 15 个；四槽的 greedy 与默认采样为 80 个），使请求加入或离开都不必等待编译；若改为按行的位置作为键则不可扩展：两槽 131,072-token 时，即使块内位置是运行期，也要 262,144 个程序（F-223；[docs/batch35.md L130-L135](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L130-L135)）。

## 四个序列行的硬件约束

上游文档记录在 `bcu1525-x2:st16` 上最初放不下的两项（F-223；[docs/batch35.md L137-L148](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L137-L148)）：

- **地址寄存器**：每行曾占两个随层循环步进的寄存器；V^T append 改为把行作运行期操作数后每行剩一个，五行会差一个，八行需要 V scale 地址的暂存形式。
- **IMEM**：展开后一步放不进 st16 的 4,096 条指令，改为像 prefill 那样让一个单元的 DeltaNet 层走循环。四行表（greedy / sampled with a penalty）：`bcu1525-x2:st16` 展开 4,611 / 5,253、嵌套 2,466 / 3,108，IMEM 4,096；`bcu1525-x2:wmx`（ICACHE）展开 3,888 / 4,530，IMEM 16,384。

## 流水化的 DeltaNet mixer 与步周期

- 卡上每步周期表（作者报告）：B=1 的 decode loop（实测）65.3 tok/s、2.30 Mcycles、DRAM 占 85%；B=4 的步为 6.72 Mcycles、每槽 22.3 / 合计 89.2 tok/s、DRAM 占 56%，对应 ISA 下界 4.337 Mcycles（138.3 tok/s）；上游注明只有 decode loop 在每行都忙时实测，其余行是拟合（F-224；[docs/batch35.md L169-L178](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L169-L178)）。
- 共仿真（position 1,024，模型步在四行时与卡差 1.3%、单行 3.7%）：四行 DeltaNet mixer 原为 DMA 受限且未流水化——89.7K 周期中 DMA 忙 66.6K、空闲 23.1K 等一对的投影，MXU 活跃 19.6K（F-224；[docs/batch35.md L185-L203](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L185-L203)）。
- `_deltanet_slots_ahead` 给各行单序列 decode 的调度：MXU 提前把一对投影进自有缓冲，同时 DMA 跑本对的 DSTEP、VPU 备下一对；一窗口一 load 一 store；load 全在首个 DSTEP 前、store 全在最后 DSTEP 后，gates 留在 TMEM，一行的两个 head 合为一个 DSTEP；它只在不需要展开且缓冲不超过 TMEM 一半时运行（35B 四行占 59.5K / 131K words）。四行 DeltaNet 层共仿真由 166,876 降到 137,617 周期，30 层共 -0.88 Mcycles 一步，共仿真预测卡上四行步约 5.83 Mcycles、约 103 tok/s（作者报告，F-224；[docs/batch35.md L205-L224](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L205-L224)）。

## 卡上 A/B、warm-up 与没动的数字（作者报告）

- 两镜像 A/B（只有程序不同），leg 顺序 A、B、B、A，各自起服务器；每条 leg 的每个回复逐词相等；只比较步数相等的 leg。结果：四行 257 步（每步 2.83 行）5.082→4.370 Mcycles/步（-14.0%）；四行 sampled 257 步 5.124→4.400（-14.1%）；四聊天 6.546→5.584（-14.7%）。实测结论取同比较对的比值，为 -13.5% 到 -14.7%；把拟合外推到四行的做法会随所给 leg 移动 7–9%（同一镜像 89 到 97 tok/s），故未引用（F-225；[docs/batch35.md L226-L255](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L226-L255)）。
- warm-up 表（64 token、各请求一起结束，最接近每行都忙）：两行 1.94 行/步 75.5→88.0、三行 2.91 行/步 84.1→97.8、四行 3.88 行/步 87.9→103.2、四行 sampled 3.88 行/步 87.0→102.1 tok/s；这里 tok/s = 每步行数 × 150 MHz / 步周期，是设备步进速率、不含 prefill 与主机时间（F-225；[docs/batch35.md L242-L253](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L242-L253)）。
- 没动的部分：decode alone 每条 leg 65.1–65.2 tok/s（走 decode loop）；四聊天同时受各自 prefill 限制（647 tokens、每条 leg 50–54 s）；在一条四 greedy 请求的调度上，设备时间 8.71→7.49 s，四项合计 decode 速率 75.6→81.3 tok/s（F-225；[docs/batch35.md L257-L260](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L257-L260)）。

## 下界、限制与未做事项

- 四行地板（均匀路由假设）：仅 DRAM 3.75 Mcycles 一步（160 tok/s），88% DRAM 4.26（141），ISA 下界 4.34（138）；卡上流水化步在 3.88 行/步（一条 leg）约 5.63 Mcycles（F-226；[docs/batch35.md L293-L294](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L293-L294)）。
- 单卡超过四行受状态引擎每周期 8 words 封顶，只有改 RTL 才能抬高；两卡四行以上需要 V scale 地址的暂存形式（F-226；[docs/batch35.md L295-L297](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L295-L297)）。
- 启动：服务器启动时计算步程序的 wait entries，除非程序缓存存得下（磁盘保底 4 GiB，`OTPU_PROG_CACHE_FREE_GB`，低于则跳过写入）：80 个程序在已存 entry 时约 97 s，现算约 260 s（F-226；[docs/batch35.md L298-L300](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L298-L300)）。
- 未做：从 router 日志取得 4–16 行真实路由的并集（它会降低路由字节）；用分页 KV 池替代 N 个等长槽；带槽的 MTP（F-226；[docs/batch35.md L301-L303](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L301-L303)）。

## 服务器里的序列槽 worker

`docs/batch35.md` 第 8 节与 `docs/serve.md` 的“In sequence slots”段描述 `BatchWorker35`（`opentpu/serve/batching35.py`）：请求优先取上下文能接续的槽，其次把 store 中最长匹配恢复到空闲槽，否则从位置 0 开始；prompt 在步之间按层运行喂入该槽，每次迭代至多 512 tokens；单序列独占槽 0 时跑卡的 decode loop；两卡链接失败会重置链接、丢弃槽上下文，并从 store 与已输出内容恢复每个请求一次（F-226；[docs/batch35.md L305-L312](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/batch35.md#L305-L312)，并见 [docs/serve.md L418-L432](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/serve.md#L418-L432)）。源码入口另有 `PREFILL_BUDGET = 512` 与 `warm_steps`（[opentpu/serve/batching35.py L39-L79](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/opentpu/serve/batching35.py#L39-L79)）。

## Dashboard 与 /metrics

- 定位与组成：`otpu-serve` 与 `otpu-serve35` 在 OpenAI 风格 API 旁于 `/` 提供实时 dashboard，并在 `/metrics` 提供 Prometheus 指标；页面是一个自包含文件 `opentpu/serve/dashboard.html`（无 CDN、不引外部字体或脚本），服务器不渲染页面，只发数字（`/api/events` 为 server-sent events，每秒一个快照），由浏览器作图（F-227；[docs/dashboard.md L3-L8](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L3-L8)）。
- 启动方式（按原文）：在卡主机保持开启的终端里运行 `otpu-serve35`，API 在 `http://127.0.0.1:8000/v1`、dashboard 在 `http://127.0.0.1:8000/`；可加 `SERVE35_API_KEY=KEY ... --port 8001`、`--host 0.0.0.0`；`otpu-serve --model qwen3 --backend board --telemetry 2` 对任意模型每 2 s 采卡遥测；无模型无卡时用 `otpu-serve --demo --port 8000`，模拟请求与卡，所有数字标 DEMO DATA（F-227；[docs/dashboard.md L14-L27](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L14-L27)）。
- 面板与缺值口径：每个值来自服务器或卡，读不到显示 `n/a`（无卡、BMC 无功率读数、尚无样本等），绝不自造数字；图表可选 5 / 15 / 30 分钟，悬停显示该时刻值，每图有 Table 按钮。面板覆盖 Top bar、Decode/Prefill、TTFT p50、Requests running、KV context、FPGA die、Power、Throughput、In flight、FPGA utilization、Card、Temperature、Fan control、Host、Time to first token per request、KV cache、Requests、Footer（F-228；[docs/dashboard.md L85-L109](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L85-L109)）。
- 接口：`GET /`（`/dashboard`）为页面本身、不含数据可不带 key 打开；`GET /api/stats` 为最近快照 JSON（`?history=1` 带 30 分钟序列）；`GET /api/events` 先 `hello`（含快照、序列与最近请求）再每秒 `tick`；`GET /metrics` 为 Prometheus 文本格式 0.0.4（F-228；[docs/dashboard.md L138-L143](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L138-L143)）。
- 文档写明的限制：dashboard 自身开销在笔记本上（2026-11-03）用 ISA 模拟器与 serve 测试的小 Qwen3 测得（作者报告），128-token 请求每 token 中位数 off 20.74 ms / 默认 20.84 ms / 20 倍频率 21.30 ms；默认设置差异在重复波动内，20 倍频率的 +2.6% 把默认开销上界压在约 +0.13%；CPU 为 monitor 每 tick 0.29 ms（1 s 一次的 0.03% 核）、sampler 每样本 0.66 ms（2 s 一次的 0.03% 核），一 tick 快照 1.4 KB JSON（F-229；[docs/dashboard.md L234-L253](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L234-L253)）。此外 35B 请求之间的上下文保存/恢复测试只在 ISA 模拟器跑过，上游明言卡上尚未运行（F-229；[docs/dashboard.md L255-L272](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/dashboard.md#L255-L272)）。

## 本轮 observability 文档的改动

- 寄存器映射从版本 4 升到版本 5：因 `CAPS` 位已用满，新增 `CAPS2`（0x05C）；版本 4 位流在该处读得 0xDEADBEEF，主机把 CAPS2 的每项能力都当作存在（F-230；[docs/observability.md L12-L15](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/observability.md#L12-L15)）。
- `CAPS2` 位定义（F-231；[docs/observability.md L45-L52](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/observability.md#L45-L52)）：bit0 GATHER、bit1 NO_OUTER、bit2 DSTEP2、bit3 SE_OWN、bit4 BMC、bit12 ICACHE、bits 14:13 ST16、bit16 FSUM、bit17 SPLITQ、bit18 ST16S、bit19 VSIG、bit20 VMAC、bit21 QHL、bit24 QONCE、bit25 SPLMM。同一改动中，`CFG_IMEM`（0x088）在 ICACHE 下报告最长程序的字数；`CFG_UARCH`（0x094）新增 `[24]` SEQ_WC、`[27:25]` log2 WG、`[28]` ICACHE。
- BMC 功率观测：在 BCU1525 上（CAPS2 bit4）通过板管理控制器 UART 以只读请求读 LTC3884 的 READ_PIN，显示为 “Power 24.8W VCCINT in” 并附 VCCINT 行（输出电压、电流、功率、稳压器与控制器温度、输入电压）；这是 VCCINT 一项而非整卡功率，`--no-bmc` 跳过，`otpu-bmc` 直接读取（F-232；[docs/observability.md L248-L252](https://github.com/FeSens/openTPU/blob/d84db55712aba0d40811d7762cb052f05d55b7e5/docs/observability.md#L248-L252)）。

## 相关概念

- [主机软件栈：chat/serve、卡上批量与 MoE 专家流 offload](/concepts/13-host-stack-serve-moe.md)
- [STREAM/DSTEP 状态引擎、WAITW 轮询与 CAPS 能力位](/concepts/12-stream-dstep-caps.md)
- [两卡成一台机器：X2 链接与四 slice tensor-parallel](/concepts/18-two-card-x2-link.md)
- [35B 上卡加的硬件与没付费的探索](/concepts/19-35b-on-card-hardware.md)
- [BCU1525 单卡：Virtex UltraScale+ VU9P 上的 WG 8 单 slice 镜像与双 slice 变体](/concepts/17-bcu1525-single-card.md)
- [openTPU 事实登记表 F-001~F-123](/references/facts.md)
