---
okf_version: "0.2"
type: Reference
title: "MAGI-2 P0 核验记录（verification）"
description: "对博文 18 项 P0 声明逐项核验——参数、时长、素材数、价格、渠道、开源计划、发布日期、榜单，并给出勘误四清单与口径冲突说明"
tags: [magi-2, sand-ai, verification, p0, pricing]
generated:
  by: "seven-concepts:V"
  at: "2026-11-27T17:05:00+08:00"
status: stable
stale_after: 2027-01-31
sources:
  - id: mp-article
    url: "https://mp.weixin.qq.com/s/JkZM9s6tC_Wz5MKeYcccxw"
  - id: sand-blog
    url: "https://sand.ai/blog/magi-2/"
  - id: sand-preview
    url: "https://sand.ai/blog/magi-2-preview/"
  - id: sand-research
    url: "https://sand.ai/research"
  - id: sand-site
    url: "https://sand.ai/"
  - id: libtv-site
    url: "https://www.libtv.com/"
  - id: github-org
    url: "https://github.com/SandAI-org"
---

# MAGI-2 P0 核验记录（verification.md）

> **核验方法**：对 `mp-article` 中涉及**日期、数量、金额、排名、官方表态、普遍化陈述**的声明逐项交叉核验，优先官方一手源（sand.ai 博文/研究页/官网、LibTV 官网、GitHub 组织页），其次官方渠道宣发（LibTV 首发视频），再次产业媒体转述（搜狐/码荟）。
>
> **判定符号**：`✓ verified` = 有官方或官方渠道直接证据；`◐ verified（口径限定）` = 事实成立但需加限定词；`○ media` = 仅媒体同口径转述；`△ single-source` = 仅博文单源（含作者主观判断）。
>
> **本次核验的边界**：`platform.sand.ai` 被 WAF 拦截（HTTP 405）、`vidmuse.ai` 被 Cloudflare 拦截（403）、Artificial Analysis 榜单为客户端渲染——三者均**未直接核验**，涉及结论一律不升级为 verified。

## 核验结果总表

| # | 声明（对应 F） | 判定 | 证据源 | 备注 |
|---|---|------|-----------|------|
| 1 | MAGI-2 于「今天凌晨」发布（F-003/F-004） | ◐ verified（时区限定） | sand-blog（November 24, 2026）、sand-research | 官方按太平洋时间 11-24 发布；北京时间为 11-25 凌晨，与文章一致 |
| 2 | 480B 总参 / ~28B 激活 / 较 Preview 扩 4 倍以上（F-009/F-010） | ✓ verified | sand-blog §2 图表 | 原文 "more than 4× to 480B total parameters and ~28B active parameters" |
| 3 | 预训练 4T tokens、约 3 倍扩张（F-011） | ✓ verified | sand-blog §3 | "roughly 3× over Preview to 4T tokens" |
| 4 | 单次最多 20 个多模态素材（10 图 / 5 视频 / 5 音频）（F-012） | ✓ verified | sand-blog §1 | 原文 "up to 20 media items per native request（up to 10 images, 5 videos, and 5 audio clips）" |
| 5 | 最长 30 秒、1080p、25fps、原生音视频同步（F-013） | ✓ verified | sand-blog §1 | "up to 30 seconds at 1080p and 25 fps"、"native audio-video" |
| 6 | 六种画幅、时间线/分镜控制、局部编辑（F-014） | ✓ verified | sand-blog §1 | "six aspect ratios"、"precision timeline and shot-cut control"、"targeted editing" |
| 7 | 1080P 价格 0.5 元/秒（F-008） | ◐ verified（渠道口径） | LibTV 官网首页、LibTV 首发视频、产业媒体同口径 | 官方 API 定价页不可达；0.5 元/秒为刊例价口径，LibTV 前台另以「12 积分/秒」呈现 |
| 8 | 价格为 Seedance 2.5 的 1/10、便宜 90%（F-008） | ○ media | 产业媒体（码荟/搜狐）同口径转述 | 与「0.5 元/秒」推算一致（Seedance 2.5 刊例 5 元/秒量级）；无官方对照表 |
| 9 | 价格「远低于 Seedance 2.5 Flash」（F-008） | △ single-source（口径冲突） | 反证：LibTV 首页「SD2.5 单秒最低 0.16 元」 | 0.5 元/秒 > 0.16 元/秒；差异来自「刊例价 vs 年卡折算价」，文章未给可比口径 |
| 10 | MAGI-2 独家上线 LibTV（F-039） | ◐ verified（渠道限定） | libtv.com 首页「MAGI-2 独家首发」、LibTV 官方视频标题 | 应限定为国内首发；sand.ai 官网同时列国际侧 VidMuse「Official Partner」 |
| 11 | 接下来会开源 MAGI-2（F-040） | ◐ verified（计划态） | sand-blog §6 | 原文 "we will open-source MAGI-2 and publish a comprehensive technical report"，是计划不是既成事实 |
| 12 | MAGI-2 是「尺寸最大的视频模型」（F-009） | △ single-source | — | 无公开横向参数排名；480B 本身 verified，「最大」为作者判断 |
| 13 | 音频约 Seedance 2.0 水平（F-028） | △ single-source | — | 主观听感评价，无可量化基准 |
| 14 | 质量可达 Seedance 2.3 左右（F-007） | △ single-source | — | 作者盲测判断；官方自宣指标是 AA Elo 1150.3（见 #16），二者不可互相替代 |
| 15 | 作者去年 10 月写过 Sand.ai 的 GAGA-1（F-005） | △ single-source（未核到同名） | sand-research 研究页无 GAGA-1 条目 | 官方页可查到的是 daVinci-MAGIHuman 技术报告（2026-03）；不排除产品别名，标注待核 |
| 16 | AA Video Arena v2.1 Elo 998.5→1150.3（F-016） | ✓ verified（官方自宣） | sand-blog 首段图表 | 博文未提，为核验补充事实；属厂商自宣榜单成绩，非第三方复测 |
| 17 | LibTV 称「抽卡成功率超 90%」（F-043） | ◐ verified（渠道自述） | LibTV 官方首发视频简介 | 无测试方法/样本量，按渠道自宣引用 |
| 18 | MAGI-1 权重与推理代码开源、MAGI-2 Preview 仓库公开（F-045） | ✓ verified | sand-research、github.com/SandAI-org | MAGI-1 3.8k stars（2026-11-27 检索）；MAGI-2-preview 836 stars |

**统计**：18 项 P0 —— ✓ verified 7 项、◐ 口径限定 4 项、○ media 1 项、△ single-source 6 项；无「核心声明核验失败」，故 bundle `status: stable`（非 flagged）。

## 勘误四张清单

### ① 日期 / 版本表

| 项 | 博文口径 | 权威口径 | 处理 |
|---|---|---|---|
| 发布时间 | 「今天凌晨」（文发于 11-25 07:56） | 官方博文 November 24, 2026（太平洋时间） | 双口径并列：官方 11-24（PT）/ 北京时间 11-25 凌晨 |
| Preview 版本 | 未提 | MAGI-2 Preview 2026-08-05，~114B/~6B | 作为架构演进基线补入 01 |
| 开源版本 | 「接下来要直接开源」 | MAGI-1（2025-04-21）、MAGI-2-preview 已开源；MAGI-2 计划开源 | 区分「已开源」与「计划开源」 |

### ② 成效数字溯源表

| 数字 | 出处 | 溯源结论 |
|---|---|---|
| 480B / 28B / 4T | sand-blog §2–§3 | 官方一手，可引用 |
| +151.8 Elo / 1150.3 | sand-blog 首段 | 官方自宣，标注「厂商自宣，未经第三方复测」 |
| 22% 训练加速 / 23% 计算节省 | sand-blog §2 | 官方受控实验口径，非推理性能 |
| 0.5 元/秒 | 博文 + 产业媒体 + LibTV 前台积分价 | 刊例价口径，非最终账单价 |
| 抽卡成功率 >90% | LibTV 官方视频 | 渠道自述，无方法学 |

### ③ 口径对照表

| 口径 | 数值 | 适用场景 |
|---|---|---|
| MAGI-2 刊例价 | 0.5 元/秒（1080P） | 对外报价/成本估算 |
| MAGI-2 LibTV 积分价 | 12 积分/秒（限时） | 站内消费，需按积分汇率折算 |
| MAGI-2 年卡折算 | 最低 5 分钱/秒 | 促销打包价，非标准价 |
| Seedance 2.5 刊例 | 约 5 元/秒量级（据 1/10 反推） | 仅用于量级对比 |
| Seedance 2.5 Flash 活动价 | 0.16 元/秒（LibTV 首页） | 与 MAGI-2 刊例价不可直接比较 |

> **结论**：任何「便宜 90%」「远低于 Flash」的表述都必须绑定口径；教程正文统一使用「刊例价 0.5 元/秒」并注明促销价另计。

### ④ 引文逐字核对表

| 引文 | 官方原文 | 核对 |
|---|---|---|
| 20 个素材 | "supports omni-reference across images, video, and audio (up to 20 media items per native request)" | 一致（博文概括为「20 个素材」，未提 10/5/5 构成） |
| 30 秒 1080p | "generates up to 30 seconds of 1080p, 25 fps native audio-video" | 一致 |
| 开源计划 | "we will open-source MAGI-2 and publish a comprehensive technical report" | 一致（计划态） |
| 官方合作入口 | "Try on VidMuse / Official Partner" | 博文未提，属补充事实 |

## 无独立源 / 待核项

| 项 | 判定 | 说明 |
|---|---|---|
| GAGA-1 命名（F-005） | 待核 | 官方研究页无同名条目，仅有 daVinci-MAGIHuman；按作者回忆保留并标注 |
| 「尺寸最大」（F-009） | single-source | 无公开参数排名；改述为「已公开参数规模最大的视频模型之一（作者判断）」 |
| 「发布半年后仍无挑战者」（F-006） | single-source | 2 月→11 月约 9 个月，「半年」为约数 |
| 各 case 的观感结论（F-030~F-038） | single-source | 作者一手实测，无原始视频文件与参数，不可复现 |
| AA 榜单图生视频登顶（媒体称） | 未直接核验 | 榜单页为 CSR，抓取不到；仅记录「有媒体报道」，不写入结论 |

## 时效与复核建议

- 价格、榜单名次、开源状态为高漂移字段：`stale_after: 2027-01-31`。
- 复核触发条件：①MAGI-2 权重仓库上线；②`platform.sand.ai` 定价页可访问；③AA 榜单可抓取；④LibTV 首发期结束（促销价失效）。
