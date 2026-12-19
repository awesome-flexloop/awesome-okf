---
okf_version: "0.2"
type: Reference
title: "HWE Bench 站点 V2 结果首页：G0 信源固定、路径映射与计数台账（d6618a5）"
description: "固定提交 d6618a5 的 G0 信源记录：提交元数据、13 个变更文件、V1 迁 site/v1/ 与重定向映射、build_v2 静态首页边界、首页数据口径与 D 系列计数"
tags: [HWE Bench, auto-arch-tournament, 信源固定, 站点迁移, V2, 计数台账, D系列]
generated:
  by: "source-code-to-okf-wiki/E"
  at: "2026-12-19T12:00:00+08:00"
verified:
  by: "process:source-code-to-okf-wiki-v"
  at: "2026-12-19T22:20:00+08:00"
status: draft
stale_after: 2027-06-30
sources:
  - id: hwe-pinned-tree-delta
    resource: "https://github.com/FeSens/auto-arch-tournament/tree/d6618a57682b8ffba4f65d49fc922ae80e0c2a79"
    title: "HWE Bench 固定提交 d6618a5 仓库树"
  - id: hwe-site-index-pinned
    resource: "https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html"
    title: "V2 结果首页 site/index.html，固定提交 d6618a5"
---

## 1. G0 固定记录

| 项 | 值 |
|---|---|
| 仓库 / 站点 | [FeSens/auto-arch-tournament](https://github.com/FeSens/auto-arch-tournament)（HWE Bench，hwebench.com） |
| 固定提交 | `d6618a57682b8ffba4f65d49fc922ae80e0c2a79` |
| 提交时间 | 2026-11-24 13:15:55 +0100 |
| 父提交 | `4a137bb1378834ca3664a1c971684777eb5f364a`（上一轮固定提交） |
| 区间提交数 | `git rev-list --count 4a137bb..d6618a5` = 1（本轮增量为单个提交） |
| 变更规模 | 13 files changed, 3086 insertions(+), 2933 deletions(-)（`git show --stat d6618a5`） |
| 工作树状态 | clean（`git status --short` 无输出） |
| pinned 链接形式 | 基址 `https://github.com/FeSens/auto-arch-tournament/` + `blob` 或 `tree` + `/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/<path>`，行段附 `#L<a>-L<b>` |

提交信息全文：

```text
site: V2 results become the home page (site/index.html, generated on the v2 branch) with GPT-6.2 Astra and GPT-6.2 Sol (8 systems, 48 runs; amendment 17 tests provisional until Fable 5.2 finishes); V1 pages move to site/v1/; v2.html and the old V1 addresses redirect; chart colors c7/c8
```

本轮为静态走读：只读本地镜像的该固定提交，未运行任何构建脚本、EDA、仿真或板卡实验；站点首页数字均为作者报告。

## 2. 范围边界：v2 分支未固定、不在本轮范围

站点 README 说明首页在 `v2` 分支用 `python -m tools.site.build_v2 --out site` 生成后静态拷入（[site/README.md L30-L36](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L30-L36)）。本轮只固定 main 上的 d6618a5 及其已提交的静态快照 `site/index.html`；`origin/v2` 分支相对 4a137bb 另有 **545 个提交**（`git rev-list --count 4a137bb..origin/v2` = 545），最新为 `a220c53`（2026-11-27，提交主题为 `data: Fable 5.2 partial archive ...`），分支内包含 V2 运行数据与 `tools/site/build_v2.py`（main 的 `tools/site/` 在 d6618a5 只有 8 个 `.py`，不含 `build_v2.py`，见 D06）。**`origin/v2` 未固定、不在本轮范围**，本包不对其内容做取证或引用；首页 Data 段给出的四个入口也指向该分支（[site/index.html L423-L436](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L423-L436)，F-152）。本包只按 d6618a5 首页静态文本记录「Fable 5.2（Claude Code）正在运行」「amendment 17 检验为 provisional」。

## 3. 13 个变更文件清单（`git show --numstat d6618a5`）

| # | 文件 | + | − | 角色 |
|---|---|---|---|---|
| 1 | `site/README.md` | 25 | 12 | 新布局与构建说明（V2 静态首页、V1 归档、重定向、CI 边界） |
| 2 | `site/css/tokens.css` | 2 | 0 | 新增 `--c7`（muted teal #2F7C82）与 `--c8`（muted rose #9C5B7E），见 L27-L28 |
| 3 | `site/data.html` | 4 | 489 | 旧 V1 data 页 → 12 行重定向到 `v1/data.html` |
| 4 | `site/index.html` | 356 | 528 | 旧 V1 leaderboard → 481 行 V2 结果首页（静态，含 48 个 run 点与 final designs 表） |
| 5 | `site/methodology.html` | 4 | 177 | 旧 V1 methodology 页 → 12 行重定向到 `v1/methodology.html` |
| 6 | `site/models.html` | 4 | 1276 | 旧 V1 models 页 → 12 行重定向到 `v1/models.html` |
| 7 | `site/v1/data.html` | 497 | 0 | 新增 V1 data 归档页 |
| 8 | `site/v1/index.html` | 653 | 0 | 新增 V1 leaderboard 归档页（含 V2 三档提示栏） |
| 9 | `site/v1/methodology.html` | 185 | 0 | 新增 V1 methodology 归档页 |
| 10 | `site/v1/models.html` | 1284 | 0 | 新增 V1 models 归档页 |
| 11 | `site/v2.html` | 4 | 425 | 旧 V2 results 页 → 12 行重定向到 `./` |
| 12 | `tools/site/build.py` | 62 | 24 | 布局注释、导航、V2 提示框、重定向生成、主流程写 `v1/` |
| 13 | `tools/site/watch_publish.py` | 6 | 2 | `SITE_OUTPUTS` 从旧清单改为 8 个新产物 |

表内文件、增删行数与 `git show --numstat --format="" d6618a5` 逐项核对一致；合计 13 个文件、+3086 / −2933。重定向页与 `site/v1` 四页的行数见 D05。`site/css/tokens.css` 的新增两行可见固定提交 [tokens.css L27-L28](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/css/tokens.css#L27-L28)。

## 4. 新旧路径映射

| 地址（d6618a5） | 4a137bb 时 | d6618a5 时 | 行数 |
|---|---|---|---|
| `site/index.html` | V1 leaderboard | V2 结果首页（由 v2 分支生成后静态拷入） | 481 |
| `site/v2.html` | V2 results 页（旧 V2 地址） | 重定向到 `./` | 12 |
| `site/methodology.html` | V1 methodology | 重定向到 `v1/methodology.html` | 12 |
| `site/models.html` | V1 models | 重定向到 `v1/models.html` | 12 |
| `site/data.html` | V1 data | 重定向到 `v1/data.html` | 12 |
| `site/v1/index.html` | — | 新增 V1 leaderboard 归档 | 653 |
| `site/v1/methodology.html` | — | 新增 V1 methodology 归档 | 185 |
| `site/v1/models.html` | — | 新增 V1 models 归档 | 1284 |
| `site/v1/data.html` | — | 新增 V1 data 归档 | 497 |

位置变化对应两套同源规则：

- **重定向**：`tools/site/build.py` 的 `REDIRECTS` 固定为 `v2.html → "./"`、`methodology.html → "v1/methodology.html"`、`models.html → "v1/models.html"`、`data.html → "v1/data.html"`；`redirect_page()` 生成带 `<link rel="canonical">` 与 `<meta http-equiv="refresh" content="0; url=...">` 的 12 行静态页（[tools/site/build.py L1615-L1632](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L1615-L1632)，F-131）；`main()` 先把四页写到 `args.out/v1/`，再在 `args.out` 根写四个重定向（[L1648-L1658](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L1648-L1658)，F-132）。实际 `site/v2.html` 与三个旧 V1 地址均为 12 行的重定向页（[site/v2.html L1-L12](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/v2.html#L1-L12)）。
- **导航层级**：`V1_PAGES` 定义四个 V1 页；`head()` 以 `current == "v2"` 区分首页，`root` 首页为空串、其余为 `"../"`；首页导航只含 V2 results 与 V1 archive，V1 页导航含 `../index.html`（V2 results）与四个 V1 页（[tools/site/build.py L410-L425](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L410-L425)，F-130）。实际页面可见于首页 [site/index.html L15-L25](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L15-L25) 与 V1 归档 [site/v1/index.html L15-L28](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/v1/index.html#L15-L28)；V1 榜单顶部另有 `This leaderboard is V1. See V2.` 提示栏（[site/v1/index.html L49-L59](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/v1/index.html#L49-L59)）。

## 5. 构建方式变化

| 环节 | 4a137bb 时 | d6618a5 时 | 证据 |
|---|---|---|---|
| 首页 `site/index.html` | `tools.site.build` 从 `bench/results.jsonl` 渲染 V1 首页 | 在 v2 分支用 `python -m tools.site.build_v2 --out site` 生成，静态拷入 main | [site/README.md L30-L36](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L30-L36)、[build.py L11-L15](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L11-L15)（F-128、F-129） |
| V1 页与重定向 | `tools.site.build` 写 `site/` 四页 | `tools.site.build` 写 `site/v1/*.html` 与 4 个重定向 | [site/README.md L38-L43](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L38-L43)、[build.py L1648-L1658](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L1648-L1658)（F-128、F-132） |
| CI 部署 | 重跑 `tools.site.build` 并部署 | 仍只重跑 `tools.site.build`，**从不触碰 `site/index.html`** | [site/README.md L50-L52](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L50-L52)（F-128） |
| 发布 watcher | 输出清单含 `site/index.html` | `SITE_OUTPUTS` 为 8 项：`site/v1` 四页 + `site/v2.html` + `site/{models,methodology,data}.html`，不含 `site/index.html` | [watch_publish.py L24-L33](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/watch_publish.py#L24-L33)（F-133） |
| 版本标识 | `v2 · 2026-10` | `SITE_VERSION = "v2 · 2026-11"` | [build.py L64-L65](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L64-L65) |
| `SCHEDULED_MODELS` | 登记下一个 field 的待完成模型 | **未变**：区间 diff 未触碰 `build.py L71-L100`；仍只影响 V1 leaderboard/models 页的 scheduled 表，静态 V2 首页不读取它 | [build.py L71-L100](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/tools/site/build.py#L71-L100)、[site/README.md L45-L48](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/README.md#L45-L48) |

`tools/site/build_v2.py` 不在 main 的 d6618a5 树中（`tools/site/` 仅 8 个 `.py`，见 D06）；它是 README 与 `build.py` 注释所指的 v2 分支生成器，本轮未读取。

## 6. V2 首页数据口径

- **规模**：8 个 agent 系统 × 每系统 6 runs = **48 次已计分运行**，每 run 15 轮 × 3 尝试；首页眉题与导语见 [site/index.html L28-L37](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L28-L37)（F-134、F-135）。
- **Harness 版本**：前六个系统使用 harness 2.8.2（前六系统即 Opus 5.5、Sonnet 5.5、GPT-6.1 Sol、GPT-6 Astra、GPT-5.5、GPT-6 Luna）；GPT-6.2 Astra 与 GPT-6.2 Sol 使用 harness 2.8.4，表 caption 声明「same agent setup, scoring and gates」（[site/index.html L163-L170](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L163-L170)，F-138）。
- **图表与表格**：每 run 图有 48 个 `class="point"` 点，Held-out score = Gowin GW2A-18 最大时钟频率 × 五个隐藏程序每周期指令数几何均值（[site/index.html L149-L155](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L149-L155)，F-137）；final designs 表 L171-L250 共 11 行 = 8 个系统行 + 3 个基线行（VexRiscv MaxPerf 6,216、textbook edit 2,645、V0 309），列为 6 runs 几何均值 / 95% bootstrap rank interval / CoreMark / Fmax 中位数 / LUT4 中位数（F-139、F-140）。
- **统计与 provisional 标记**：预注册检验 Opus 5.5 vs GPT-6.1 Sol 1.32x，95% CI 1.18–1.47，p=0.0005；前六系统 12 个附加对 Holm 校正后 9 对分离（[site/index.html L255-L262](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L255-L262)，F-141）。amendment 17 检验族（GPT-6.2 Astra/Sol）13 对中 8 对分离；Opus 5.5 vs GPT-6.2 Astra 1.01x [0.90, 1.13]；**在 Fable 5.2 的 runs 完成前为 provisional**（[site/index.html L263-L272](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L263-L272)，F-142）。
- **Robustness 覆盖范围**：只覆盖前六系统的 36 个 runs，GPT-6.2 晚到 runs 不在其中（[site/index.html L309-L316](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L309-L316)，F-147）；Artix-7 对比表含 6 agent 系统 + 2 个人类参考核，共 8 行（[site/index.html L332-L363](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L332-L363)，F-150）。
- **准入边界**：首页 Correctness 段声明三处缺口均不改变已计分结果（[site/index.html L370-L390](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L370-L390)，F-151）；全页性能/PPA/统计数字为作者报告口径。

## 7. 计数台账（D 系列，承接既有 C01-C20）

> 全部用 git 与脚本机械计数，非人工目测；既有 C01-C20 见 [source-code-map.md](/references/source-code-map.md)。

| 编号 | 计数 | 口径与取证 |
|---|---|---|
| D01 | `site/index.html` = 481 行 | Python `splitlines()` 对工作区文件计数 |
| D02 | `git show --stat d6618a5` = 13 files changed, 3086 insertions(+), 2933 deletions(-) | `git show --stat`；`--numstat` 逐文件核对十三行合计一致 |
| D03 | `4a137bb..d6618a5` = 1 个提交；`4a137bb..origin/v2` = 545 个提交（**不在本轮范围**） | `git rev-list --count`；`origin/v2` 最新 `a220c53`（2026-11-27），未固定不纳入 |
| D04 | 每 run 图 = 48 个 `class="point"` 点（与首页「48 scored runs」一致）；final designs 表 L171-L250 = 11 行（8 系统 + 3 基线） | PowerShell `Select-String` 计数 `class="point"` 与区间内 `<tr[ >]` |
| D05 | 4 个重定向页各 12 行；`site/v1/` 四页 = 653 / 185 / 1284 / 497 行 | 逐文件 `Get-Content` 行数 |
| D06 | `tools/site/` = 8 个 `.py`（无 `build_v2.py`）；`site/` 下 HTML = 9 个（`index.html` + 4 个重定向 + `v1/` 四页） | `git ls-tree -r --name-only d6618a5 tools/site`、`site` 树 `grep '\.html$'` |
| D07 | 首页 Data 段 = 4 个指向 v2 分支的入口链接 | [site/index.html L428-L434](https://github.com/FeSens/auto-arch-tournament/blob/d6618a57682b8ffba4f65d49fc922ae80e0c2a79/site/index.html#L428-L434)，F-152 |

计数命令（在固定提交 d6618a5 的仓库根执行）：

```sh
#D01
python -c "print(len(open('site/index.html', encoding='utf-8').read().splitlines()))"
#D02
git show --stat --format="" d6618a5
git show --name-only --format="" d6618a5 | wc -l
#D03
git rev-list --count 4a137bb..d6618a5
git rev-list --count 4a137bb..origin/v2
#D04
grep -c 'class="point"' site/index.html
sed -n '171,250p' site/index.html | grep -c '<tr'
#D05
wc -l site/v2.html site/methodology.html site/models.html site/data.html
wc -l site/v1/index.html site/v1/methodology.html site/v1/models.html site/v1/data.html
#D06
git ls-tree -r --name-only d6618a5 tools/site | wc -l
git ls-tree -r --name-only d6618a5 site | grep -c '\.html$'
```

<!-- count: D01=481 lines of site/index.html; D02=13 files changed (+3086/-2933) from git show --stat d6618a5; D03=1 commit in 4a137bb..d6618a5 and 545 in 4a137bb..origin/v2 (out of scope); D04=48 class="point" circles and 11 <tr> rows in L171-L250; D05=12/12/12/12 redirect lines and 653/185/1284/497 v1 lines; D06=8 tools/site/*.py and 9 site HTML files; D07=4 v2-branch links at L428-L434 -->

## 8. 相关文档

- [HWE Bench 增量事实登记表 F-127~F-152](/references/facts-delta.md)
- [V2 结果首页：8 系统 48 runs、amendment 17 与站点迁移](/concepts/17-v2-results-and-amendment17.md)
- [HWE Bench 源码地图与信源固定（4a137bb）](/references/source-code-map.md)
- [V2 演进：6×6 几何均值、holdout 主榜与三门正确性缺口](/concepts/15-v2-holdout.md)
