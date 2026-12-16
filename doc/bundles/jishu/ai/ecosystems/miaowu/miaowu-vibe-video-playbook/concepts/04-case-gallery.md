---
type: concept
title: 案例画廊：11 个样张的三维归档与参照边界
description: 官方教程站案例库的 11 个案例清单（分类 8/2/1）、题材/技术标签、提示词映射、录制格式分布（5 mp4 / 6 webm）与「原站限制嵌入」说明；给出当参照不当复制品的观察法
tags: [meoo, miaowu, vibe-video, case-gallery, reference]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T13:10:00+08:00"
status: draft
stale_after: "2027-05-17"
---

# 案例画廊：11 个样张的三维归档与参照边界

> 依据：`S4` `/examples` 渲染页（F-056–F-059）、`S6` 案例数据数组（F-014、F-016）。页面口径；11 个原作品外链已逐条请求核验（2026-12-16，11/11 HTTP 200；核验项 8 ✅；仅链路可达，不构成内容或授权背书）。

## 1. 11 个案例清单（F-057、F-016）

| # | id | 标题 | 定位标签 | 分类 | 原作品外链 | 录制格式 | 对应提示词 |
|:--:|---|---|---|---|---|---|---|
| 1 | `festival` | FEEL THE BEAT | 音乐节开场 | 发布会开场 | `dv5mc9uog7cs.events.meoo.com` | `.webm` | `festival` |
| 2 | `rocket` | 火箭一级，如何飞回来？ | 3D 科普 | 知识科普 | `g5pqmjwayi4k.meoo.fun` | `.mp4` | `rocket` |
| 3 | `product` | 让产品价值被看见 | 产品演示 | 产品介绍 | `t6s1hah9xdc0.events.meoo.com` | `.webm` | `product` |
| 4 | `llm` | 下一词宇宙 | 大模型科普 | 知识科普 | `ti1h2su6g2x5.events.meoo.com` | `.webm` | `llm` |
| 5 | `blackhole` | 黑洞不是洞 | 宇宙科普 | 知识科普 | `tp05gv9ie1e0.pre.meoo.zone` | `.mp4` | `blackhole` |
| 6 | `goosebumps` | 人为什么会起鸡皮疙瘩？ | 手绘科普 | 知识科普 | `w5aa4988nff7.events.meoo.com` | `.webm` | `goosebumps` |
| 7 | `blender` | 航空发动机，逐层解构 | 结构科普 | 知识科普 | `jipe2qlok8xr.meoo.run` | `.webm` | — |
| 8 | `moon` | 月球登陆器着陆 | 航天科普 | 知识科普 | `nw22bgg8lq3a.meoo.run` | `.mp4` | — |
| 9 | `roadster` | Tesla Roadster | 3D 演示 | 知识科普 | `owjty49egplg.meoo.run` | `.mp4` | — |
| 10 | `aether` | AI Foundation Lab | 产品动效 | 产品介绍 | `miwfjn80hvek.pre.meoo.zone` | `.webm` | — |
| 11 | `water` | 自来水厂工作原理 | 流程科普 | 知识科普 | `pxgdbnbwj8p3.meoo.pub` | `.mp4` | `water` |

- 分类计数：**知识科普 8 / 产品介绍 2 / 发布会开场 1**（F-012、F-056），与页面筛选条一致。
- 外链域名均在 Meoo 子域（`events.meoo.com` 5 个、`meoo.run` 3 个、`pre.meoo.zone` 2 个、`meoo.fun` 1 个、`meoo.pub` 1 个，F-016）；页面未给出每个案例的耗时、积分或制作过程（F-059）。
- 录制格式：`rocket` / `blackhole` / `water` / `moon` / `roadster` 为 `.mp4`，其余 6 个为 `.webm`；由站点脚本按 id 列表拼接 `./media/<id>.<ext>`（F-014），页面未说明转码方式。

## 2. 三个维度看案例（T-012）

### 2.1 按内容类型选参照

| 你要做的 | 先看这些案例 | 能学什么 |
|---|---|---|
| 知识科普（默认最多） | `rocket`、`llm`、`blackhole`、`goosebumps`、`blender`、`moon`、`roadster`、`water` | 三维原理演示、大模型概念可视化、手绘彩铅、Blender 结构拆解、流程科普 |
| 产品介绍/演示 | `product`、`aether` | 真实产品资料→完整演示；高级产品动效与品牌视觉 |
| 发布会/活动开场 | `festival` | 「字体、粒子与音乐」的现场视觉，可与 `festival` 提示词的 128 BPM 节奏对照 |

### 2.2 按技术标签选参照（F-059）

站点给出的标签直接点出做法：**3D 科普**（`rocket`）、**Blender 建模与发动机结构演示**（`blender`）、**Blender × Three.js 跑车动效**（`roadster`）、**三维场景与精细建模**（`moon`）、**手绘科普 + 生成素材结合**（`goosebumps`）、**高级产品动效与品牌视觉**（`aether`）、**流程科普**（`water`）、**大模型科普**（`llm`）、**宇宙科普**（`blackhole`）。

> 读法：技术标签反映「**代码/三维/手绘 + 生成素材**」的组合；站点 FAQ 同时把边界写清——代码动画不擅长真人实拍和复杂影视特效（F-064）。选案例时先确认你要的效果落在边界内。

### 2.3 按录制格式看信号

`.mp4` 与 `.webm` 并存（5 / 6，F-014），说明可交付的成片格式不止一种；但站点没有解释转换链路。对外引用时只陈述「案例成片存在两种格式」，不要推断平台内置转换能力（T-010 证据分层）。

## 3. 页面形态与嵌入限制（F-058）

- 卡片形态：「完整成片 点击播放」+「页内播放」+「原作品」外链；
- 页面声明：「案例原站限制网页嵌入，这里播放完整录制成片。点击『原作品』可直接访问原网页，体验动画交互与编辑功能。」
- 含义：**站点内播放的是录制成片**；要体验交互与编辑，必须打开原作品页面。

## 4. 使用案例的三条边界（T-011）

1. **版权**：页脚明确「案例版权归原作者所有」（F-008），案例只能当风格与结构参照，不复制具体作品；
2. **提示词映射**：7 个案例在提示词库中有对应 prompt（`festival`、`rocket`、`product`、`llm`、`blackhole`、`goosebumps`、`water`），其余 4 个（`blender`、`moon`、`roadster`、`aether`）无对应提示词——不要臆造它们的提示词；
3. **不把案例当能力证明**：案例是平台挑选的样张，站点未给成功率、制作耗时或成本（F-059、核验项 17 ❌）。

## 5. 案例与提示词的对照速查

| 看案例时想抄什么 | 去读哪条提示词 |
|---|---|
| 45 秒三维原理片的时间轴与镜头 | `rocket`（1,027 字符）→ [02](02-prompt-library.md) |
| 30 秒活动开场的节拍与录制要求 | `festival`（3,389 字符）→ [02](02-prompt-library.md) |
| 38 秒产品演示的内容绑定与交付 | `product`（7,439 字符）→ [03](03-content-binding-template.md) |
| 手绘彩铅风格与素材结合 | `goosebumps`（1,117 字符）+ `enhance`（45 字符）→ [02](02-prompt-library.md) |
| 流程科普 + 参考视频 | `water` → [02](02-prompt-library.md) |
