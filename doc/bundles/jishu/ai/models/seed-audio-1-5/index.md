---
okf_version: "0.2"
type: bundle
title: "Seed Audio 1.5：看懂画面、分得出轨的音频创作模型"
description: "字节跳动 Seed Audio 1.5 深度教程——全模态参考（含视频）、指令级分轨、6 分钟长时生成与全要素时间戳、30 语种视频翻配的机制拆解，附现行 1.0 接口契约、价格口径与 14 项 P0 核验"
tags: [seed-audio-1-5, bytedance-seed, volcengine, audio-generation, dubbing, stem-separation, okf]
generated:
  by: "seven-concepts:E"
  at: "2026-12-01T12:40:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-01T12:55:00+08:00"
status: stable
stale_after: 2027-01-31
sources:
  - id: article-source
    resource: /references/article-source.md
  - id: mp-huo
    url: "https://mp.weixin.qq.com/s/uwwYZN_zCVQyOt0Y9pEZwA"
  - id: seed-blog
    url: "https://seed.bytedance.com/zh/blog/%E4%BB%8E%E9%9F%B3%E9%A2%91%E5%88%9B%E4%BD%9C%E8%B5%B0%E5%90%91%E4%B8%93%E4%B8%9A%E7%94%9F%E4%BA%A7-seed-audio-1-5-%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83"
  - id: seed-blog-1-0
    url: "https://research.doubao.com/zh/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model"
  - id: volc-api
    url: "https://www.volcengine.com/docs/doubao-voice/audio-generation-http"
  - id: fal-news
    url: "https://news.the9.pro/p/bytedances-seed-audio-1-5-dubs-a-video-into-30-languages-10252"
---

# Seed Audio 1.5：看懂画面、分得出轨的音频创作模型

> 由微信公众号「火山引擎」文《Seed Audio 1.5：看懂画面，更懂配音》（2026-11-30 15:04）转化，并经字节跳动 Seed 官方博客同文、Seed Audio 1.0 官方博客、火山引擎音频生成 API 文档、第三方英文报道交叉核验。**厂商自宣、官方规格、客户自述、媒体转述、本束推导五类信息全程分层呈现。**

## 一句话

Seed Audio 1.5 是字节跳动 Seed 团队 2026-11-30 发布的音频创作模型：输入从文本/音频/图片扩展到**含视频的全模态**，输出从一条成品混音变成**可按指令拆分与重组的多轨工程**，单次时长从约 2 分钟拉到 6 分钟，并支持 **30 种目标语言的视频翻配**。三项升级分别拆掉了「输入侧表达力」「输出侧可编辑性」「规模侧一致性」三个约束。

## 内容导航

### 概念教程（concepts）

- [概览：从「会说」到「会交付」的三级跳](concepts/00-overview.md)
- [统一条件空间：三模态为什么必须在同一条时间轴上对齐](concepts/01-unified-condition-space.md)
- [任务谱系与评测口径：T2A/TA2A/TV2A/TAV2A 到底在测什么](concepts/02-task-taxonomy-and-eval.md)
- [指令级分轨：把「后期工序」内化成生成约束](concepts/03-instruction-level-stems.md)
- [长时生成与全要素时间戳：6 分钟里要同时守住什么](concepts/04-long-form-and-timestamps.md)
- [视频翻配：30 种目标语言背后，难的不是翻译](concepts/05-dubbing-and-multilingual.md)
- [生产落地手册：从需求到 prompt 与验收（非官方推导）](concepts/06-production-playbook.md)
- [接口现状、定价与生态路线图：今天到底能用什么](concepts/07-api-and-ecosystem.md)

### 参考资料（references）

- [参考资料索引](references/index.md)
- [博文事实清单（F-001~F-066）](references/article-source.md)
- [P0 核验记录与勘误](references/verification.md)
- [知识地图与四条洞察](references/knowledge-map.md)

## 关键数字速览

| 指标 | 数值 | 口径 |
|------|------|------|
| 发布 | 2026-11-30 15:04（+08:00） | 官方 |
| 单次最长时长 | 6 分钟（前代约 2 分钟） | 官方 |
| 参考音频 | ≤6 段 | 官方 |
| 参考模态 | 文本 / 音频 / 视频，任意组合 | 官方 |
| 分轨 | 人声、音效、环境声；可按角色/类别/组合拆分 | 官方 |
| 时间戳覆盖 | 语音、音乐、音效、环境声全要素 | 官方 |
| 翻配语种 | 30 种目标语言（图内 31 个区域标签） | 官方 |
| 已接入应用 | 即梦、剪映、LibTV、TapNow、芒果灵创、北影研究院、跳跃视界 | 官方渠道 |
| 纯人声分轨可用率 | >96% | 厂商自述 |
| 时间戳可用率 / 优良率 | >85% / >73%（四任务） | 厂商自述 |
| 翻配对比 11Labs（整体 MOS） | 1.73 vs 1.49（英→多语） | 厂商自述 / 第三方转写 |
| **官方 API 状态（2026-12-01）** | **未上线**：文档 `model` 仍只列 `seed-audio-1.0` | 官方文档 |

> ⚠ **时效与口径提示**：①「API 本周上线」是 11-30 的官方口径，媒体称「计划 12 月 2 日上线」，但**截至 2026-12-01 官方文档仍只列 1.0**，故本束按「未上线」处理，`stale_after: 2027-01-31` 前请自行复核；②「30 种语种」为官方口径，图内区域标签实为 31 个（西班牙语在欧、美各一次）；③所有可用率/MOS/CMOS 数字均为**厂商主观自测 + 单源**，不可作绝对质量承诺；④价格三口径（即梦会员折算、fal 美元端点价、竞品对照）互不换算。

## 已知边界

- **不设 `examples/`**：1.5 API 未上线、原文无可复现的调用流程、无 prompt 全文与输出文件，操作可复现性两问均否（判定过程见 [知识地图](references/knowledge-map.md)）。
- **1.0 政策不等于 1.5 能力**：现行文档只覆盖 `seed-audio-1.0`（120 秒上限、≤3 段参考音频、图音互斥、无分轨）。任何「1.5 接入代码」在当前时点都不成立。
- **项目主页未直接核验**：`seed.bytedance.com/seedaudio1_5` 为前端渲染，抓取仅得导航骨架。
- **客户引语取自图内文字**：LibTV / TapNow / 芒果灵创 / 北影研究院 / 跳跃视界五条引语来自公众号滑动图片，非正文，按 `customer_claim` 标注。
- **评测图无原始数据**：TV2A/TAV2A 可用率 98%~99% 为柱状图目视读数，已降级 `chart-read`，正文不作精确引用。

## 主题关联

| 关联束 | 关系 | 分工 |
|---|---|---|
| [AudioX-Turbo 极速音频生成](../audiox-turbo/index.md) | 同域开源对照 | AudioX-Turbo 是 Anything-to-Audio 开源框架（4 步推理、6 类任务统一），走自托管路线；本束走闭源商用模型的产品化路径 |
| [MAGI-2：480B 原生音视频生成模型](../magi-2/index.md) | 路线对照 | MAGI-2 让视频与音频一次同时生成；本束接管**已有**画面。前者省流程，后者省重拍 |
| [MaineCoon 实时音视频基础模型](../mainecoon/index.md) | 实时性对照 | MaineCoon 面向流式对话；本束面向离线成片交付 |
| [LibTV AI 短剧创作工具](../../products/libtv-shortdrama/index.md) | 分发平台 | LibTV 是 1.5 首批接入平台之一，其客户引语见 F-054 |

## 主要史实

- 1.0 于 2026-07-20 发布，用**通用声学编码器**把各类音频要素映射到统一声学表征，时间控制精度 100ms、单次约 2 分钟、20+ 语种（F-037 ~ F-042）。
- 1.0 博客「写在最后」提出的三个方向（视频参考、长音频、分轨）在 1.5 中逐条交付（F-045 → F-004、F-006、F-007）——**这是一次可验证的路线图兑现**，也是本束最重要的一条洞察（见 [I-1](references/knowledge-map.md)）。
- 1.5 的技术主线是**把三种表征对齐到同一根时间轴**：视频定时刻、文本补语义、音频定身份（F-018 ~ F-021）。
- 分轨不是 stem separation，而是**带文本指令的条件取样**，门槛在重组时的音色/位置/响度/空间四不变量（F-023 ~ F-025）。
- 官方自认四项局限：长时复杂音频的指令遗漏、低资源语种韵律、分轨声音泄漏、复杂时间戳遵循（F-035）。

```{toctree}
:maxdepth: 2

concepts/index
references/index
log
```
