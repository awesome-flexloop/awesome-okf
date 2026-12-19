---
okf_version: "0.2"
type: Reference
title: "HWE Bench 增量事实登记表 F-127~F-152（d6618a5）"
description: "对固定提交 d6618a5 的 26 条增量事实：V2 结果首页（8 系统 48 次运行）、三档分层、预注册检验、amendment 17 的 GPT-6.2 两系统、baselines 与 robustness"
tags: [HWE Bench, 事实登记, F-xxx, V2, amendment17, GPT-6.2, holdout]
generated:
  by: "source-code-to-okf-wiki/E"
  at: "2026-12-19T12:00:00+08:00"
verified:
  by: "process:source-code-to-okf-wiki-v"
  at: "2026-12-19T22:20:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: hwe-site-v2-source
    resource: /references/site-v2-results-source.md
    title: "HWE Bench V2 结果首页信源固定（d6618a5）"
  - id: hwe-pinned-tree-delta
    resource: "https://github.com/FeSens/auto-arch-tournament/tree/d6618a57682b8ffba4f65d49fc922ae80e0c2a79"
    title: "auto-arch-tournament 固定提交 d6618a5"
---

# HWE Bench 增量事实登记表 F-127~F-152

- 本表是本轮新增事实，接续 [F-001~F-126](facts.md)（上一轮固定提交 `4a137bb`）；编号不重排、不改写既有事实。
- 本轮的增量只有一个上游提交（`4a137bb..d6618a5`）：V2 结果页成为首页、V1 页迁入 `site/v1/`、GPT-6.2 Astra 与 GPT-6.2 Sol 入榜。`origin/v2` 分支另有 545 个提交（含 Fable 5.2 数据归档），未固定、不在本轮范围。
- 全部事实对固定提交 `d6618a57682b8ffba4f65d49fc922ae80e0c2a79` 静态取证，数字均标注「作者报告」；链接为 pinned 行段；取证时间 2026-12-19。
- 节末尾的 HTML 注释记录数量事实的计数方法，便于复核。

## HWE. V2 结果首页与 amendment 17（F-127~F-152）

| F | 事实 | 锚点 |
|---|---|---|
| F-127 | 站点新布局：`site/index.html` 为 V2 结果页首页；V1 归档移到 `site/v1/` 的 index/methodology/models/data 四页；`v2.html` 重定向到首页；旧 V1 地址 `methodology.html`/`models.html`/`data.html` 重定向到 `v1/` 对应页；页面除图表 tooltip 外无 JavaScript | [site/README.md L5-L26](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L5-L26) |
| F-128 | 构建分工：首页在 `v2` 分支用 `python -m tools.site.build_v2 --out site` 生成后作为静态 HTML 拷入；V1 页与重定向由 `tools.site.build` 从 `bench/results.jsonl` 及各 V1 rep 的 `log.jsonl`/`summary.json` 生成；GitHub Action 只重跑 `tools.site.build` 并部署，从不触碰 `site/index.html` | [site/README.md L28-L52](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L28-L52) |
| F-129 | `tools/site/build.py` Layout 注释（2026-11）：首页 `site/index.html` 是 V2 结果页，由 v2 分支的 `tools/site/build_v2.py` 生成并以静态 HTML 提交；本构建器把 V1 页渲染到 `site/v1/`，并在旧位置写 redirect stub（`methodology.html`、`models.html`、`data.html`）以及 `v2.html`（重定向到首页） | [tools/site/build.py L11-L15](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L11-L15) |
| F-130 | `tools/site/build.py` 的 `V1_PAGES` 为 `index.html`/`methodology.html`/`models.html`/`data.html` 四页；`head()` 以 `current == "v2"` 表示首页（`root=""`），其余页面在 `site/v1/` 下一层（`root="../"`）；首页导航含 V2 results 与 v1/index.html（V1 archive），V1 页导航含 `../index.html`（V2 results）与四个 V1 页 | [tools/site/build.py L410-L425](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L410-L425) |
| F-131 | `tools/site/build.py` 的 `REDIRECTS` 映射为 `v2.html`→`./`、`methodology.html`→`v1/methodology.html`、`models.html`→`v1/models.html`、`data.html`→`v1/data.html`；`redirect_page()` 生成包含 `<link rel="canonical">`、`<meta http-equiv="refresh" content="0; url=...">` 与 `This page moved` 链接的 12 行静态 HTML | [tools/site/build.py L1615-L1632](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L1615-L1632) |
| F-132 | `tools/site/build.py` 的 `main()` 在 `args.out/v1` 下写出 index/methodology/models/data 四页，随后按 `REDIRECTS` 向 `args.out` 根写出 4 个重定向页 | [tools/site/build.py L1648-L1658](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L1648-L1658) |
| F-133 | `tools/site/watch_publish.py` 的 `SITE_OUTPUTS` 列出 8 个构建产物：`site/v1/{index,models,methodology,data}.html`、`site/v2.html`、`site/{models,methodology,data}.html`，注释说明这些是 build.py 的输出（V1 页与旧地址重定向） | [tools/site/watch_publish.py L24-L33](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/watch_publish.py#L24-L33) |
| F-134 | V2 首页 hero 眉题：`V2 · October to November 2026 · eight agent systems · 48 scored runs`；页面标题 `V2 results` | [site/index.html L28-L29](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L28-L29) |
| F-135 | V2 首页 hero 导语：V2 因 V1 的开源 timer 被发现在整类电路路径上漏计而重建记分；每个设计改由 FPGA 厂商自带工具计时、内存停顿出现在被计时电路中、在 agent 永远看不到的五个隐藏程序上排名；八个 agent 系统（模型运行在其厂商命令行 agent 中）各从同一个起始核跑 6 次，每 run 15 轮 × 3 尝试；Fable 5.2（Claude Code）正在运行中 | [site/index.html L30-L37](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L30-L37) |
| F-136 | V2 首页 Result：三档分层——第一档 Opus 5.5、GPT-6.2 Astra、GPT-6.2 Sol、Sonnet 5.5，第二档 GPT-6.1 Sol、GPT-6 Astra，第三档 GPT-5.5、GPT-6 Luna；预注册检验 Opus 5.5 vs GPT-6.1 Sol：1.32x，95% CI 1.18–1.47，p = 0.0005 | [site/index.html L38-L43](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L38-L43) |
| F-137 | 每 run 图 figcaption：每个已计分 run 一个点（每系统 6 个），竖条为系统几何均值；Held-out score = 最大时钟频率（Gowin EDA，GW2A-18）× 五个 agent 未见过的基准程序的每周期指令数几何均值；虚线参照为 VexRiscv MaxPerf（十个人类设计参考核中最佳，同一流程）、textbook edit（V0 加迭代除法器）与 V0 起始核 | [site/index.html L149-L155](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L149-L155) |
| F-138 | Final designs 表 caption：6 runs 几何均值；Fmax 与 LUT4 为中位数；Rank interval 为 95% bootstrap；空白单元格表示不适用；前六系统使用 harness 2.8.2，GPT-6.2 Astra 与 GPT-6.2 Sol 使用 harness 2.8.4（相同 agent 设置、计分与门） | [site/index.html L163-L170](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L163-L170) |
| F-139 | Final designs 表 8 系统行（Held-out iter/s \| Rank interval \| CoreMark iter/s \| Fmax MHz \| LUT4）：Opus 5.5 (Claude Code) 7,024 \| 1–4 \| 280 \| 107.8 \| 3,161；GPT-6.2 Astra (Codex CLI) 6,953 \| 1–3 \| 290 \| 89.1 \| 4,876；GPT-6.2 Sol (Codex CLI) 6,691 \| 1–4 \| 276 \| 94.2 \| 6,093；Sonnet 5.5 (Claude Code) 6,418 \| 2–4 \| 259 \| 103.8 \| 4,232；GPT-6.1 Sol (Codex CLI) 5,320 \| 5–6 \| 215 \| 90.7 \| 4,716；GPT-6 Astra (Codex CLI) 5,014 \| 5–6 \| 201 \| 83.6 \| 5,546；GPT-5.5 (Codex CLI) 3,595 \| 7–8 \| 143 \| 63.9 \| 2,948；GPT-6 Luna (Codex CLI) 3,538 \| 7–8 \| 137 \| 64.6 \| 2,934 | [site/index.html L171-L235](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L171-L235) |
| F-140 | Final designs 表三行基线：VexRiscv MaxPerf（human，十个参考核中最佳）6,216 iter/s、87.8 MHz；textbook edit（V0 + 迭代除法器）2,645 iter/s、103.7 CoreMark、46.6 MHz、2,541 LUT4；V0（每 run 起点）309 iter/s、12.1 CoreMark、5.4 MHz、12,312 LUT4 | [site/index.html L236-L250](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L236-L250) |
| F-141 | 首页正文预注册段：Opus 5.5 vs GPT-6.1 Sol ratio 1.320 [1.183, 1.473], p = 0.0005；前六系统的 12 个附加对经 Holm 校正后 9 对分离，不分离的 3 对是各层内部对（Opus 5.5 vs Sonnet 5.5、GPT-6.1 Sol vs GPT-6 Astra、GPT-5.5 vs GPT-6 Luna）；每系统 6 runs 能分辨约 20% 的差距，分辨不了层内 6–10% 的差距 | [site/index.html L255-L262](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L255-L262) |
| F-142 | Amendment 17 段：GPT-6.2 Astra 与 GPT-6.2 Sol（Codex CLI 0.170.0）在 11 月运行，比其余系统晚 46 天，属独立检验族 amendment 17（Holm 校正；在 Fable 5.2 的 runs 完成前为 provisional）；其 13 对中 8 对分离：每个 GPT-6.2 系统排在 GPT-6.1 Sol 与 GPT-6 Astra 之上（1.26x–1.39x），也排在 GPT-5.5 与 GPT-6 Luna 之上（1.86x–1.97x）；两者均不与 Opus 5.5、Sonnet 5.5 或彼此分离：Opus 5.5 vs GPT-6.2 Astra 为 1.01x [0.90, 1.13]；与更早系统的比较同时跨越时间差与更新的 Codex CLI | [site/index.html L263-L272](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L263-L272) |
| F-143 | 首页 textbook edit 对照段：把 V0 的单周期除法器换成 radix-2 迭代版，是多数 agent 的第一手——前六系统 runs 第 1 轮被接受的 35 个设计中有 34 个改了除法器；它通过所有门，得分 2,645 held-out iter/s，为 V0 的 8.6x，增益全部来自时钟频率；每个已计分 run 都超过它；系统均值是其 1.3x（GPT-6 Luna）至 2.7x（Opus 5.5） | [site/index.html L280-L285](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L280-L285) |
| F-144 | 首页 random-mutation 对照段：无模型，每尝试 1 到 3 次随机单行编辑（交换运算符、改常量），3 runs 共 135 次尝试；0 接受：117 次败于 formal 验证、12 次败于与指令集模拟器的协同仿真、6 次过所有门但未改变设计行为；门不向盲改发放改进 | [site/index.html L286-L291](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L286-L291) |
| F-145 | 首页 lessons ablation 段：GPT-6.1 Sol 在没有 lessons 文件（agent 每次尝试后为后续轮次写的一行笔记）的情况下再跑 6 次；full vs no lessons = 1.02x，95% CI 0.91–1.14，p = 0.68；不可区分，区间排除了 lessons 带来约 14% 以上增益 | [site/index.html L292-L296](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L292-L296) |
| F-146 | 首页人类参考核段：十个开源 RV32IM 核在同一流程与同一停顿模型下构建；VexRiscv MaxPerf（6,216）落在第一档与第二档之间；其余九个得分低于每个第二档系统 | [site/index.html L297-L300](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L297-L300) |
| F-147 | 首页 Robustness 范围与布局布线设置：检查覆盖前六系统的 36 个 runs，晚到的 GPT-6.2 runs 不在其中；所有最终设计在六个会改变构建的 Gowin 布局布线设置下重建：系统顺序相同，Opus 5.5 vs GPT-6.1 Sol 在 1.28x–1.33x 之间（每个 p < 0.001），每个设置下 12 对中相同的 9 对分离 | [site/index.html L309-L316](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L309-L316) |
| F-148 | 首页 Robustness 未见程序：在 15 个 agent 均未见过的 Embench-IoT 程序上，系统顺序、排名区间与三对不可区分对均相同；全部 740 个 design-program 运行结果正确 | [site/index.html L319-L321](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L319-L321) |
| F-149 | 首页 Robustness 另一 FPGA（正文）：每个设计都用 Vivado 为 AMD Artix-7 综合；前四与后二的分界保持，前四内部顺序不保持（Opus 5.5 vs GPT-6.1 Sol：1.03x，p = 0.80）；agent 设计从更快器件获得的增益小于人类核（正文写 Fmax ratio 1.17 vs 1.67），作者据此提出十五轮针对一个厂商时序报告的调优会把设计拟合到该器件，V2 排名是 Gowin 契约上的排名 | [site/index.html L324-L329](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L324-L329) |
| F-150 | 首页 Artix-7 对比表（Held-out iter/s：Gowin GW2A-18 → Artix-7 200T，Fmax ratio）：Opus 5.5 7,024 → 6,724 (0.96)；Sonnet 5.5 6,418 → 7,511 (1.17)；GPT-6.1 Sol 5,320 → 6,543 (1.23)；GPT-6 Astra 5,014 → 6,236 (1.24)；GPT-5.5 3,595 → 4,385 (1.22)；GPT-6 Luna 3,538 → 4,245 (1.20)；VexRiscv MaxPerf 6,216 → 10,246 (1.65)；VexRiscv NoCache 4,524 → 8,772 (1.94) | [site/index.html L332-L363](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L332-L363) |
| F-151 | 首页 Correctness 段：前六系统计分中及之后浮现三处正确性检查缺口，均不改变已计分结果；① 无门证明取指地址留在内存内，事后补写的有界 formal 检查（任意 64 字程序且自身分支留在范围内、任意内存停顿、复位后 20 周期）在 44 个设计中过 36 个，发现 1 个 Opus 5.5 设计在复位后 9 周期沿错误预测路径从地址 0 以下取指（结果仍正确），另有 7 个较大设计超时未出反例；② 每轮 formal 门用替身公式替换乘除结果、由 cosim 检查算术，而 vendored 的有符号 DIV/REM formal 规格计算 unsigned 结果，使全算术检查对每个正确除法器都失败；③ 两个最终设计给 formal 的某块代码版本与综合/仿真不同，formal 换成综合版后两者通过全部 53 项检查 | [site/index.html L370-L390](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L370-L390) |
| F-152 | 首页 Data 段：四个 v2 分支链接——预注册/修订/分析（research/runs/EXP-2026-09-28-v2-main）、每次 run（bench/v2：最终 RTL、逐次尝试日志、lessons 文件、完整 agent 转录、git 历史）、逐日研究笔记 research/v2/NOTES.md、以及 What V2 does not fix（research/v2/V3.md） | [site/index.html L423-L436](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L423-L436) |

<!-- count: python -c "print(len(open('site/index.html', encoding='utf-8').read().splitlines()))" -> 481; grep -c 'class="point"' site/index.html -> 48; sed -n '171,250p' site/index.html | grep -c '<tr' -> 11 (8 system rows + 3 baseline rows); git show --stat --format="" d6618a5 -> 13 files changed, +3086/-2933; git rev-list --count 4a137bb..d6618a5 -> 1; git rev-list --count 4a137bb..origin/v2 -> 545 (out of scope); wc -l on 4 redirects -> 12 each; wc -l on site/v1/* -> 653/185/1284/497; git ls-tree -r --name-only d6618a5 tools/site | wc -l -> 8 (no build_v2.py); site HTML files -> 9 -->

