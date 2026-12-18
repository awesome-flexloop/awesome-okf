---
type: Log
title: 《大营销管控》知识包更新日志
description: 陈军《大营销管控（第2版）》知识包（公开信源版）的创建记录、七概念执行链路、质量门核验结果、待核清单与后续计划。
tags: [log, 大营销管控, 质量门, 更新日志]
version: "1.0.0"
okf_version: "0.2"
generated:
  by: "seven-concepts-cmd/okf-reading"
  at: "2026-12-19T15:00:00+08:00"
status: flagged
stale_after: "2027-12-19"
sources:
  - id: facts
    resource: /facts.md
    title: 事实清单
---

# 更新日志（Log）

## 2026-12-19 · v1.0.0 创建

### 任务

用户指令：`Use Skill: seven-concepts-cmd 全面调研+学习陈军的《《大营销管控》，生成 okf wiki 教程到 d:\spaces\SpecWeave\projects\awesome-okf-xs\doc\bundles`

### 执行链路（七概念）

| 阶段 | 做了什么 | 产物 |
|---|---|---|
| **R 事实采集** | 检索并登记 1 个出版社页、3 个书店页（含第2版第1版）、6 篇行动教育官网署名书摘（S6–S11）、1 篇企业培训报道、1 篇企业官网新闻、1 篇央广网报道、1 条书目百科、1 条豆瓣记录；共 60 条编号事实（F-001–F-060），记录两版差异、完整目录、再版序、书摘与口径冲突 | [facts.md](facts.md)、[references/02-source-ledger.md](references/02-source-ledger.md) |
| **A 原子化结构** | 按 OKF v0.2 三层组织：concepts 10 篇（总框架 + 八章逐章）、examples 5 篇（案例/工作坊/星级样例/阅读路径）、references 4 篇（书志/信源/外部理论），加根文件 5 篇，共 24 个 Markdown | bundle 目录 |
| **I 洞察** | 提炼 5 条四元组洞察：七模块是一条链、瓶颈在一号位境界、破局点是客户结构、过程管理先于结果、精机制与深绑定双保险 | [insights.md](insights.md) |
| **E 模式萃取** | 抽取 4 个可迁移模式：同心圆七模块闭环、超级客户俯冲战略、4×5×三查×五星过程管控、深绑定项目制经营 | [patterns.md](patterns.md) |
| **V 对抗审查** | 见下方「边界与自审」 | 本文件 |
| **C 原子化登记** | 更新 `marketing/sheke/bundles` 总索引、`README.md`、`doc/index.md`、`bundles-knowledge-system.md` 规模数字 793→794、marketing 6→7、sheke 102→103 | 索引五面对账通过 |

### 边界与自审（V）

| 风险 | 处理 |
|---|---|
| 未获取第2版正文，容易把书摘/推断冒充原书 | 全包设 `status: flagged`；首页与每篇概念页标注「目录事实 / 再版序与署名书摘 / 企业报道 / 本包推断与待核」；facts.md 分 7 节注明层级；references/02 建 U-01–U-10 待核清单 |
| 第1版与第2版模型被混用 | 单列 [书志与两版目录](references/01-book-metadata.md) 与 F-006–F-010、F-015–F-021 对照；章内引用均标版本 |
| 二八递推、辅导规模数字被当独立统计 | F-050、F-022、F-011、F-012 标书摘/再版序口径；U-09 明确无独立交叉验证 |
| 培训报道被当效果证明 | 示例 01 首部声明「企业报道口径、非独立效果验证」；未引用任何未证实业绩数字 |
| 「4×5」被臆造为五个格子/四个层级 | 只按福庆报道五问展开，明确「4」的含义 U-06 待核 |
| 目录标题被补写成原书细则 | 三定三看三做一结合、8 条原则、5 种能力、五星实操、深绑定各节表、三级增长动力、三军三节、考核周期全部标待核，不补写条目 |
| 今世缘八环节与书中七模块混淆 | F-059 与 F-060 对比，示例 01 明确「培训口径」；不把多出的「高价值」写进书中目录 |
| 与既有 bundle 重复 | 检索 bundles 无「大营销管控」专包；与 [《渠道战略》](../qudao-zhanlue-reading/index.md) 互为「总纲 ↔ 渠道专题」，在首页与阅读路径中说明边界 |

### 质量门记录

| 门禁 | 命令 | 结果 |
|---|---|---|
| 总索引五面对账 | `python scripts/check-bundles-index.py` | ✅ 通过：9 域 / 65 组 / 794 束，frontmatter、计数行、节标题、分组表、toctree 五面一致 |
| toctree 导航 | `python scripts/check-toctrees.py doc/bundles/sheke/marketing/dayingxiao-guankong-reading` | ✅ 通过：全部 `index.md` 引用有效，所有内容文档可达 |
| 库规模基线 | `python scripts/check-asset-baseline.py` | ✅ 通过：`total_bundles=794`，行尾归一残差 +0，`.spec/` 泄漏守卫通过（24 个未跟踪新增 md 已排除） |
| UTF-8 检查 | `python scripts/check-utf8.py doc/bundles/sheke/marketing/dayingxiao-guankong-reading` | ✅ 通过：24 个文件均为有效 UTF-8 |
| 链接检查 | `python ../../.agents/scripts/docs-metadata/check-links.py --path doc/bundles/sheke/marketing/dayingxiao-guankong-reading` | ✅ 通过：24 文件 / 107 条本地引用全部存在（修复 18 处跨包与跨层相对路径后复跑通过） |
| 章节锚点 | `python scripts/check-section-anchors.py doc/bundles/sheke/marketing/dayingxiao-guankong-reading` | ✅ 通过：扫描文件 24，全部章节锚点可解析 |
| YAML frontmatter 解析 | 24 个 Markdown 全量解析 | ✅ 通过：`files 24 bad 0` |

### 待核清单（摘要）

- U-01 三定三看三做一结合细则；U-02 8 条原则；U-03 销售督导体系；U-04 5 种能力与五星评定实操指南；U-05 第8章各节表格；U-06 4×5 中「4」的定义；U-07 三级增长动力；U-08 三军三节细则；U-09 二八递推与规模数字口径；U-10 早出晚归型/周出月归型定义。详见 [信源台账](references/02-source-ledger.md)。

### 后续计划

1. 若后续获得第2版正文或可靠书摘：按 U-01–U-10 逐项回填 facts 与各章概念页；
2. 若获得第二本/第二个独立案例验证，可在 `patterns.md` 中补充迁移验证记录；
3. 关注作者后续公开演讲或新版序言，更新 `stale_after` 与规模口径。
