---
okf_version: "0.2"
type: bundle
id: "de-ai-writing"
title: "去 AI 味与活人感：以帛书《老子》「反者道之动」为镜"
description: "面向内容创作者与 AI 写作使用者的去 AI 味教程——先拆解 AI 味的文本特征与生成根源，再说明「活人感」来自哪里、如何被误造，最后借帛书《老子》第四十章「反也者，道之动也；弱也者，道之用也」提炼「反·弱·返」三字工作法，附五遍改稿清单、正反改写样例、双面词表机检与完整信源/核验台账。"
tags:
  - de-ai-writing
  - 去AI味
  - 活人感
  - 人机协作写作
  - 老子
  - 道德经
  - 帛书
  - 反者道之动
  - 写作方法
  - 内容创作
generated:
  by: seven-concepts-cmd
  at: "2026-12-20T18:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-20T18:30:00+08:00"
status: draft
stale_after: "2027-06-20"
sources:
  - id: s01
    resource: /guoxue/laozi/boshu-reading/concepts/07-core-concepts-interpretation.md
    title: 帛书《老子》核心概念义理解读（本库 boshu-reading）
  - id: s02
    resource: https://m.cmread.com/nap/221376287887/2300170868254.htm
    title: 帛书甲本、乙本与王弼本第四十章对照
  - id: s03
    resource: https://www.chinesethought.cn/phone/shuyu_show.aspx?shuyu_id=3960
    title: 中华思想文化术语传播网「反者道之动」词条
  - id: s04
    resource: https://epaper.gmw.cn/gmrb/html/2012-08/25/nw.D110000gmrb_20120825_1-07.htm
    title: 光明日报《遥远的绝响》（2012-08-25）
  - id: s05
    resource: http://www.nopss.gov.cn/n1/2023/1030/c219544-40106204.html
    title: 林志猛《道法自然与万物自然》（全国哲学社会科学工作办公室）
  - id: s06
    resource: http://ling.cass.cn/news/xuejie/202607/t20260703_6057568.html
    title: 简圣宇《智能写作的“AI味”问题》（中国社会科学网，2026-07-03）
  - id: s07
    resource: https://arxiv.org/abs/2406.07016
    title: Kobak 等《Delving into LLM-assisted writing through excess vocabulary》
  - id: s08
    resource: https://m.36kr.com/p/3567910602603396
    title: 新智元《互联网的AI腔，该清算了》（转述 Wikipedia:Signs of AI writing）
  - id: s09
    resource: https://m.36kr.com/p/3647386511232646
    title: 韩叙《用AI输出“有人味”的内容，我从实战总结出8个关键点》（2026-01-20）
  - id: s10
    resource: https://new.qq.com/rain/a/20250705A06P9700
    title: 腾讯新闻《被AI「霸凌」失去连接词自由后，我找到了AI写作最大的秘密》
  - id: s11
    resource: https://m.36kr.com/p/3823845990535305
    title: 爱范儿《错别字，咋就成了 AI 时代的活人感》（2026-05-25）
  - id: s12
    resource: https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers
    title: Liang 等《GPT detectors are biased against non-native English writers》（Stanford HAI）
  - id: s13
    resource: https://arxiv.org/pdf/2608.26710
    title: 《Style as a Confound: False Positives in AI Detection of Non-Native Academic Writing》
  - id: s14
    resource: https://arxiv.org/pdf/2509.19163v1
    title: 《Measuring AI “Slop” in Text》
  - id: s15
    resource: .agents/skills/de-ai-style-fingerprint/
    title: 本库 Skill：de-ai-style-fingerprint（含词表与只读校验脚本）
  - id: s16
    resource: docs/retrospective/patterns/methodology-patterns/ai-collaboration/double-sided-de-ai-style-fingerprint.md
    title: 本库模式：双面去 AI 味与证据化风格指纹
  - id: s17
    resource: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
    title: Wikipedia:Signs of AI writing（原页，2026-12-20 直接抓取失败，经 S08 转述核对）
  - id: s18
    resource: /guoxue/laozi/boshu-reading/index.md
    title: 帛书《老子》阅读教程（本库 boshu-reading）
---

# 去 AI 味与活人感：以帛书《老子》「反者道之动」为镜

> **先读这一句**：AI 味通常不在某一个词，而在文本背后缺少一个愿意负责、有具体经验、知道边界的人。去 AI 味的第一步是删，第二步是回到现场，第三步才是考虑怎么写得像人。
>
> 本包所有外部事实以 `F-xxx` 编号引用，完整出处见 [source-ledger.md](references/source-ledger.md)。凡属本包分析、类比与建议，均标注「本库推断」，不与原文事实混写。帛书《老子》与「去 AI 味」之间是**结构类比**，不是《老子》原意的训诂结论——这条边界在 [03-fan-dao-lens.md](concepts/03-fan-dao-lens.md) 开头再次声明。

## 这个包解决什么问题

「去 AI 味」已经成了内容行业的高频词，但常见的做法分成两极：一端是换个提示词，让模型「说人话」；另一端是堆一份禁用词表，把「值得注意的是」「不是……而是……」全删掉。两者都只碰到了表面：前者往往得到更油滑的口语模板，后者常常误伤正常的连接词与专业术语。

本包把问题拆成四层：

1. **诊断**：AI 味长什么样（词汇、句式、结构、立场），以及它为什么会稳定地长成这样（S06、S07、S08）。
2. **目标**：活人感究竟是什么，哪些做法是真实经验，哪些只是新的表演（S09、S11）。
3. **洞察**：借帛书《老子》第四十章「反也者，道之动也；弱也者，道之用也」看这件事——方向是反默认、返现场，方法是弱、留白、把断言收回到证据能支撑的范围（S01–S05；本库推断）。
4. **落地**：五遍改稿法、正反样例、可填写工作表、双面词表机检，以及明确的「不做什么」（不造假、不骗检测器、不把错别字浪漫化）。

## 核心结论速览

| 编号 | 结论 | 性质 |
|---|---|---|
| **K1** | AI 味的根是「没有承担风险的主体」，词表只是症状层 | 本库推断（据 F-013–F-018、F-026–F-029） |
| **K2** | 活人感来自不可替换的经验、判断与拒绝，不来自口癖和错别字 | 本库推断（据 F-027–F-035、F-043） |
| **K3** | 「反」有两层：反默认（把 AI 的加/全/强反过来）与返现场（回到一手经验） | 本库推断（义理据 F-005、F-006、F-009） |
| **K4** | 「弱」是可信度来源：承认局限、留白、让事实自己说话 | 本库推断（义理据 F-005、F-006、F-012；实践据 F-022、F-023） |
| **K5** | 「有生于无」：具体细节是「有」，取舍与未言之处才是「无」 | 本库推断（义理据 F-008；实践据 F-025、F-035） |
| **K6** | 去 AI 味一旦工业化，会生产新的 AI 味；它是持续返回真实的运动 | 本库推断（据 F-032–F-037、F-042） |

## 文档地图

| 模块 | 内容 | 建议阅读顺序 |
|---|---|---|
| [concepts/00-overview.md](concepts/00-overview.md) | 问题界定、三层证据分级、使用方式与边界 | 第一读 |
| [concepts/01-ai-flavor-anatomy.md](concepts/01-ai-flavor-anatomy.md) | AI 味的四层症状与三类生成根源 | 第二读 |
| [concepts/02-huoren-gan.md](concepts/02-huoren-gan.md) | 活人感是什么：身份、细节、偏见、粗糙、自我暴露与文字指纹 | 第三读 |
| [concepts/03-fan-dao-lens.md](concepts/03-fan-dao-lens.md) | 帛书第四十章义理与「反·弱·返」映射（含边界声明） | 第四读 |
| [concepts/04-method-fan-ruo-fan.md](concepts/04-method-fan-ruo-fan.md) | 五遍改稿法：诊断→反增→返现场→弱表达→朗读与机检 | 落地前读 |
| [concepts/05-mechanical-check.md](concepts/05-mechanical-check.md) | 双面词表、只读脚本与「0 违规不等于活人感」 | 团队落地时读 |
| [concepts/06-insights.md](concepts/06-insights.md) | 六条四元组洞察（陈述/证据/反常识/行动） | 复盘时读 |
| [concepts/07-transferable-patterns.md](concepts/07-transferable-patterns.md) | 三个可迁移模式：反弱返三字法、五感细节替换法、双面止损词表 | 迁移时读 |
| [examples/01-before-after.md](examples/01-before-after.md) | 四组正反改写样例与逐句标注 | 练习时查 |
| [examples/02-five-pass-rewrite.md](examples/02-five-pass-rewrite.md) | 五遍改稿清单（可打印） | 改稿时查 |
| [examples/03-fan-dao-worksheet.md](examples/03-fan-dao-worksheet.md) | 反·弱·返 可填写工作表 | 写作前填 |
| [references/source-ledger.md](references/source-ledger.md) | 信源 S01–S18 与事实 F-001–F-045 台账 | 核查时查 |
| [references/text-variants.md](references/text-variants.md) | 第四十章甲本/乙本/王弼本对照与诠释争议 | 核对古文字时查 |
| [references/verification.md](references/verification.md) | P0 核验与 V 四视角对抗审查记录 | 核查时查 |
| [references/open-questions.md](references/open-questions.md) | U-1–U-8 未决问题 | 迭代时查 |
| [log.md](log.md) | 生成与修订记录 | 修订时查 |

## 目录结构

```text
de-ai-writing/
├── index.md                         本页
├── concepts/
│   ├── index.md                     概念文档导航
│   ├── 00-overview.md               问题界定与边界
│   ├── 01-ai-flavor-anatomy.md      AI 味的四层症状与根源
│   ├── 02-huoren-gan.md             活人感是什么
│   ├── 03-fan-dao-lens.md           帛书「反者道之动」洞察透镜
│   ├── 04-method-fan-ruo-fan.md     五遍改稿法
│   ├── 05-mechanical-check.md       双面词表与机检
│   ├── 06-insights.md               六条四元组洞察
│   └── 07-transferable-patterns.md  三个可迁移模式
├── examples/
│   ├── index.md                     示例导航
│   ├── 01-before-after.md           四组正反改写
│   ├── 02-five-pass-rewrite.md      五遍改稿清单
│   └── 03-fan-dao-worksheet.md      反·弱·返 工作表
├── references/
│   ├── index.md                     参考文档导航
│   ├── source-ledger.md             信源与事实台账
│   ├── text-variants.md             第四十章文本对照
│   ├── verification.md              P0 核验与 V 对抗审查
│   └── open-questions.md            未决问题
└── log.md                           生成与修订记录
```

## 三条底线

1. **不造假**：不编造亲历、不虚构数据、不把「AI 润色」伪装成「真人实测」。
2. **不骗检测器**：本包不提供规避 AI 检测、绕过 AIGC 标识或学术诚信审查的方法；检测器本身对非母语写作者和经过专业编辑的文本存在高误判（F-036、F-037）。
3. **不浪漫化粗糙**：错别字、病句、信息错误不是活人感；合同、新闻、医疗与财务文本仍以准确为先（F-035）。

```{toctree}
:hidden:
:maxdepth: 7

concepts/index
examples/index
references/index
log
```
