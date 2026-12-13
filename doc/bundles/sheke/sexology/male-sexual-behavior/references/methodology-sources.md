---
type: Reference
title: "方法与统计审查信源"
description: "ASA 统计委员会审查报告的出处与结论、抽样方法批评的教材与期刊来源、访谈方法的机构说明"
tags: [OKF, 金赛, 统计审查, 抽样方法, 方法论信源]
version: "1.0.0"
source: "facts.md F-METHOD、F-CRIT 板块"
sources:
  - id: facts
    resource: ../facts.md
    title: 事实清单
  - id: jasa
    resource: https://amstat.tandfonline.com/doi/abs/10.1080/01621459.1953.10501194
    title: "Statistical Problems of the Kinsey Report (JASA 48:264)"
generated: { by: "agent:seven-concepts-r-i-e", at: "2026-12-12T20:20:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-12T20:20:00+08:00" }
status: stable
stale_after: 2027-12-12
---

# 方法与统计审查信源

本文件登记"方法层"判断所依据的信源。与原始文献不同，这一层的文献回答的是"数据能不能用"，而不是"书里写了什么"。

## 一、统计审查

| 信源 | 性质 | 提供什么 | 链接 |
|---|---|---|---|
| Cochran, Mosteller & Tukey, "Statistical Problems of the Kinsey Report" | 同行审查报告 | 1950 年 ASA 委员会成立背景；对抽样、加权、推断范围的系统评估；JASA 48(264), 673–716 | https://amstat.tandfonline.com/doi/abs/10.1080/01621459.1953.10501194 |
| Cochran, "Principles of Sampling"（JASA 49(265), 1954, 13–35） | 方法论文 | 对非概率样本、普查数据缺失导致无法加权的讨论 | 见 JASA 第 49 卷（期刊页检索篇名） |
| ASA 委员会报告 Sampling 节 | 报告要点 | 以非概率样本起步可以理解、应补充概率样本 | https://amstat.tandfonline.com/doi/abs/10.1080/01621459.1953.10501194 |

**引用建议**：引用统计审查时优先给 JASA 的卷期页码（48(264), 673–716），这是最不易出错的坐标。

## 二、抽样方法的教科书级批评

| 信源 | 性质 | 提供什么 | 链接 |
|---|---|---|---|
| SAGE 教材章节 *The Science of Sexuality* | 教材 | "样本以白人、受教育者、中西部居民为主，不可外推"的标准表述 | https://in.sagepub.com/sites/default/files/upm-assets/143192_book_item_143192.pdf |
| NCBI Bookshelf: *Sexual Behavior and AIDS* | 学术专著章节 | 联系人与其群体并非从更大名单中抽取，因而不可能成为概率样本 | https://www.ncbi.nlm.nih.gov/books/NBK218623/ |
| Notre Dame 课程材料 *Sex in America* | 课程讲义 | "便利样本"定义与两重问题 | https://academicweb.nd.edu/~rwilliam/ndonly/readings/Methods/02-Measurement/SexSurvey.pdf |
| Hyde 教材章节 | 教材 | "100% 抽样"的机制与同伴压力 | https://glencoe.mheducation.com/sites/dl/free/0070952019/356877/HydeCh3_MarketingOLC.pdf |

## 三、访谈方法的机构说明

| 信源 | 性质 | 提供什么 | 链接 |
|---|---|---|---|
| Kinsey Institute FAQ | 机构说明 | 访谈时长、背记提问、访谈员训练、招募方式、样本画像、表 34 说明 | https://kinseyinstitute.org/about/kinsey-institute-faq.php |
| Kinsey Institute — History | 机构史 | 研究所成立、出版、畅销、更名、并入大学 | https://kinseyinstitute.org/about/history/ |

> **使用提醒**：机构说明是"当事机构的自我陈述"。它能权威地回答"当年怎么做的"，但不能单独回答"方法是否合格"——后者应同时引用 ASA 审查报告与教科书批评（见 [03-样本与推断边界](../concepts/03-sample-and-inference.md)）。

## 四、三层信源的组合用法

| 你要回答的问题 | 该用哪层 |
|---|---|
| 当年访谈怎么做 | 机构说明（KI FAQ） |
| 样本能不能代表美国男性 | 统计审查（JASA 1953）+ 教材批评 |
| 数据内部是否自洽 | 原书第 3、4 章 |
| 现代同口径数字是多少 | 现代概率调查（见 [reception-sources.md](reception-sources.md)） |

## 五、关联

- 原书与页码：[primary-sources.md](primary-sources.md)
- 接受史与争议：[reception-sources.md](reception-sources.md)
