---
okf_version: "0.2"
type: bundle
title: "法律 + AI 的 100 种创造性思路：从法律服务到司法、合规与公共法治的创意地图"
description: "基于中国涉人工智能司法规则、生成式人工智能监管、欧盟 AI Act、LegalBench/LEXAM/CUAD 等公开信源，系统梳理法律 + AI 的 10 大场景 × 100 种创意设想。每种思路给出定位、核心机制、最小可行产品、法律与伦理边界、验证指标，并附五问筛选法、红队演练与信源台账。"
tags:
  - law
  - legal-tech
  - legal-ai
  - creativity
  - compliance
  - access-to-justice
generated:
  by: seven-concepts-cmd
  at: "2026-12-20T12:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-20T12:30:00+08:00"
status: draft
stale_after: "2027-06-20"
sources:
  - id: s1
    resource: https://www.court.gov.cn/zixun/xiangqing/511101.html
    title: 最高人民法院《关于依法审理涉人工智能纠纷案件的意见》发布会
  - id: s2
    resource: http://lawdb.cncourt.org/show.php?fid=153873
    title: 最高人民法院《关于规范和加强人工智能司法应用的意见》（法发〔2022〕33号）
  - id: s3
    resource: https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
    title: 《生成式人工智能服务管理暂行办法》
  - id: s4
    resource: https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm
    title: 《人工智能生成合成内容标识办法》
  - id: s5
    resource: https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act
    title: European Commission — Navigating the AI Act
  - id: s8
    resource: https://www.americanbar.org/news/abanews/aba-news-archives/2024/07/aba-issues-first-ethics-guidance-ai-tools/
    title: ABA Formal Opinion 512 — Generative Artificial Intelligence Tools
  - id: s9
    resource: https://arxiv.org/abs/2308.11462
    title: LegalBench — A Collaboratively Built Benchmark for Measuring Legal Reasoning in LLMs
  - id: s10
    resource: https://arxiv.org/abs/2505.12864
    title: LEXAM — Benchmarking Legal Reasoning on 340 Law Exams
  - id: s11
    resource: https://www.atticusprojectai.org/cuad/
    title: CUAD — Contract Understanding Atticus Dataset
  - id: s15
    resource: https://www.chinalaw.gov.cn/jgsz/jgszzsdw/zsdwflyzzx/flyzzxtpxw/202303/t20230307_473586.html
    title: 司法部 — 让法律援助的阳光温暖更多人民群众（12348 热线数据）
---

# 法律 + AI 的 100 种创造性思路

> **先读这一句**：本包中的 100 条（I-001 至 I-100）均为**本库基于公开信源与法律实践场景提出的创意设想**，不是现有产品清单，不构成法律意见，也不保证商业可行性。涉及法规、案例、监管与评测的事实以 `F-xxx` 编号引用，完整出处见 [source-ledger.md](references/source-ledger.md)。事实与设想严格分开：事实是“外部资料明确给出”，设想是“本库推断”。

## 这个包解决什么问题

法律 + AI 的讨论容易落入两个极端：一边是“AI 将取代律师/法官”的夸张叙事，一边是“法律太特殊，AI 什么都不能做”的保守结论。本包选择第三条路：**把法律 + AI 拆成 10 个具体场景、100 个可验证的创意单元**，让每个想法都能回答四个问题：

1. 它替谁解决什么高频、高成本或高风险的决策？
2. 它的最小可行产品（MVP）长什么样？
3. 它触碰了哪些法律、伦理与职业规范边界？
4. 用什么指标在 2–4 周内判断它值得继续还是应当放弃？

## 10 大场景 × 100 种创意

| 编号 | 场景 | 创意范围 | 数量 | 详细展开 |
|---|---|---|---|---|
| A | 法律服务与律所生产力 | I-001–I-010 | 10 | [03-service-delivery.md](concepts/03-service-delivery.md) |
| B | 司法与争议解决 | I-011–I-020 | 10 | [04-justice-dispute.md](concepts/04-justice-dispute.md) |
| C | 企业法务与合规治理 | I-021–I-030 | 10 | [05-enterprise-compliance.md](concepts/05-enterprise-compliance.md) |
| D | 立法、政策与监管科技 | I-031–I-040 | 10 | [06-legislation-regtech.md](concepts/06-legislation-regtech.md) |
| E | 知识产权与内容权利 | I-041–I-050 | 10 | [07-ip-content.md](concepts/07-ip-content.md) |
| F | 数据、隐私与算法治理 | I-051–I-060 | 10 | [08-data-privacy-algorithm.md](concepts/08-data-privacy-algorithm.md) |
| G | 合同与交易基础设施 | I-061–I-070 | 10 | [09-contract-transaction.md](concepts/09-contract-transaction.md) |
| H | 法律教育与公众法治素养 | I-071–I-080 | 10 | [10-legal-education.md](concepts/10-legal-education.md) |
| I | 普惠法律服务与无障碍 | I-081–I-090 | 10 | [11-access-to-justice.md](concepts/11-access-to-justice.md) |
| J | 法律科技创业与生态基础设施 | I-091–I-100 | 10 | [12-ecosystem-startup.md](concepts/12-ecosystem-startup.md) |

全部 100 条的一句话速查表见 [02-idea-catalog.md](concepts/02-idea-catalog.md)。

## 五条必须同时成立的底线

以下底线来自公开规则与职业伦理，不是本包自创的口号：

1. **辅助而非替代**：中国最高法院明确，人工智能不得代替法官裁判，裁判职权由审判组织行使，司法责任由裁判者承担；用户有权选择是否使用、随时退出（F-016）。律师使用生成式 AI 仍须承担胜任、保密、沟通、监督、坦诚与合理收费等伦理义务（F-058）。
2. **引用可核验**：AI 生成的案例、法条、文献必须能回源核验。美国 Mata v. Avianca 案中，律师提交 ChatGPT 生成的虚假判例并坚持其存在，最终被法院制裁（F-053、F-054）。
3. **不夸大能力**：FTC 对 DoNotPay 的执法表明，宣称 AI 可替代人类律师专业服务而缺乏证据，会触发消费者保护责任（F-055、F-056）。
4. **标识与可追溯**：中国对生成合成内容实行显式标识与隐式标识制度，并禁止恶意删除、篡改、伪造、隐匿标识（F-037、F-042）。
5. **人类监督与可解释**：高风险 AI 系统（含司法行政场景）需要风险管理、数据治理、透明度、人类监督、准确性与稳健性等措施（F-050、F-051）；中国司法 AI 规则要求可解释、可测试、可验证（F-017）。

## 怎么读这个包

- **想快速找方向**：先看 [02-idea-catalog.md](concepts/02-idea-catalog.md) 的 100 条速查表，再跳到对应场景文档。
- **想判断一个想法能不能做**：读 [14-transferable-pattern.md](concepts/14-transferable-pattern.md) 的“五问筛选法”和 [01-idea-to-mvp-canvas.md](examples/01-idea-to-mvp-canvas.md)。
- **想做合规与风险审查**：读 [01-landscape-and-boundaries.md](concepts/01-landscape-and-boundaries.md) 和 [02-compliance-red-team-drill.md](examples/02-compliance-red-team-drill.md)。
- **想做团队工作坊**：读 [03-100-ideas-workshop.md](examples/03-100-ideas-workshop.md)。
- **想核对事实与局限**：读 [source-ledger.md](references/source-ledger.md)、[verification.md](references/verification.md)、[open-questions.md](references/open-questions.md)。

## 文档结构

```text
law-ai-creative-ideas/
├── index.md                         本页
├── concepts/
│   ├── index.md                     概念文档导航
│   ├── 00-overview.md               包的目标、方法与使用方式
│   ├── 01-landscape-and-boundaries.md  法律+AI 现状、规则与边界
│   ├── 02-idea-catalog.md           100 条创意速查表
│   ├── 03-service-delivery.md       A. 法律服务与律所生产力
│   ├── 04-justice-dispute.md        B. 司法与争议解决
│   ├── 05-enterprise-compliance.md  C. 企业法务与合规治理
│   ├── 06-legislation-regtech.md    D. 立法、政策与监管科技
│   ├── 07-ip-content.md             E. 知识产权与内容权利
│   ├── 08-data-privacy-algorithm.md F. 数据、隐私与算法治理
│   ├── 09-contract-transaction.md   G. 合同与交易基础设施
│   ├── 10-legal-education.md        H. 法律教育与公众法治素养
│   ├── 11-access-to-justice.md      I. 普惠法律服务与无障碍
│   ├── 12-ecosystem-startup.md      J. 法律科技创业与生态基础设施
│   ├── 13-insights.md               四元组洞察
│   └── 14-transferable-pattern.md   可迁移模式：五问筛选法与三阶验证
├── examples/
│   ├── index.md                     示例导航
│   ├── 01-idea-to-mvp-canvas.md     从创意到 MVP 的画布
│   ├── 02-compliance-red-team-drill.md  法律 AI 红队演练
│   └── 03-100-ideas-workshop.md     100 创意工作坊
├── references/
│   ├── index.md                     参考文档导航
│   ├── source-ledger.md             信源与事实台账（S1–S19 / F-001–F-080）
│   ├── verification.md              P0 核验与 V 四视角审查
│   └── open-questions.md            未决问题与后续验证清单
└── log.md                           生成与修订记录
```

```{toctree}
:hidden:
concepts/index
examples/index
references/index
log
```
