---
okf_version: "0.2"
type: Concept
title: "harness 价值随模型能力变化：小模型上结论反转"
description: "Terminal-Bench 4 低档模型对照中原厂 harness 重新领先 5.1–6.7 分——harness 的好坏不是绝对属性，而是模型能力的函数。"
tags: [freehand, 模型选型, harness选型, Terminal-Bench, 评测, 能力边界]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
  - id: paper
    url: https://arxiv.org/abs/2612.02442
  - id: gh
    url: https://github.com/microsoft/FreeHand
  - id: source
    resource: /references/article-source.md
  - id: verify
    resource: /references/verification.md
---

# harness 价值随模型能力变化：小模型上结论反转

## 论文里最值得记住的一张表

前沿模型上 Freehand 全面领先。**换成同门的中低档模型，结论反过来**（F-080~F-083）。同样在 Terminal-Bench 4 上：

| 模型 | 原厂 Harness | 原厂得分 | Freehand 得分 | 差距 |
|---|---|---|---|---|
| GPT-6 Sol | Codex | **34.9%** | 29.2% | 原厂 +5.7 |
| Claude Sonnet 5.5 | Claude Code | **41.6%** | 34.9% | 原厂 +6.7 |
| DeepSeek V4.1 Flash | DeepSeek Harness | **28.9%** | 23.8% | 原厂 +5.1 |

三个低档模型上，第一方 harness 全部领先 5.1–6.7 分（F-083）。

论文与 README 的建议一致：Freehand 是给前沿模型设计的，用小模型时原厂 Harness 可能更合适（F-084）。

## 一个值得单独看的成本对照

得分更高的组合也可能更贵。GPT-6 Sol 跑同一批任务时（F-095）：

| 组合 | 平均得分 | 单任务 API 成本 |
|---|---|---|
| Codex | 34.9% | $2.42 |
| Freehand | 29.2% | $0.97 |

Freehand 便宜约 60%，但得分低 5.7 分。**便宜不等于更好**——如果任务目标是完成率，这 5.7 分的代价远高于省下的 1.45 美元。

## 这件事为什么重要

它把一个通常被当作绝对属性的判断，变成了**模型能力的函数**：

> harness 的好坏不再是绝对属性，而是模型能力的函数。

论文用 Sutton 的"苦涩的教训"作框架：写进系统的知识一开始帮忙，最终会被通用方法超越。作者的表述是预设对弱模型是拐杖、对前沿模型是笼子。

但对做选型的人，后面那层含义更硬：

- 你不能脱离模型谈 harness 选型。"Freehand 比 Claude Code 好"这句话，隐含前提是"搭配前沿模型"。
- **换模型可能让 harness 的排序反转**。同一个项目从 Sonnet 升级到 Opus，原来领先的 harness 未必还领先。
- 反过来，**模型升级会让原来拖累你的预设变成枷锁**。这意味着 harness 的复杂度预算应该随模型能力重新评估，而不是一次性定死。

## 论文自己的定位与后续方向

论文把这一现象作为中心假设的检验：预设规则的作用会随模型利用执行反馈的能力而变化。消融实验把准确率提升归因于"去掉规定的工作流与工具"，把进一步的省钱归因于"自管记忆"。

据第三方转述，论文列出的后续方向包括：探究"拐杖"与"笼子"发生逆转的关键能力边界、面向极简基础接口的模型后训练，以及把类似原则拓展到多智能体协作。

## 怎么用这张表（谨慎版）

在把它当作选型依据之前，先记住几条边界：

1. **全部为作者自报**。论文是未经同行评审的预印本，11 组设置与低档模型对照均未见独立复现（F-098）。
2. **数字随版本漂移**。v1→v2 八天内修订了成本幅度（49%→45%），作者数与页数亦有变化（F-017、F-007、F-008）。后续版本可能继续修订。
3. **基准覆盖面有限**。前沿模型对照覆盖 5 个基准 11 组设置；低档模型对照只给了 Terminal-Bench 4。
4. **项目处 alpha 阶段**，仓库仍在 0.1.x 预览版迭代。

## 延伸

- Freehand 到底交还了哪三类决定 → [交还模型的三类决定](01-decisions-returned-to-model.md)
- 源码级机制 → [运行时机制](02-runtime-mechanics.md)
- 无沙箱的兜底与适用前提 → [安全兜底与默认关闭项](03-safety-and-defaults.md)
- 相关主题：[通用 Agent 的 Coding Harness](../../../practice/coding-harness-general-purpose-agents/index.md)（Thoughtworks Radar 对 coding harness 复用与护栏的综述）
