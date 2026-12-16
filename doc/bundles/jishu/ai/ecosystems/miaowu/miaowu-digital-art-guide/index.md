---
okf_version: "0.2"
type: bundle
title: "秒悟 Meoo 数字艺术动画教程：三种输入方式与 p5.js 生成艺术提示词"
description: 以微信公众号「秒悟Meoo」2026-12-03 公开文章《小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）》为唯一事实源，拆出五种读法：三种输入方式（只给提示词 / 提示词+参考图 / 只给参考视频）、七段式提示词骨架（以《捕梦网》为样本）、可复现三件套（固定步长/固定种子/?t 定位截图）、零 UI 与避坑清单，以及「提示词要求 ≠ 平台承诺」的可信度分层；平台入口、上传附件与三个模型名经官方文档交叉核验，「极致模式」未获官方印证、文末抽奖活动已过期
tags: [meoo, miaowu, generative-art, digital-art, p5js, canvas, prompt, physics-animation, single-source, draft]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:50:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T12:10:00+08:00"
status: draft
stale_after: "2027-06-03"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/Vl52qpP0asa1Sec6a5g6Mg
    title: 小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）（微信公众号「秒悟Meoo」，2026-12-03）
  - id: S2
    resource: https://docs.meoo.com/features/web-apps
    title: 网页应用搭建 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S4
    resource: https://p5js.org/
    title: p5.js 官网
  - id: S5
    resource: https://www.npmjs.com/package/@types/p5
    title: "@types/p5 - npm"
---
# 秒悟 Meoo 数字艺术动画教程：三种输入方式与 p5.js 生成艺术提示词

> ⚠️ **口径提示**：本束 `status: draft`。源文是**平台方官方公众号发布的教程文**（存在利益相关性，文末设抽奖活动，F-012、F-043），且**没有给出任何成片链接、源码仓库、成功率或成本数据**（F-011、F-013）。四段提示词「能不能稳定生成想要的效果」本束无法回答——它只回答**这些提示词写了什么、为什么这样写、哪些是平台能力、哪些只是提示词要求**。
>
> **勘误式提醒**：「极致模式」未在已取 Meoo 官方文档（`S2`、`S3`）中出现（核验项 6 ⚠️），只能按「源文建议」引用，不得写成官方功能名；文末抽奖活动 12 月 10 日开奖，以 2026-12-16 复核**已过期**（核验项 10）。
>
> **类型**：方法解读 + 提示词样本分析（guide / method analysis）——`concepts/` 讲三种方式、提示词骨架、可复现做法与落地清单，`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：源文虽有 4 段完整提示词，但没有可独立运行的安装/代码/实测记录，且模型与平台界面会变化，两问可复现性判定见 [knowledge-map.md](references/knowledge-map.md) §5。
> **主源**：`S1`（公众号「秒悟Meoo」`gh_56db2b150d94`，2026-12-03 15:28 发布，约 14,613 字符 / 224 段 / 8 图 / 1 内嵌视频）。
> **性质声明**：源文是**平台方发布的教程文**，文末引导读者「用 Meoo 制作并发布一件数字艺术作品」投稿抽奖（F-043）；平台入口与上传附件能力由官方文档（`S2`）交叉核验，三个模型名由官方模型清单（`S3`）核验；p5.js 与 `@types/p5` 存在性由 `S4`、`S5` 核验。

## 1. 这篇文章回答什么问题

最近小红书被「数字艺术动画」刷屏（F-015）——源文把它简单定义为「用电脑、平板等数字工具创作的 p5.js 动画」（F-016），并主张：当数字艺术遇上 AI，哪怕没学过设计或编程，也能用 Meoo 实现（F-017）。

文章给出三种上手方式（F-018）：

- **方式一：只给提示词**——把脑海里的画面直接讲给 Meoo，第一次写先交代三件事：画面里有什么、它怎么动、碰一下会发生什么（F-019、F-020）；示例是完整七段式提示词《捕梦网》（F-021–F-028）。
- **方式二：提示词 + 参考图**——参考图说明画面长什么样，提示词交代想让哪里动起来（F-029、F-030）；三个例子分别演示「氛围参考」（《MoonFishing》）、「底图约束」（《Moonlight Garden》）与「参数化 + 避坑清单」（《琴上星河》）。
- **方式三：只给参考视频**——把喜欢的数字艺术作品视频发给 Meoo，说一句「帮我复刻这个数字艺术作品」，再在原对话框里一次只改一个元素（F-039–F-041）。

## 2. 五段结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 文章在讲什么？三种方式怎么选？ | F-001–F-018 | [00 一页概览](concepts/00-overview.md) |
| ② 三档输入 | 只给词 / 给图 / 给视频，分别怎么写？ | F-019、F-029–F-030、F-039–F-041 | [01 三种输入方式](concepts/01-three-ways.md) |
| ③ 提示词骨架 | 《捕梦网》的七段式怎么写？ | F-021–F-028 | [02 提示词解剖](concepts/02-prompt-anatomy.md) |
| ④ 参考驱动 | 参考图怎么用？参数、避坑与验收检查点怎么写？ | F-029–F-038 | [03 参考图与参数化](concepts/03-reference-driven.md) |
| ⑤ 可信度与边界 | 哪些是平台能力、哪些只是提示词要求？ | T-001–T-012、核验 18 项 | [04 边界与可信度](concepts/04-boundaries-and-trust.md) |
| ⑥ 落地 | 我是新手，第一步做什么？ | T-001–T-012 | [05 落地清单](concepts/05-adoption-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「生成艺术提示词契约」）、[references/knowledge-map.md](references/knowledge-map.md)（三层知识地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **三档输入 = 三种确定性来源**：只给词靠文字细化想象（F-019–F-020），给参考图锁住「长什么样」（F-030），给参考视频锁住「怎么动」（F-040）；参考图有两种用法——当氛围参考，或当底图要求像素还原、禁止重绘（F-033）。
2. **长提示词是规格书与验收契约**：四段完整提示词都有明确的运行方式、约束、参数与验收条款（F-027、F-038）；《琴上星河》甚至附了 6 条「避坑清单（本次返工教训，必读）」（F-037）——这些是**写给 AI 的要求**，不是平台功能。
3. **可复现靠三件套 + 禁止清单**：固定步长（`dt=1/60`，每帧最多补 6 步）、固定种子（`mulberry32`）、`?t=秒数` 定位截图（F-035）；再加上「零文字、零 UI」与逐项禁止清单（F-032、F-034），才能避免 AI 擅自加按钮、加标题、加装饰。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得读 | 本页 → [04 边界与可信度](concepts/04-boundaries-and-trust.md) | 一页可信度判断 |
| 没写过提示词的新手 | [01 三种输入方式](concepts/01-three-ways.md) → [05 落地清单](concepts/05-adoption-checklist.md) | 三问开场模板 + 五步入门路线 |
| 想把脑海里的画面做出来 | [02 提示词解剖](concepts/02-prompt-anatomy.md) | 七段式提示词骨架 |
| 手里已有参考图/参考视频 | [03 参考图与参数化](concepts/03-reference-driven.md) | 两种参考图用法 + 参数与避坑清单 |
| 想复用到其他工具/领域 | [patterns.md](patterns.md) → [knowledge-map.md](references/knowledge-map.md) | 可迁移模式与边界 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方文档功能全景 | **上游事实源**：Meoo 平台能力以它为准 |
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 知识短片（Vibe 视频）：分镜时间轴 + 模板变量 + 片头片尾 | 同为 Meoo 提示词教程；**它把代码动画录成短片，本束做实时交互的生成艺术作品** |
| [miaowu-anxun-zhiyan-case](../miaowu-anxun-zhiyan-case/index.md) | 一线安全巡检闭环案例 | 同为 Meoo 系列；它讲业务闭环，本束讲生成艺术创作 |
| [miaowu-software-delivery-case](../miaowu-software-delivery-case/index.md) | 用 Meoo 改造交付分工 | 它讲组织与人月，本束讲作品与提示词 |
| [miaowu-miniprogram-publish-guide](../miaowu-miniprogram-publish-guide/index.md) | 微信小程序发布指南 | 本束不涉及上线合规 |
| 本束 `miaowu-digital-art-guide` | 用提示词做 p5.js / Canvas 生成艺术动画 | 把「三种方式 + 四段提示词」拆成可核验事实、骨架与边界 |

## 6. 文档结构

```{toctree}
:maxdepth: 2

concepts/index
insights
patterns
references/index
log
```

## 7. 已知边界

- **无成片链接、无源码、无成功率**：全文没有给出作品链接、源码仓库或可访问 demo，也没有生成成功率、失败样例或耗时数据（F-011、F-013）→ 不能回答「效果好不好、一次能不能成」。
- **提示词要求 ≠ 平台承诺**：四段提示词里的「原生 P5JS」「React + Vite + p5.js 实例模式」「固定步长」「`?t=` 定位截图」「三层工程」都是**写给 AI 的交付要求**；官方文档（`S2`）印证的是入口与流程，没有承诺这些实现细节。
- **「极致模式」未获官方印证**：`S2`、`S3` 检索不到「极致模式」；`S3` 中的「极致」只出现在模型介绍文案（如「极致效率」），不是模式名（核验项 6 ⚠️）。
- **源文定义较窄**：源文把「数字艺术动画」说成「用电脑、平板等数字工具创作的 p5.js 动画」（F-016）；p5.js 只是创意编程库之一（`S4` 站点标题为 `p5.js`），数字艺术动画并不限于 p5.js（核验项 9 ⚠️）。
- **活动已过期**：文末抽奖 12 月 10 日开奖（F-044），以 2026-12-16 复核已过期，不可当现行活动引用。
- **参考图/视频授权未声明**：源文未说明参考图、参考视频的来源与授权，本束不复制任何图片（核验项 17 ⚠️）。
- **利益相关**：平台方官方公众号发布，文末引导用 Meoo 发布作品投稿（F-012、F-043）。
- **时态与复核**：`stale_after: 2027-06-03`（源文发布后约 6 个月）；复核优先项 1、5、6、10（见 [verification.md](references/verification.md)）。
