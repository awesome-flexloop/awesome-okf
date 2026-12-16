---
okf_version: "0.2"
type: bundle
title: "秒悟 Meoo 知识短片（Vibe 视频）制作指南：三档输入与分镜契约提示词"
description: 以微信公众号「秒悟Meoo」2026-11-17 教程文《B站爆火的知识短片，用 Meoo 就能做！（附提示词）》为唯一事实源，整理「知识类 Vibe 视频」的三档输入法（主题/参考/素材）、五段式提示词骨架（角色与目标/规格与交付/视觉与镜头/分镜时间轴/工程与验收）、片头片尾改造表与成本边界；平台入口、模型与素材能力经官方文档交叉核验，成本示例（64080 积分/约 0.66 元/秒）与活动条款为源文单源口径
tags: [meoo, miaowu, vibe-video, knowledge-video, prompt, storyboard, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:00:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T11:05:00+08:00"
status: flagged
stale_after: "2027-05-17"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/xxIj5FZDGpOLGEoI5_V2Cg
    title: B站爆火的知识短片，用 Meoo 就能做！（附提示词）（微信公众号「秒悟Meoo」，2026-11-17）
  - id: S2
    resource: https://docs.meoo.com/features/web-apps
    title: 网页应用搭建 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S4
    resource: https://docs.meoo.com/pricing
    title: 订阅套餐&积分说明 - Meoo 官方文档
  - id: S5
    resource: https://docs.meoo.com/features/asset-center
    title: Meoo 素材中心 - Meoo 官方文档
  - id: S6
    resource: https://docs.meoo.com/changelog
    title: 秒悟更新日志 - Meoo 官方文档
---

# 秒悟 Meoo 知识短片（Vibe 视频）制作指南：三档输入与分镜契约提示词

> ⚠️ **厂商自述与单源数据提示**：本束 `status: flagged`。源文为平台方官方公众号「秒悟Meoo」发布的教程文，存在利益相关性（文末设投稿活动，F-007、F-048）。唯一成本数字「1 分 36 秒 / 64080 积分 / 约 0.66 元/秒」为**源文单例自述、无独立出处**（核验项 10 唯一 ❌），请只当作**示例量级**，不要当行业基准或预算依据。
>
> **类型**：方法解读 + 证据分层（guide / method analysis）——`concepts/` 讲三档输入、提示词骨架、片头片尾、成本与落地清单，`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：源文只有 5 段示例提示词，没有可独立运行的安装步骤、代码或实测记录，两问可复现性判定均为否（见 [knowledge-map.md](references/knowledge-map.md) §5）。
> **主源**：`S1`（公众号「秒悟Meoo」2026-11-17 16:31 发布，约 15,026 字符 / 54 段 / 9 图）。
> **口径边界**：官方文档印证了「网页应用」入口、`Qwen4-Max` / `Kimi K3.1 Pro` 模型与素材中心；「极致模式」「录制成 WebM」在已取官方文档与更新日志中未见；「可编辑网页 + 成片 + 工程包」是示例提示词写给 AI 的要求，不是平台承诺；投稿活动截止 2026-11-30，已过期。

## 1. 这篇文章回答什么问题

源文把「知识类 Vibe 视频」定义为：**用自然语言驱动 AI 写代码，再把代码动画变成视频**（F-014）。作者给的入门路径是进入 Meoo 的「网页应用」直接描述需求（F-016），并演示三种做法：只给主题让 AI 发挥（F-018–F-025）、给参考图片与视频定风格（F-026–F-033）、结合素材制作补画面与声音（F-034–F-039）；随后扩展到片头片尾（F-040–F-044）、成本示例（F-045–F-047）与投稿活动（F-048–F-049）。

## 2. 本束章节结构

| 段 | 回答的问题 | 主要依据 | 篇章 |
|:--:|---|---|---|
| ① 概览 | 文章在讲什么？入口与模型是什么？ | F-001–F-017 | [00 一页概览](concepts/00-overview.md) |
| ② 三档输入 | 主题 / 参考 / 素材怎么选、材料怎么分工？ | F-018–F-039 | [01 三种输入方式](concepts/01-three-input-modes.md) |
| ③ 提示词解剖 | 提示词分哪五段？分镜表、模板绑定、交付契约怎么写？ | F-020–F-031、F-042–F-043；T-002–T-005、T-008 | [02 提示词解剖](concepts/02-prompt-anatomy.md) |
| ④ 片头片尾 | 怎么改成片头/片尾与 Logo 落版？ | F-040–F-044；T-007 | [03 片头与片尾](concepts/03-heads-and-tails.md) |
| ⑤ 成本与边界 | 花多少钱？哪些说法能信？活动还有效吗？ | F-009–F-012、F-045–F-052；T-006、T-010–T-012 | [04 成本与边界](concepts/04-cost-and-boundaries.md) |
| ⑥ 落地 | 怎么开始、怎么迭代、怎么验收？ | T-001–T-012 | [05 落地清单](concepts/05-adoption-checklist.md) |

方法与边界另见：[insights.md](insights.md)（I1–I5）、[patterns.md](patterns.md)（模式「分镜契约提示词」）、[references/knowledge-map.md](references/knowledge-map.md)（三层知识地图与迁移实践 M1–M4）。

## 3. 三句话先记住

1. **长提示词是验收契约，不是许愿**。源文示例把时长/分辨率/帧率、分镜时间轴、交付物与验收条款写全（F-022–F-024、F-030–F-031）；只写「做个科普短片，好看点」无法验收、只能凭感觉返工。
2. **三种方式 = 三档输入**。只给主题让 AI 发挥（F-018）、给参考与分镜对齐预期（F-026）、结合素材补风格（F-034）；源文建议按手头材料选档、不必一次准备齐（F-039）。
3. **能信到什么程度要分层**。网页应用、`Qwen4-Max` / `Kimi K3.1 Pro`、素材中心有官方文档印证（核验项 5、6、9 ✅）；「极致模式」「录制成 WebM」未见于已取官方文档（项 7、8 ⚠️）；「0.66 元/秒」无独立出处（项 10 ❌）；活动截止 2026-11-30 已过期（项 12）。

## 4. 读者路径

| 你是谁 | 建议路径 | 产出 |
|---|---|---|
| 快速判断值不值得读 | 本页 → [04 成本与边界](concepts/04-cost-and-boundaries.md) | 一页可信度判断 |
| 想把知识点做成短片 | [01 三种输入方式](concepts/01-three-input-modes.md) → [02 提示词解剖](concepts/02-prompt-anatomy.md) | 三档选档 + 五段骨架 + 分镜表 |
| 要做片头 / 片尾 / 品牌落版 | [03 片头与片尾](concepts/03-heads-and-tails.md) | 片头改造表 |
| 要评估成本或对外引用 | [04 成本与边界](concepts/04-cost-and-boundaries.md) → [verification.md](references/verification.md) | 成本估算模板 + 证据分层表 |
| 准备做第一个样片 | [05 落地清单](concepts/05-adoption-checklist.md) → [patterns.md](patterns.md) | 六步落地清单 + 可迁移模式 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方文档功能全景 | **上游事实源**：平台能力以它为准 |
| [miaowu-ai-support](../miaowu-ai-support/index.md) | AI 客服与工单升级 | 本束不涉及上线后求助 |
| [miaowu-miniprogram-launch-case](../miaowu-miniprogram-launch-case/index.md) | 小程序上线合规五段 | 本束不涉及发布审核 |
| [miaowu-software-delivery-case](../miaowu-software-delivery-case/index.md) | 用 AI 搭建平台改造软件交付分工 | 同属 Meoo 系列；该束管搭业务系统，本束管做视频内容 |
| [miaowu-dual-miniprogram](../miaowu-dual-miniprogram/index.md) | 同一小程序双渠道复刻 | 本束不涉及小程序跨端 |
| [miaowu-anxun-zhiyan-case](../miaowu-anxun-zhiyan-case/index.md) | 私有化案例的交付与知识萃取 | 本束不涉及私有化部署 |
| 本束 `miaowu-vibe-video-guide` | 用代码动画做知识短片与片头片尾的方法 | 把「知识类 Vibe 视频」拆成可核验事实、提示词骨架与迁移边界 |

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

- **成本单源**：「64080 积分 / 约 0.66 元/秒」仅见 `S1`，官方定价页未公开积分包单价；按 Pro 套餐换算约 ¥0.79/秒（编者反推，非官方口径）；核验项 10 判 ❌ → `status: flagged`。
- **平台能力与提示词要求混写**：「极致模式」「录制成 WebM」「可编辑网页 + 工程包」在已取官方文档未见（核验项 7、8、15 ⚠️），是示例提示词要求而非产品承诺。
- **效果与实测缺失**：全文无成片链接、无复现实验、无失败率与对比数据（F-012、F-051）。
- **时效已过**：投稿活动截止 2026-11-30（取证日 2026-12-16），不可当现行活动引用；`stale_after: 2027-05-17`（源文发布后 6 个月）。
- **外部素材授权不明**：示例 BGM 链接带 `auth_key`（凭证样式），B 站参考视频与 Logo 授权未声明（F-009、F-052）。
- **利益相关**：平台方官方公众号发布的教程文，文末引导投稿（F-007、F-048）。
- **复核优先项**：1、6、7、10（见 [verification.md](references/verification.md)）。
