---
okf_version: "0.2"
type: bundle
title: "MAGI-2：480B 原生音视频生成模型"
description: "Sand.ai MAGI-2 深度教程——480B 总参 / 28B 激活的 Multi-Head Latent MoE、30 秒 1080p 原生音视频、20 素材 omni-reference、对齐税与 0.5 元/秒定价的完整拆解"
tags: [magi-2, sand-ai, video-generation, moe, libtv, okf]
generated:
  by: "seven-concepts:E"
  at: "2026-11-27T17:45:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-11-27T17:55:00+08:00"
status: stable
stale_after: 2027-01-31
sources:
  - id: article-source
    resource: /references/article-source.md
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

# MAGI-2：480B 原生音视频生成模型

> 由数字生命卡兹克公众号文《AI视频模型也终于迎来了斩杀线，它的名字，叫MAGI-2。》（2026-11-25）转化，并经 Sand.ai 官方发布博文、官方研究页、官网、LibTV 官网与 GitHub 组织页交叉核验。作者主观观感、厂商自宣指标、官方规格三类信息全程分层呈现。

## 一句话

MAGI-2 是 Sand.ai 于 2026 年 11 月发布的 **480B 参数视频生成模型**：总参 480B、激活约 28B，单次可生成 30 秒 1080p/25fps 的原生音视频，支持最多 20 个图/视/音参考素材、精确时间线与局部编辑，1080P 刊例价 0.5 元/秒，国内由 LibTV 独家首发。

## 内容导航

### 概念教程（concepts）

- [概览：480B 稀疏视频模型为何被称作斩杀线](concepts/00-overview.md)
- [架构：480B 视频模型如何被训练出来](concepts/01-architecture.md)
- [能力边界：30 秒、20 素材与时间线控制](concepts/02-capabilities.md)
- [涌现与边界：数独、叙事补全与对齐税](concepts/03-emergence-and-limits.md)
- [提示词工艺：七个 case 的结构拆解](concepts/04-prompt-craft.md)
- [市场、定价与开源：0.5 元/秒背后的账](concepts/05-market-and-pricing.md)

### 参考资料（references）

- [参考资料索引](references/index.md)
- [博文事实清单（F-001~F-045）](references/article-source.md)
- [P0 核验记录与勘误](references/verification.md)
- [知识地图与洞察](references/knowledge-map.md)

## 关键数字速览

| 指标 | 数值 | 口径 |
|------|------|------|
| 官方发布 | 2026-11-24（PT）/ 11-25 凌晨（北京） | 官方 |
| 总参数 / 激活 | 480B / ~28B | 官方 |
| 预训练数据 | 4T tokens | 官方 |
| 最长时长 | 30 秒 @ 1080p / 25fps | 官方 |
| 参考素材 | ≤20（10 图 + 5 视频 + 5 音频） | 官方 |
| AA Video Arena v2.1 | Elo 1150.3（+151.8） | 厂商自宣 |
| 定价 | 0.5 元/秒（1080P 刊例价） | 渠道/媒体口径 |
| 国内首发 | LibTV 独家 | 官方渠道 |
| 国际入口 | VidMuse（Official Partner） | 官网 |
| 开源 | MAGI-1/Preview 已开源；MAGI-2 计划开源 | 官方 |

> ⚠ **时效与口径提示**：①价格、榜单名次、开源状态为高漂移信息，`stale_after: 2027-01-31`；②「0.5 元/秒」为刊例价，LibTV 前台另有积分价与年卡/月卡促销折算价，不可跨口径比较；③「独家」指国内首发期渠道，官网同时列出国际入口 VidMuse；④官方 API 定价页（platform.sand.ai）与 VidMuse 页面本次被 WAF/Cloudflare 拦截，未直接核验。

## 已知边界

- **不设 examples/**：博文只给提示词，无 API 参数、账号与可复现流程；操作可复现性两问均否（见 [knowledge-map](references/knowledge-map.md)）。
- **作者实测不可复现**：所有 case 观感为单源观察，无原始视频、种子与参数。
- **未直接核验项**：AA 榜单页面（客户端渲染）、platform.sand.ai（405）、vidmuse.ai（403）、产业媒体直达 URL（检索快照未保留）。
- **待核项**：作者提到的前代「GAGA-1」未在官方研究页检索到同名条目（官方页为 daVinci-MAGIHuman），保留并标注。

## 主题关联

| 关联束 | 关系 | 分工 |
|---|---|---|
| [LibTV AI 短剧创作工具](../../products/libtv-shortdrama/index.md) | 分发平台 | LibTV 是 MAGI-2 国内独家首发渠道；该束讲平台工作流，本束讲模型本身 |
| [Odyssey-3 基础世界模型](../odyssey3/index.md) | 同期视频/世界模型 | Odyssey-3 走「可走进的世界」，MAGI-2 走「长镜头成片」，同属 2026 下半年视频生成前沿 |
| [AudioX-Turbo 极速音频生成](../audiox-turbo/index.md) | 音频补位 | MAGI-2 音频偏弱，需要高质量配音/音效时可对照音频生成方案 |
| [Doubao Seedream 5.5](../../frameworks/ai-agent/doubao-seedream-5-5/index.md) | 图像侧参考 | 多素材工作流中的参考图生产，可与本束的 20 素材配额配合使用 |

## 主要史实

- Sand.ai 的 MAGI 系列从 MAGI-1（2025-04 开源，自回归分块）→ MAGI-2 Preview（2026-08，114B/6B，验证 Multi-Head Latent MoE）→ MAGI-2（2026-11，480B/28B，4T tokens）（F-015、F-045）。
- MAGI-2 是「单流 Transformer + 稀疏 MoE + 系统协同 + 不过滤数据」四条路线同时到位的结果（F-017~F-022）。
- 官方主动披露「对齐税」：后训练提升画面，但压制预训练涌现的推理/叙事/跨语能力（F-025）。

```{toctree}
:maxdepth: 2

concepts/index
references/index
log
```
