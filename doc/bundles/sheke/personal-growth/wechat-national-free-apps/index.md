---
okf_version: "0.2"
type: bundle
title: "24个国家级App微信文：9 个 App 的官方主体核验、3 条勘误与三步验真"
description: "对微信公开文章《24个国家级App，别再交智商税，偷偷变强》的逐条核验：43 条事实、26 个信源、18 项 P0 核验（12✅/2⚠️/3❌/1ℹ️）、3 条勘误（全历史非国家级 / 24 个实为 9 个 / 云听非全免费）与可照做的「三步验真」教程"
tags: [wechat, national-apps, official-apps, verification, errata, ai-generated, flagged]
generated:
  by: seven-concepts-cmd+blog-article-to-okf-wiki
  at: "2026-12-28T15:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-28T15:40:00+08:00"
status: flagged
stale_after: 2027-06-30
sources:
  - id: src-001
    resource: https://mp.weixin.qq.com/s/7YuOWRG8lBs6gtCOs9ZjCw
    title: "微信文《24个国家级App，别再交智商税，偷偷变强》（页面标注：内容由AI生成）"
  - id: src-002
    resource: https://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202204/t20220427_622308.html
    title: "教育部：国家中小学智慧教育平台移动端“智慧中小学”app正式上线（2022-04-27）"
  - id: src-004
    resource: https://app.nlc.cn/nlcapp/nlcdown.html
    title: "国家数字图书馆 App 官方下载页"
  - id: src-009
    resource: https://news.cctv.com/2020/03/05/ARTIJ4JOwJx87h2yDREf3W2P200305.shtml
    title: "央视新闻：中央广播电视总台音频客户端“云听”上线（2020-03-04）"
  - id: src-011
    resource: https://apps.apple.com/cn/app/id1364280507
    title: "App Store：中国法律服务网（开发者 中华人民共和国司法部）"
  - id: src-014
    resource: https://www.chnmuseum.cn/zx/gbxw/202105/t20210526_250075.shtml
    title: "中国国家博物馆：国博App正式上线（2021-05-26）"
  - id: src-017
    resource: http://www.allhistory.com/Staticpage/speedPersonalAgreement
    title: "全历史个人信息保护政策（运营主体：北京完美知识科技有限公司）"
  - id: src-020
    resource: https://cnews.chinadaily.com.cn/a/202606/01/WS6a1d54bba310942cc49af729.html
    title: "中国日报：洪恩宣布收购全知识及万词王业务和资产（2026-06-01）"
---

# 24个国家级App微信文：9 个 App 的官方主体核验、3 条勘误与三步验真

> **类型**：微信博文核验转化 / 官方 App 清单事实核查
> **信源**：1 篇微信公开文章（页面标注「作者提示: 内容由AI生成」，无署名作者、无发布时间）+ 25 个核验源（教育部、国图、国开、央视、司法部 App Store、国博、学习强国、央广网、企业协议、监管通报等）。采集日 2026-12-28。
> **证据规模**：**43 条**编号事实（F-001~F-043）；18 项 P0 核验（12 ✅ / 2 ⚠️ / 3 ❌ / 1 ℹ️）；**3 条勘误**（E-1~E-3）；4 条四元组洞察；1 个 L2 模式。
> **时效**：`stale_after: 2027-06-30`——评分、版本号、装机量、课程数等均为采集时点快照；平台可能改名/被收购/下线。
> **状态**：`status: flagged`——源文核心声明三处不成立（见下）。本包是对源文的核验与更正，不是对原文的背书。

## ⚠️ 阅读前必知的三条勘误

1. **E-1 全历史不是「国家级 App」**：运营主体是北京完美知识科技有限公司（2024 年更名「全知识」，2025-09 被通报，2026-05 被洪恩收购）[F-032~F-036]。
2. **E-2 标题「24 个」与正文 9 个不符**：正文逐条点数只有 9 个 App 名称；同题材第三方清单也标题 24、实列 23 [F-004][F-041][F-043]。
3. **E-3 云听「听书听新闻全免费」不成立**：总台上线报道写明以「知识付费、互动打赏、广告营销」等业务向商业化运营 [F-024]。

（详见 [references/verification.md](references/verification.md)）

## 本文概要

微信文《24个国家级App，别再交智商税，偷偷变强》用 7 条「📱」条目推荐了 9 个「国家出品、免费」的 App：智慧中小学、国家数字图书馆、终身教育平台、云听、中国法律服务网（12348）、国家博物馆、全历史、央视频、学习强国。

本包逐个回源核验后的结论：**9 个里 8 个的运营主体确实能回源到中央部门/中央媒体/国家馆/国开体系**（教育部、国家图书馆、国家开放大学、中央广播电视总台 ×2、司法部、中国国家博物馆、中宣部），**1 个不是**（全历史）；「全免费」只在部分 App 成立；标题数字与正文条目数差 15 个。因此本包用 `flagged` 标记，并提供一套读者可照做的「三步验真」方法。

本束回答四个问题：① 原文到底说了什么、没说什么；② 9 个 App 各自的主体、入口、内容与免费口径是什么；③ 不用下载怎么判断一个 App 是不是「官方出品」；④ 哪些「免费」是口径错觉、哪些边界不能越过。

## 三条核心心智模型

1. **命中率高、精度低**：AI 生成清单在「名字」层面召回高（9 个名称 8 个主体可回源），在「数字/归属/免费口径」层面不可引用 [F-001][F-004][F-032]。
2. **三步验真**：看开发者字段 → 看运营主体（隐私政策/官方公告）→ 看免费口径（官方原话）[F-026][F-032][F-037]。
3. **「免费」分三层**：公益免费（学习强国）· 免费+付费增值（云听）· 免费但需办证/注册（国家数字图书馆、智慧中小学）[F-037][F-024][F-019][F-016]。

## 文档结构

### concepts/ — 核验与实操

| 文档 | 主题 |
|---|---|
| [00 原文说了什么](concepts/00-what-the-article-says.md) | 文章画像、7 条原文主张摘录、原文没说的三件事 |
| [01 9 个 App 档案](concepts/01-app-matrix.md) | 每个 App 的运营主体、官方入口、官方内容、免费口径与核验结论 |
| [02 三步验真](concepts/02-how-to-verify-official-app.md) | 不用下载的核验教程：三步 + 正例反例演练 + 能证明什么/不能证明什么 |
| [03 免费分层与使用边界](concepts/03-free-tiers-and-boundaries.md) | 三种免费口径、四类门槛、按场景选 App、隐私/法律/未成年人边界 |
| [04 勘误与 AI 清单阅读纪律](concepts/04-errata-and-reading-discipline.md) | 3 条勘误、5 条阅读纪律、清单→索引两步法、转述模板 |
| [05 可迁移模式](concepts/05-transferable-pattern.md) | 官方 App 三步验真法（L2）：5 步、4 反模式、跨域迁移 |

### references/ — 台账与核验

| 文档 | 说明 |
|---|---|
| [事实清单 F-001~F-043](references/article-source.md) | 43 条编号事实：页面事实 / 作者表述 / 官方文档 / 官方媒体 / 企业协议 / 监管通报 / 三级信源 |
| [信源清单与采集边界](references/source-manifest.md) | 26 个信源登记、公开性预检、未采集项与停止规则、冲突处理 |
| [核验、勘误与对抗审查](references/verification.md) | 18 项 P0 核验、E-1~E-3 勘误、11 条四视角攻击、G1–G4/V 质量门 |

### 其他

| 文档 | 说明 |
|---|---|
| [知识地图](knowledge-map.md) | 事实层/机制层/迁移层、四条四元组洞察、阅读路径 |
| [可视化学习站（单文件离线）](visual-wiki.html) | 无外部请求的交互式 HTML：9 个 App 筛选矩阵、时间线、使用路径、免费分层、三步验真模拟器、自检清单（localStorage 本地保存） |
| [变更日志](log.md) | 建包与门禁记录 |

## 已知边界与未实测项

- **未实机安装**：未在手机端下载/注册/登录任何 App；核验对象是「运营主体 + 官方公告 + 官方对免费的口径」，不验证安装包签名；不评价内容质量/广告量。
- **动态数字**：评分 2.0/2.6、评分数 989/113、版本号 V7.1.0/5.1.5、装机量一亿、访问量 1200 万、课程数 62 万门，均为采集或报道时点快照。
- **未采集**：微信文作者与发布时间（页面未显示）；全知识 2025-09 通报后的复查结论。
- **非法律意见**：中国法律服务网条目只说明入口性质；本包不构成法律意见。
- **未补写**：原文缺失的 15 个「App」不推测、不补写。

## 主题关联

- 同目录分组索引：[`../index.md`](../index.md)（个人成长与自我提升）
- 同属「微信博文核验转化」的相邻知识包：[`../wechat-public-expression-lift`](../wechat-public-expression-lift/index.md)、[`../wechat-certainty-fogg-prompt`](../wechat-certainty-fogg-prompt/index.md)、[`../wechat-anti-aging-er100-nmn`](../wechat-anti-aging-er100-nmn/index.md)
- 同主题生活资源型： [`../guard-quality-life`](../guard-quality-life/index.md)（《高性价比人生指南》精读）

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
knowledge-map
references/index
log
```
