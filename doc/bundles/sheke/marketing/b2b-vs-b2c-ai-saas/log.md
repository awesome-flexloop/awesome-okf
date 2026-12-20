---
okf_version: "0.2"
type: log
title: "编排日志 · sc-20261220-tob-vs-toc"
description: "seven-concepts-cmd 会话 sc-20261220-tob-vs-toc 的场景判定、R/I/E/V 阶段记录、文件清单、登记面变更与门禁结果。"
---

# 编排日志 · sc-20261220-tob-vs-toc

## 1. 任务与边界

- 用户指令：`Use Skill: seven-concepts-cmd toB vs toC`。
- 经澄清确认：①主题限定 AI/SaaS 产品语境的 toB vs toC（客户、决策链、GTM、留存、单位经济、企业 AI 与消费级 AI 对照）；②交付 OKF 知识包，落 `doc/bundles/sheke/marketing/b2b-vs-b2c-ai-saas/`，**不提交、不推送**；③标准档：多源联网调研 + R→I→E→V 全链路，不含额外新 Skill 萃取。
- 内容敏感度：公开内容（Public）；调研工作底稿放仓库外/忽略目录 `.temp/experiments/20261220-tob-toc/`，正式台账自包含复制进 bundle，长寿命文档不链接 `.temp`。

## 2. CMD-LOG 关键事件

```text
[CMD-LOG] level=INFO cmd=seven-concepts step=S0 event=CMD_START session=sc-20261220-tob-vs-toc msg=方法论编排开始：toB vs toC（AI/SaaS）知识沉淀 depth=standard
[CMD-LOG] level=INFO cmd=seven-concepts step=S1 event=SCENARIO_DETECTED session=sc-20261220-tob-vs-toc scenario=knowledge
[CMD-LOG] level=INFO cmd=seven-concepts step=S2 event=CHAIN_SELECTED session=sc-20261220-tob-vs-toc chain=R->I->E->V
[CMD-LOG] level=INFO cmd=seven-concepts step=R event=CONCEPT_COMPLETED session=sc-20261220-tob-vs-toc artifacts="S1-S35,F-001-F-059,C1-C6,L1-L12" gate=G1-pass
[CMD-LOG] level=INFO cmd=seven-concepts step=I event=CONCEPT_COMPLETED session=sc-20261220-tob-vs-toc insights=6 gate=G2-pass
[CMD-LOG] level=INFO cmd=seven-concepts step=E event=CONCEPT_COMPLETED session=sc-20261220-tob-vs-toc patterns="M1-M4" gate=G3-pass
[CMD-LOG] level=INFO cmd=seven-concepts step=V event=CONCEPT_COMPLETED session=sc-20261220-tob-vs-toc perspectives=4 findings=V01-V14 fixed=V02,V03,V07,V08,V10,V11,V12,V13,V14
[CMD-LOG] level=INFO cmd=seven-concepts step=S5 event=CHAIN_COMPLETED session=sc-20261220-tob-vs-toc status=draft commit=not-requested
```

## 3. 阶段记录

### R（复盘/事实采集）

- 35 个信源（S1–S35），59 条编号事实（F-001–F-059）：50 条 fetched（含 partial/link-only 限定）、9 条 snippet；1 组关键中国数据为媒体转述（IDC 原始稿 failed）。
- 冲突组 C1–C6（采购人数六口径、CAC 回本期误读、销售周期口径、版本/年份差、中国三口径、源文件瑕疵）与未决线索 L1–L12。
- 工作底稿：`.temp/experiments/20261220-tob-toc/research-raw.md`（忽略目录，不作为正式引用目标）；正式产物为 [references/source-ledger.md](references/source-ledger.md)。

### I（洞察）

- 6 条四元组洞察，见 [concepts/06-insights.md](concepts/06-insights.md)：①多人共识生产 vs 去销售化偏好；②双筛选器漏斗；③采购热与治理清算；④合同复利 vs 流量复利；⑤中国口径选择器；⑥周期基准口径之争。

### E（萃取）

- 4 个可迁移模式，见 [concepts/07-transferable-pattern.md](concepts/07-transferable-pattern.md)：M1 赛道轨道判定画布、M2 多人共识生产、M3 基准口径选择器、M4 AI Agent 分级自治治理；配套 [examples/](examples/index.md) 三份工具。

### V（对抗审查）

- 四视角（魔鬼代言人/新人/老板/未来）共 14 条意见（V-01–V-14），处置记录见 [references/verification.md](references/verification.md)；其中已对初稿执行修正：观察性因果限定（V-02）、混合轨道一等化（V-03）、术语表（V-07）、阅读路径与负责人速览（V-08/V-10）、时效与刷新触发器（V-11）、台账自包含与未决跟踪（V-12/V-13）。

## 4. 文件清单（19 个，8+3+3 + 根 2）

| 路径 | 类型 | 说明 |
|---|---|---|
| `index.md` | bundle 导航 | 速览、六结论、三路径、toctree |
| `log.md` | log | 本文件 |
| `concepts/index.md` | index | 概念篇导航 |
| `concepts/00-overview.md` | concept | 定义边界、总对比表、口径纪律、术语表 |
| `concepts/01-decision-unit.md` | concept | 购买中心、人数多口径、六任务、张力 |
| `concepts/02-journey-and-gtm.md` | concept | 全渠道、周期、PLG 漏斗、GTM 匹配 |
| `concepts/03-economics-retention.md` | concept | NRR/GRR、CAC 回本、流失、中国三口径 |
| `concepts/04-enterprise-ai.md` | concept | 企业 AI 支出/外购/取消预测/四级治理 |
| `concepts/05-consumer-ai-and-hybrid.md` | concept | 消费 AI、增长逻辑对照、混合形态 |
| `concepts/06-insights.md` | concept | 6 条四元组洞察 |
| `concepts/07-transferable-pattern.md` | concept | M1–M4 模式 |
| `examples/index.md` | index | 工具篇导航 |
| `examples/01-track-decision-canvas.md` | example | 轨道画布 + 两个推演样例 |
| `examples/02-metrics-benchmark-card.md` | example | 口径卡 + 全量基准速查 |
| `examples/03-ai-gtm-and-governance-checklist.md` | example | GTM 清单 + agent 治理清单 |
| `references/index.md` | index | 参考篇导航 |
| `references/source-ledger.md` | reference | S/F/C/L 自包含台账 |
| `references/verification.md` | reference | V 阶段四视角记录 |
| `references/open-questions.md` | reference | U-1–U-14 补核与刷新触发器 |

## 5. 登记面变更（新增 1 束：799→800；sheke 105→106；marketing 7→8）

1. `doc/bundles/index.md`：total_bundles、总数句、mermaid sheke 节点、sheke 节标题、marketing 行。
2. `doc/bundles/sheke/marketing/index.md`：total_bundles、导航表新增行、阅读路径、toctree。
3. `doc/bundles/sheke/index.md`：marketing 分组计数与简介。
4. `README.md`：badge、总数句、速览句、完整清单句、sheke 行、合计行。
5. `doc/index.md`：两处总数（第 10、43 行附近）。

> 根仓 `AGENTS.md` 中“771 知识包”为历史静态描述，非门禁项，本轮不修改主权区文件；后续可另行发起文档计数同步。

## 6. 门禁结果

> 本节为 2026-12-20 实际运行结果回填。除链接检查器位于父仓 SpecWeave 外，其余命令工作目录均为 `projects/awesome-okf-xs`，Python：`D:\Users\xinzo\anaconda3\envs\py314\python.exe`。

| 门禁 | 命令 | 结果 |
|---|---|---|
| 索引一致性 | `scripts/check-bundles-index.py` | ✅ 退出码 0。输出：「bundles 总索引对账通过: 9 域 / 65 组 / 800 束，frontmatter、计数行、节标题、分组表、toctree 五面一致。」 |
| Toctree | `scripts/check-toctrees.py` | ✅ 退出码 0。输出：「toctree 检查通过: 全部 index.md 引用有效，所有内容文档均可达。」（全库扫描） |
| UTF-8 | `scripts/check-utf8.py` | ✅ 退出码 0。输出：「UTF-8 检查通过: 14460 个文件均为有效 UTF-8。」（全库扫描） |
| 资产基线 | `scripts/check-asset-baseline.py` | ✅ 退出码 0。HEAD 基线：md 14419 / 内容文档 10821 / 110,343,318 字节；行尾归一残差 +0；未跟踪新增 md 19 个 / 149,856 字节（本束），未提交修改 md 3 个（`doc/bundles/` 内三个索引）；总索引 `total_bundles: 800`；`.spec/` 泄漏守卫通过。 |
| 章节锚点（本束范围） | `scripts/check-section-anchors.py doc/bundles/sheke/marketing/b2b-vs-b2c-ai-saas` | ✅ 退出码 0。「扫描文件：19 / 锚点检查通过：全部章节锚点可解析。」 |
| 章节锚点（登记面） | `scripts/check-section-anchors.py README.md doc/index.md doc/bundles/index.md doc/bundles/sheke/index.md doc/bundles/sheke/marketing/index.md` | ✅ 退出码 0。「扫描文件：5 / 锚点检查通过」。 |
| 章节锚点（全库，参考项） | `scripts/check-section-anchors.py`（无参数全库） | ⚠️ 退出码 1：全库既有断链 1501 处 + 不可锚定警告 342 处，首 40 条均位于其他既有 bundle（如 `san-yi`、`yuan-liaofan-sijun`、`miaowu` 等），输出日志中本束名零命中；`git status` 证明本次仅修改 5 个登记面文件并新增本束目录，故均为存量问题。该脚本未接入 `tasks/gates.py`（不属于 `invoke gates.all`），仅作独立参考门禁。 |
| 链接（本束） | 在子模块根执行 `D:\Users\xinzo\anaconda3\envs\py314\python.exe D:\spaces\SpecWeave\.agents\scripts\docs-metadata\check-links.py --path doc/bundles/sheke/marketing/b2b-vs-b2c-ai-saas` | ✅ 退出码 0。扫描 19 个 Markdown，130 条内联本地引用全部存在；外部链接未启用 `--check-external`。备注：最初在 SpecWeave 父仓根用父仓相对路径执行时，因子模块文件被工作树边界判定跳过而得到「找到 0 个文件」的假通过，已改为在子模块根执行并据实记录。 |

## 7. Git 状态

- 子模块 `projects/awesome-okf-xs`：新增本 bundle 19 个未跟踪文件 + 5 个登记面修改，**未 `git add`、未提交、未推送**。
- 父仓 SpecWeave：**未提交子模块指针变更**。
- 待用户另行明确授权后，再按原子提交流程处理（建议子模块一个 docs 提交，父仓一个 gitlink 提交）。
