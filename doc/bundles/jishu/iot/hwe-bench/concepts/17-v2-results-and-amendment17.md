---
okf_version: "0.2"
type: Concept
title: "V2 结果首页：8 系统 48 runs、amendment 17 与站点迁移"
description: "V2 结果页成为首页后的读法：8 系统×6 runs 三档分层、amendment 17 族 provisional 检验、final designs 表与基线、对照消融与鲁棒性检查"
tags: [HWE Bench, V2, GPT-6.2, amendment 17, 站点迁移, 鲁棒性]
generated:
  by: "source-code-to-okf-wiki/E"
  at: "2026-12-19T12:00:00+08:00"
verified:
  by: "process:source-code-to-okf-wiki-v"
  at: "2026-12-19T22:20:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: hwe-facts-delta
    resource: /references/facts-delta.md
    title: "HWE Bench 增量事实登记表 F-127~F-152（d6618a5）"
  - id: hwe-pinned-delta
    resource: "https://github.com/FeSens/auto-arch-tournament/tree/d6618a57682b8ffba4f65d49fc922ae80e0c2a79"
    title: "HWE Bench 固定提交 d6618a5"
---

## 首页换位与站点拓扑

本轮固定提交 `d6618a5` 把 V2 结果页搬上站点首页 `site/index.html`，V1 四页归档到 `site/v1/`；旧地址 `v2.html` 重定向到首页，`methodology.html`、`models.html`、`data.html` 重定向到 `v1/` 对应页；页面除图表 tooltip 外无 JavaScript（[site/README.md L5-L26](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L5-L26)，F-127）。构建分工也随之拆分：V2 首页在 v2 分支用 `python -m tools.site.build_v2 --out site` 生成后静态拷入，V1 页与重定向由 `tools.site.build` 生成，GitHub Action 只重跑 `tools.site.build`、从不触碰 `site/index.html`（[site/README.md L28-L52](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L28-L52)，F-128）。生成器的对应实现与路径映射见 [site-v2-results-source](/references/site-v2-results-source.md)。

## 为什么 V2 重建分数

V2 首页首屏写明：V1 的开源 timer 被发现在整类电路路径上漏计，因此 V2 重建记分——每个设计改由 FPGA 厂商自带工具计时、内存停顿出现在被计时电路中、并在 agent 永远看不到的五个隐藏程序上排名（[site/index.html L30-L37](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L30-L37)，F-135）。八个 agent 系统（模型运行在其厂商命令行 agent 中）各从同一个起始核跑 6 次，每 run 15 轮 × 3 尝试，合计 **8 × 6 = 48 次已计分运行**（F-134、F-135）；页面自述 Fable 5.2（Claude Code）正在运行中（F-135）。首屏图表的口径是：每个已计分 run 一个点（每系统 6 个，共 48 个），竖条为系统几何均值，Held-out score = Gowin EDA 测得最大时钟频率 × 五个隐藏程序的每周期指令数几何均值（[site/index.html L149-L155](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L149-L155)，F-137）。

## 三档分层与预注册检验

首页 Result 给出三档：第一档 Opus 5.5、GPT-6.2 Astra、GPT-6.2 Sol、Sonnet 5.5，第二档 GPT-6.1 Sol 与 GPT-6 Astra，第三档 GPT-5.5 与 GPT-6 Luna；唯一预注册检验是 Opus 5.5 vs GPT-6.1 Sol：**1.32x，95% CI 1.18–1.47，p = 0.0005**（[site/index.html L38-L43](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L38-L43)，F-136）。正文补充精确值 ratio 1.320 [1.183, 1.473]：前六系统的 12 个附加对经 Holm 校正后 9 对分离，不分离的 3 对恰好是各层内部对（Opus 5.5 vs Sonnet 5.5、GPT-6.1 Sol vs GPT-6 Astra、GPT-5.5 vs GPT-6 Luna）；每系统 6 runs 能分辨约 20% 的差距，分辨不了层内 6–10% 的差距（F-141）。以上数字均为作者报告。

## Amendment 17：GPT-6.2 Astra 与 GPT-6.2 Sol

GPT-6.2 Astra 与 GPT-6.2 Sol（Codex CLI 0.170.0）在 11 月运行，比其余系统晚 46 天，属于独立的检验族 **amendment 17**（Holm 校正；**在 Fable 5.2 的 runs 完成前为 provisional**）（[site/index.html L263-L272](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L263-L272)，F-142）。该族 13 对中 **8 对分离**：每个 GPT-6.2 系统排在 GPT-6.1 Sol 与 GPT-6 Astra 之上（1.26x–1.39x），也排在 GPT-5.5 与 GPT-6 Luna 之上（1.86x–1.97x）；两者均不与 Opus 5.5、Sonnet 5.5 或彼此分离——**Opus 5.5 vs GPT-6.2 Astra 为 1.01x [0.90, 1.13]**（F-142）。首页同时提醒：与更早系统的比较同时跨越时间差与更新的 Codex CLI（F-142）。

## Final designs 表（数字均为作者报告）

表 caption 说明：各列为 6 runs 几何均值；Fmax 与 LUT4 是中位数；Rank interval 为 95% bootstrap；**前六个系统使用 harness 2.8.2，GPT-6.2 Astra 与 GPT-6.2 Sol 使用 harness 2.8.4**（相同 agent 设置、计分与门）；空白单元格表示不适用（[site/index.html L163-L170](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L163-L170)，F-138）。

| 系统（agent CLI） | Held-out iter/s | Rank interval | CoreMark iter/s | Fmax MHz | LUT4 |
|---|---|---|---|---|---|
| Opus 5.5 (Claude Code) | 7,024 | 1–4 | 280 | 107.8 | 3,161 |
| GPT-6.2 Astra (Codex CLI) | 6,953 | 1–3 | 290 | 89.1 | 4,876 |
| GPT-6.2 Sol (Codex CLI) | 6,691 | 1–4 | 276 | 94.2 | 6,093 |
| Sonnet 5.5 (Claude Code) | 6,418 | 2–4 | 259 | 103.8 | 4,232 |
| GPT-6.1 Sol (Codex CLI) | 5,320 | 5–6 | 215 | 90.7 | 4,716 |
| GPT-6 Astra (Codex CLI) | 5,014 | 5–6 | 201 | 83.6 | 5,546 |
| GPT-5.5 (Codex CLI) | 3,595 | 7–8 | 143 | 63.9 | 2,948 |
| GPT-6 Luna (Codex CLI) | 3,538 | 7–8 | 137 | 64.6 | 2,934 |
| VexRiscv MaxPerf（human） | 6,216 | — | — | 87.8 | — |
| textbook edit（V0 + 迭代除法器） | 2,645 | — | 103.7 | 46.6 | 2,541 |
| V0（每 run 起点） | 309 | — | 12.1 | 5.4 | 12,312 |

（8 系统行见 F-139，[site/index.html L171-L235](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L171-L235)；三行基线见 F-140，[site/index.html L236-L250](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L236-L250)。）

## 对照与消融

- **textbook edit**：把 V0 的单周期除法器换成 radix-2 迭代版，是多数 agent 的第一手——前六系统 runs 第 1 轮被接受的 **35 个设计中有 34 个改了除法器**；它通过所有门，得分 2,645 held-out iter/s，为 V0 的 8.6x，增益全部来自时钟频率；每个已计分 run 都超过它，系统均值是其 1.3x（GPT-6 Luna）至 2.7x（Opus 5.5）（[site/index.html L280-L285](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L280-L285)，F-143）。
- **random-mutation control**：无模型，每尝试 1 到 3 次随机单行编辑（交换运算符、改常量），3 runs 共 135 次尝试；**0 接受：117 次败 formal、12 次败 cosim、6 次过所有门但未改变设计行为**（[site/index.html L286-L291](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L286-L291)，F-144）。
- **lessons ablation**：GPT-6.1 Sol 在没有 lessons 文件（每次尝试后写给后续轮次的一行笔记）的情况下再跑 6 次；full vs no lessons = **1.02x，95% CI 0.91–1.14，p = 0.68**，不可区分，区间排除了 lessons 带来约 14% 以上增益（[site/index.html L292-L296](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L292-L296)，F-145）。
- **人类参考核**：十个开源 RV32IM 核在同一流程与同一停顿模型下构建；VexRiscv MaxPerf（6,216）落在第一档与第二档之间，其余九个得分低于每个第二档系统（[site/index.html L297-L300](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L297-L300)，F-146）。

## Robustness：排名是否稳

Robustness 段明确其检查只覆盖前六系统的 **36 个 runs**，晚到的 GPT-6.2 runs 不在其中（F-147）。（以下均为作者报告。）

- **布局布线设置**：所有最终设计在六个会改变构建的 Gowin 布局布线设置下重建——系统顺序相同，Opus 5.5 vs GPT-6.1 Sol 在 1.28x–1.33x 之间（每个 p < 0.001），每个设置下 12 对中相同的 9 对分离（[site/index.html L309-L316](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L309-L316)，F-147）。
- **未见程序**：在 15 个 agent 均未见过的 Embench-IoT 程序上，系统顺序、排名区间与三对不可区分对都相同；全部 **740 个 design-program 运行结果正确**（[site/index.html L319-L321](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L319-L321)，F-148）。
- **另一块 FPGA**：每个设计都用 Vivado 为 AMD Artix-7 综合；前四与后二的分界保持，前四内部顺序不保持（Opus 5.5 vs GPT-6.1 Sol：1.03x，p = 0.80）；agent 设计从更快器件获得的增益小于人类核——正文写 Fmax ratio 1.17 vs 1.67，而同页表格末两行给的是 VexRiscv MaxPerf 1.65、VexRiscv NoCache 1.94（原文两处并存）；作者据此说明十五轮针对一个厂商时序报告的调优会把设计拟合到该器件，V2 排名是 **Gowin 契约上的排名**（[site/index.html L324-L329](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L324-L329)，F-149）。
- **Artix-7 对比表**（Held-out iter/s：Gowin GW2A-18 → Artix-7 200T，Fmax ratio）：Opus 5.5 7,024 → 6,724（0.96）；Sonnet 5.5 6,418 → 7,511（1.17）；GPT-6.1 Sol 5,320 → 6,543（1.23）；GPT-6 Astra 5,014 → 6,236（1.24）；GPT-5.5 3,595 → 4,385（1.22）；GPT-6 Luna 3,538 → 4,245（1.20）；VexRiscv MaxPerf 6,216 → 10,246（1.65）；VexRiscv NoCache 4,524 → 8,772（1.94）（[site/index.html L332-L363](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L332-L363)，F-150）。

## 正确性缺口与数据入口

首页 Correctness 段列出前六系统计分中及之后浮现的三处缺口，并声明**均不改变已计分结果**：① 取指地址越界无门，事后补写的有界 formal 检查在 44 个设计上过 36 个，发现 1 个 Opus 5.5 设计复位后 9 周期沿错误预测路径从地址 0 以下取指（结果仍正确），另有 7 个较大设计超时；② vendored 的有符号 DIV/REM formal 规格按 unsigned 计算，使全算术检查对每个正确除法器都失败，真算术依赖 cosim；③ 两个最终设计给 formal 的某块代码版本与综合/仿真不同，formal 换成综合版后两者通过全部 53 项检查（[site/index.html L370-L390](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L370-L390)，F-151）。首页 Data 段给出四个指向 v2 分支的数据入口（预注册/修订/分析、每次 run 产物、逐日研究笔记、`V3.md`），这些链接位于未固定的 v2 分支，不在本轮固定范围（[site/index.html L423-L436](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L423-L436)，F-152）。

## 边界与口径

- 首页所有性能、PPA 与统计数字均为 **HWE Bench 作者报告**；本包为静态走读，未运行任何 EDA、仿真、形式求解或板卡实验。
- 首页明确 V1 榜被保留为归档，其数字来自开源 timer，与 V2 不可比；V1/V2 数字分章呈现（见 [15-v2-holdout](/concepts/15-v2-holdout.md)）。
- `site/index.html` 是在 v2 分支生成后静态拷入 main 的 HTML；v2 分支未固定、不在本轮范围（详见 [site-v2-results-source](/references/site-v2-results-source.md)）。
- amendment 17 检验在 Fable 5.2 的 runs 完成前为 provisional；截至固定提交 d6618a5 首页仍标注 Fable 5.2 正在运行（F-135、F-142）。

## 相关概念

- [V2 演进：6×6 几何均值、holdout 主榜与三门正确性缺口](/concepts/15-v2-holdout.md)
- [V1 排行榜：16 模型、失败模式谱与两个对照的崩溃](/concepts/14-v1-leaderboard.md)
- [自治 harness 可靠性工程：故障方向、误删事故与遥测重建](/concepts/16-harness-reliability.md)
- [V1 基准方法学：预注册 15×3、成本门限与参照核政策](/concepts/13-v1-bench-methodology.md)
- [HWE Bench 站点 V2 结果首页信源与拓扑（本轮增量）](/references/site-v2-results-source.md)
