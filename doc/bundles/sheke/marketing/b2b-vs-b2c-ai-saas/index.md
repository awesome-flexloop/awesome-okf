---
okf_version: "0.2"
type: bundle
title: "toB 与 toC：AI/SaaS 产品的决策、增长与度量分野"
description: "AI/SaaS 语境下 toB vs toC 的公开证据综合：采购中心与六类采购任务、全渠道与销售周期、PLG 漏斗与双筛选器、NRR/GRR/CAC 回本期/流失基准、企业 AI 支出与 agent 治理预测、消费级 AI 集中度与爆款留存、中国 SaaS 三口径冲突；35 信源、59 条编号事实、6 组口径冲突、4 个可迁移模式与 3 份工具清单。"
tags:
  - b2b
  - b2c
  - plg
  - saas
  - ai
  - go-to-market
  - sales
  - retention
  - unit-economics
  - agent-governance
  - marketing
generated:
  by: seven-concepts-cmd
  at: "2026-12-20T21:10:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-20T22:05:00+08:00"
status: draft
stale_after: "2027-06-20"
sources:
  - id: s1
    resource: https://www.gartner.com/en/sales/insights/b2b-buying-journey
    title: Gartner — B2B Buying Journey（六类 buying jobs；75%/1.65×/1.8×/2.3×）
  - id: s2
    resource: https://emt.gartnerweb.com/ngw/globalassets/en/marketing/documents/gartner-b2b-buying-report_2023.pdf
    title: Gartner — 2023 B2B Buying Report（5–11 人/5 职能、66% 变革过载）
  - id: s3
    resource: https://www.gartner.com/en/newsroom/press-releases/2026-05-19-gartner-cso-and-sales-leader-conference-day-1-highlights
    title: Gartner — 2026 CSO & Sales Leader Conference Highlights（67%、13×、33%）
  - id: s5
    resource: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
    title: Gartner — Over 40% of Agentic AI Projects Will Be Canceled by End of 2027（预测）
  - id: s6
    resource: https://www.gartner.com/en/newsroom/press-releases/2026-05-26-gartner-says-applying-uniform-governance-across-ai-agents-will-lead-to-enterprise-ai-agent-failure
    title: Gartner — Uniform Governance Across AI Agents Will Lead to Failure（四级自治，预测）
  - id: s12
    resource: https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/the-surprising-economics-of-b2b-growth-the-new-survival-threshold-and-what-it-takes-to-thrive
    title: McKinsey — 2026 B2B Pulse（10 渠道、71% 电商、大额线上意愿）
  - id: s15
    resource: https://spotio.com/blog/state-of-field-sales-2026/
    title: SPOTIO — State of Field Sales 2026（n=452 周期分布与时间分配）
  - id: s21
    resource: https://www.saas-capital.com/wp-content/uploads/2025/09/RB32WS1-2025-B2B-SaaS-Retention-Benchmarks.pdf
    title: SaaS Capital — 2025 B2B SaaS Retention Benchmarks（NRR/GRR 分档）
  - id: s22
    resource: https://4105085.fs1.hubspotusercontent-na1.net/hubfs/4105085/Downloadables/Paddle-OpenView_SaaS_Benchmarks_Report_2023.pdf
    title: OpenView × Paddle — 2023 SaaS Benchmarks（五档 CAC 回本期）
  - id: s23
    resource: https://chartmogul.com/reports/saas-conversion-report/
    title: ChartMogul × ProductLed — 2026 SaaS Conversion Report（n=200 漏斗基准）
  - id: s24
    resource: https://menlovc.com/perspective/2025-the-state-of-generative-AI-in-the-enterprise/
    title: Menlo Ventures — 2025 State of Generative AI in the Enterprise（370 亿、76% 外购）
  - id: s25
    resource: https://a16z.com/state-of-consumer-ai-2025-product-hits-misses-and-whats-next/
    title: a16z — State of Consumer AI 2025（WAU、留存、集中度、Sora）
  - id: s27
    resource: https://www.secrss.com/articles/69170
    title: 安全内参转中国信通院 —《中国企业级SaaS产业发展研究报告(2024年)》发布稿（581 亿元/23.1%）
  - id: s28
    resource: https://pdf.dfcfw.com/pdf/H3_AP202404301632037469_1.pdf
    title: 艾瑞咨询 — 2024 中国企业级 SaaS 行业研究报告（888 亿元/+13.0%）
  - id: s29
    resource: https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/7215_A_General_Model_for_Understanding.pdf
    title: Webster & Wind (1972) — Organizational Buying Behavior 一般模型（购买中心五角色）
  - id: s33
    resource: https://recurly.com/research/churn-rate-benchmarks/
    title: Recurly — Churn Rate Benchmarks（软件/B2B 年度流失基准）
---

# toB 与 toC：AI/SaaS 产品的决策、增长与度量分野

## 先读这一句

**toB 与 toC 不是“客单价高低、漏斗长短”的程度差，而是两套不同的决策—增长—度量系统**：toB 的核心是多人共识生产、合同复利与可问责治理；toC 的核心是个人即时决策、注意力规模与留存曲线。PLG、B2B2C 与消费化企业软件属于两者之间的**混合轨道**，需要双轨指标而非二选一。

## 负责人速览：六条可执行结论

1. **别把 toC 漏斗等比拉长到 toB**：企业采购是 5–11 人、约 5 职能的共识生产（F-007），但买家口头偏好自助（67%–75%，F-002/F-011）——解法是“厚数字渠道 + 人工守高风险验证与共识”，不是取消销售（[洞察 1](concepts/06-insights.md)）。
2. **PLG 靠筛选器而非注册量**：free-to-paid 中位仅 8% 且极离散；要信用卡的试用转化可达 30%，80% 企业用例保留人工触点（F-037–F-039）——按 ACV 匹配信用卡筛选与人工收口（[洞察 2](concepts/06-insights.md)）。
3. **企业 AI 采购热与治理清算同高**：2025 年企业 GenAI 支出约 370 亿美元、76% 外购（F-040/F-041），而 Gartner **预测** >40% agentic 项目 2027 年底前取消、40% 企业将降级自治 agent（F-044/F-046）——立项先答成本/价值/风控三问，按 L1–L4 分级治理（[洞察 3](concepts/06-insights.md)、[治理清单](examples/03-ai-gtm-and-governance-checklist.md)）。
4. **两种复利不要混用指标**：toB 看 NRR 101%/GRR 91%、高 ACV GRR 95%、CAC 回本 8–22 个月分档（F-029/F-030/F-034）；toC 看 DAU/MAU、D30 与付费留存（爆款 D30 可 <8%，F-051）（[洞察 4](concepts/06-insights.md)）。
5. **中国 SaaS 数字先过口径选择器**：581 亿（信通院 2023）/888 亿（艾瑞 2024 发布）/1,860 亿（IDC 仅媒体转述）不可串联成曲线，引用必须带机构、年份、范围、证据层级四要素（F-053–F-055，[洞察 5](concepts/06-insights.md)）。
6. **拒绝伪精确基准**：“销售周期 84 天/939 家”是方法学缺失的二手转述（F-028）；CAC“整体中位 25 个月”是把 IQR 上沿误读为中位（C2）——用分 ACV/阶段的自身分布与口径卡（[基准卡](examples/02-metrics-benchmark-card.md)、[洞察 6](concepts/06-insights.md)）。

## 这个知识包解决什么问题

- 争论“我们到底是 toB 还是 toC、该学爆款投放还是建销售团队”——用[赛道判定画布](examples/01-track-decision-canvas.md)做结构化判定。
- 引用行业数字时频繁踩口径坑（采购人数、CAC 回本、销售周期、中国市场规模、churn 月/年）——用[信源台账](references/source-ledger.md)与[基准口径卡](examples/02-metrics-benchmark-card.md)溯源。
- 做 AI 产品（尤其 agent）要同时回答增长与客户安全评审——用 [GTM 选型与四级治理清单](examples/03-ai-gtm-and-governance-checklist.md)。
- 理解 PLG/B2B2C/消费化企业软件等混合形态——见[概念 05](concepts/05-consumer-ai-and-hybrid.md)与[模式 M1](concepts/07-transferable-pattern.md)。

## 总对比（完整表见 [00 · 总览](concepts/00-overview.md)）

| 维度 | toB | toC |
|---|---|---|
| 决策单元 | 采购中心 5–11 人/5 职能、六角色、六任务循环（F-001/F-007/F-016） | 个人/家庭即时决策 |
| GTM | 平均 10 渠道、自助+人工混合、周期数月（F-018/F-025） | 自助为主、爆款与商店分发、14 天试用常见（F-036） |
| 留存经济 | NRR/GRR、合同与多席位复利、回本 8–22 月（F-029/F-034） | DAU/MAU、D30、付费率；集中且爆款速朽（F-050/F-051） |
| AI 变量 | 370 亿美元采购热 + 取消/治理预测（F-040/F-044/F-046） | 数亿 WAU 与 <10% 跨厂商访问并存（F-047/F-050） |

## 三条阅读路径（约 30 / 60 / 90 分钟）

- **业务负责人（30 分钟）**：本页速览 → [06 六条洞察](concepts/06-insights.md) → [示例 03 清单](examples/03-ai-gtm-and-governance-checklist.md)。
- **产品/增长/市场（60 分钟）**：[00 总览](concepts/00-overview.md) → [01 决策单元](concepts/01-decision-unit.md) → [02 旅程与 GTM](concepts/02-journey-and-gtm.md) → [示例 01 画布](examples/01-track-decision-canvas.md) → [示例 02 基准卡](examples/02-metrics-benchmark-card.md)。
- **AI 产品/企业服务/采购与治理（90 分钟）**：[03 单位经济](concepts/03-economics-retention.md) → [04 企业 AI](concepts/04-enterprise-ai.md) → [05 消费级与混合](concepts/05-consumer-ai-and-hybrid.md) → [07 模式 M4](concepts/07-transferable-pattern.md) → [V 审查记录](references/verification.md) → [未决清单](references/open-questions.md)。

## 文件结构（8+3+3）

```text
b2b-vs-b2c-ai-saas/
├── index.md                 本导航页
├── log.md                   编排日志与门禁结果
├── concepts/                8 篇：00 总览 … 07 可迁移模式
├── examples/                3 份：赛道画布 / 基准卡 / GTM 与治理清单
└── references/              3 份：信源事实台账 / V 审查 / 未决问题
```

## 可信度与使用边界

- 35 个信源（S1–S35）、59 条编号事实（F-001–F-059）、6 组口径冲突（C1–C6）、12 条原始未决线索（L1–L12，转化为 U-1–U-14）。
- 50 条事实来自已抓取正文（fetched，含 partial/link-only 限定），9 条仅搜索摘要（snippet）；1 组关键数据为媒体转述（IDC）。预测性内容（Gartner 2027/2028、艾瑞三年 CAGR）均显式标注“预测”。
- 本包为 `draft`：P0 补核项（U-5/U-7/U-11/U-12）完成前，关键数字请连同样本与限定语引用；不构成投资、采购或法律建议。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```
