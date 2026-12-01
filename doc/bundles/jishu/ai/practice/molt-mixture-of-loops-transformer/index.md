---
okf_version: "0.2"
type: bundle
title: "MoLT 教程：循环之间该传什么"
description: "基于 arXiv:2611.34923v1 论文全文与公开解读的 OKF 知识包——MoLA 的 KV 记忆、MoLT-R/MoLT-KV/U-MoLT 三形态、Loop Forcing 与单遍 MoL 解码、实验数字分账、证据边界，以及「接口先于算子」可迁移模式"
tags: [molt, looped-transformer, kv-memory, mola, loop-forcing, mol-decoding, u-molt, olmo3, qwen3-5, token-efficiency, okf-wiki]
route: chaptered-summary
derivation: original-synthesis
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:30:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-01T12:00:00+08:00"
status: stable
stale_after: 2027-06-01
sources:
  - id: wx-molt-2026-11-28
    resource: https://mp.weixin.qq.com/s/k4Zvm4SqqL4gvK65w-PT3Q
    title: "字节跳动：重新思考Loop Transformer底层（微信公众号「亲爱的数据」，2026-11-28）"
  - id: arxiv-2611-34923
    resource: https://arxiv.org/abs/2611.34923v1
    title: "Mixture-of-Loops Transformer（arXiv:2611.34923v1，2026-11-25）"
  - id: xtechcon-molt-2026-11-26
    resource: https://www.x-techcon.com/article/212815.html
    title: "字节 Mixture-of-Loops Transformer：让循环 Transformer 推理持平标准模型且词元效率达 1.7×（科技区角/机智流，2026-11-26）"
  - id: agihunt-molt
    resource: https://agihunt.info/en/papers/2611.34923
    title: "MoLT: Passing KV Instead of Residuals Cuts Looped Transformer Decoding to Non-Looped Latency（批判性解读）"
  - id: molt-repo
    resource: https://github.com/hustvl/MoLT
    title: "hustvl/MoLT 开源仓库（论文所列代码地址）"
---

# MoLT 教程：循环之间该传什么

> ⚠️ **证据边界（先读）**：本束的入口是一篇微信公众号文章，但该 URL 在非微信客户端返回「微信扫一扫可打开此内容」拦截页，**正文全文未能抓取**（F-008）。本束可直证的一手材料是 arXiv:2611.34923v1 **论文 PDF 全文**与官方摘要；中文详实解读与批判性解读为二手。凡技术机制与数字，一律标注其实际出处，**不把二手解读称为「公众号原文」**。
>
> ⚠️ **预印本边界**：论文为 2026-11-25 提交的 v1 预印本，未经同行评议；结论段写明「将发布完整实现」（F-016）。本束不宣称代码已可复现、不宣称结论已被独立复现。
>
> ⚠️ **性质声明**：本束是公开资料经七概念 `R→I→E→V→A→C` 编排的**教学化原创综合**（`derivation: original-synthesis`），不是论文复现实验、不是模型选型建议、不是「字节跳动官方技术说明」。标题中的厂商归因属媒体简化，论文署名单位为华中科技大学、字节跳动 Seed 与多伦多大学（F-013）。
>
> ⚠️ **时效**：核验于 2026-12-01，`stale_after: 2027-06-01`。架构与数字随后续版本可能变化，复核要点见 [log.md](log.md)。

## 一句话问题

标准 Transformer 一次前向每层只执行一次；循环 Transformer 让同一组共享权重的层反复跑多轮。此前的研究多问「哪些层该循环、循环几次」，而这篇论文问的是更底层的接口问题：**相邻两轮循环之间，究竟应该传递什么？**（F-004～F-006）

传统答案是传隐藏状态（残差流）。MoLT 的答案是传 **Attention 里已经算好的键和值（KV）**，把它们当作跨深度、跨循环可选择性复用的记忆。接口一换，计算依赖关系随之改变，训练与推理的执行方式也被改写。

## 阅读路径

| 想弄明白什么 | 对应文档 |
|--------------|----------|
| 这篇文章与论文分别是什么、不是什么；术语怎么对齐 | [00 · 事实卡与术语表](concepts/00-fact-card-and-glossary.md) |
| 残差循环为什么撞墙、前人试过哪些办法 | [01 · 两堵墙与工作谱系](concepts/01-two-walls-and-lineage.md) |
| MoLA 如何用一个 softmax 同时读两类 KV | [02 · MoLA：把 KV 当记忆](concepts/02-mola-kv-memory.md) |
| MoLT-R / MoLT-KV / U-MoLT 三者差在哪 | [03 · 三种形态对照](concepts/03-three-variants.md) |
| 训练怎么并行、解码怎么只跑一遍 | [04 · Loop Forcing 与 MoL 解码](concepts/04-loop-forcing-and-decoding.md) |
| 那些数字到底说明了什么、没说明什么 | [05 · 实验数字分账](concepts/05-numbers-and-ledger.md) |
| 结论能推到多远、哪里还没验证 | [06 · 局限与证据边界](concepts/06-limits-and-boundary.md) |
| 下次读同类论文怎么复用 | [07 · 可迁移模式「接口先于算子」](concepts/07-transferable-pattern.md) |

- **事实底座**：F-001～F-056 共 **56 条**逐条挂信源的客观陈述，见 [事实清单](references/facts.md)
- **Concepts（8 篇）**：事实层 → 机制层 → 训练解码层 → 数字层 → 边界层 → 方法论层
- **Examples（2 篇）**：纸面判读演练与数字分账练习，**教学练习，非运行实测**
- **References（3 篇）**：事实清单、[信源清单](references/source-manifest.md)、[P0 核验与四视角对抗审查](references/verification.md)
- 编排链路、质量门 G1～G4 与 V 门自检记录均登记于 [verification.md](references/verification.md)

## 核心结论速览

1. **瓶颈在接口，不在算子**：表达力稀释与推理串行这两堵墙，共同根因是「循环之间默认传上一轮最终状态」这一接口约定（I-1，F-018～F-019）。改循环层数或次数动不了这个根。
2. **词元效率不等于算力效率**：1.7× 验证 CE 词元效率与 2.01× 训练 FLOPs、1.99× 墙钟时间同时成立（I-2，F-040～F-041）。任何「快了 N 倍」的说法都必须先说清是哪一列账。
3. **解耦是第二次杠杆**：把「构建记忆」与「读出预测」物理拆到编码器与纯交叉解码器，才让单遍解码在几乎不损质量的前提下把延迟拉回非循环模型（I-3，F-035～F-036、F-046）。

## 主题关联

- [TokenEconomizer 经验驱动的黑盒成本控制](../tokeneconomizer-experience-cost-control/index.md)：同为「论文 + 多信源 → OKF 教程」的四信源转化束，可对照其 P0 核验与四视角对抗审查的组织方式。
- [Designer-RSI 程序记忆](../designer-rsi-procedural-memory/index.md)：同为「微信博文 + arXiv 全文核验」束，可对照其单源降级处理。
- [Apple 健康 AI 使用研究教程](../apple-health-ai-usage-study/index.md)：同族七概念 `R→I→E→A→V` 转化束，本束的链路与质量门自检格式沿用之。
- [AI 工程方法论](../ai-engineering-methodology/index.md)：[07 篇](concepts/07-transferable-pattern.md) 的模式可并入其方法论谱系。
- [模型能力与多模态](../../models/index.md)：本束讨论的是**注意力 KV 的跨循环复用机制**，属架构与工程实践，故归 `practice/` 而非 `models/`。

## 变更记录

见 [log.md](log.md)。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```
