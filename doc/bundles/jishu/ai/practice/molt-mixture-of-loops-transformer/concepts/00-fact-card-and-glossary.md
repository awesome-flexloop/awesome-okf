---
type: concept
title: "00 · 事实卡与术语表"
description: "文章入口与论文身份的五 W 事实卡、「不是什么」边界清单，以及九个核心术语的最小解释"
tags: [molt, facts-card, glossary, boundary, source-limit]
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:30:00+08:00"
status: stable
stale_after: 2027-06-01
sources:
  - id: wx-molt-2026-11-28
    resource: https://mp.weixin.qq.com/s/k4Zvm4SqqL4gvK65w-PT3Q
    title: "字节跳动：重新思考Loop Transformer底层（微信公众号「亲爱的数据」）"
  - id: arxiv-2611-34923
    resource: https://arxiv.org/abs/2611.34923v1
    title: "Mixture-of-Loops Transformer（arXiv:2611.34923v1）"
---

# 00 · 事实卡与术语表

读架构论文的第一步不是归纳亮点，而是把「它是什么」和「它不是什么」分开摆好，再对齐术语。本页只登记可直证的事实；推断一律显式标注。

## 五个 W 事实卡

| 项 | 可直证口径 | 事实编号 |
|----|------------|----------|
| **入口文章** | 微信公众号「亲爱的数据」《字节跳动：重新思考Loop Transformer底层》，页面标注 2026-11-28、发布地浙江 | F-001、F-002 |
| **一手论文** | *Mixture-of-Loops Transformer*，arXiv:2611.34923v1，2026-11-25 18:58:53 UTC 提交 | F-009、F-010 |
| **Who** | Lianghui Zhu、Shijie Wang（Project Lead）、Xinggang Wang、Jinze Bai、Bo Wang、Xiang Bai；单位为华中科技大学、字节跳动 Seed、多伦多大学 | F-011～F-013 |
| **What** | 提出 MoLA 算子与 MoLT-R / MoLT-KV / U-MoLT 三种形态，把 KV 作为跨深度、跨循环复用的记忆 | F-024～F-036 |
| **Why** | 重新审视「循环之间该传什么」这一接口问题，推开循环模型的表达力—效率前沿 | F-005、F-019 |
| **Where** | 论文分类 cs.LG / cs.CL；代码地址 `https://github.com/hustvl/MoLT` | F-014、F-015 |

## 「不是什么」清单（教学重点）

| 常见误读 | 实际写了什么 |
|----------|--------------|
| 「这是字节跳动官方发布的新模型」 | 论文是三方合作的**架构研究预印本**，标题归因属媒体简化；署名单位含华科与多伦多大学（F-013） |
| 「本束转述了公众号全文」 | 该 URL 返回扫码拦截页，**正文未抓取**（F-008）；本束一手基准是论文 PDF，中文解读为二手（见 [信源清单](../references/source-manifest.md)） |
| 「1.7× 是训练提速」 | 1.7× 指**验证交叉熵的词元效率**，同实验 FLOPs 为基线 2.01×、时长 1.99×（F-040～F-041），详见 [05 篇](05-numbers-and-ledger.md) |
| 「推理延迟持平已在大规模验证」 | 延迟实测为约 113M 的 S 规模、单卡 H20、batch size 1（F-046、F-050），论文明确更大规模属开放问题（F-049） |
| 「代码已开源可复现」 | 论文结论段写「将发布完整实现」（F-016）；本束未核验仓库内容，不宣称可复现 |
| 「GLM-5.4 对比是论文结论」 | 该对照来自中文二手解读，数字为厂商口径（F-023），隔离在背景层，不进入本束结论 |

> 💡 **为什么先写「不是什么」**：本束有一条容易被忽略的证据缺口——入口文章正文不可得。把否定边界与肯定事实并排登记，读者后续看到「据公众号原文……」式转述时，才有一把校准尺。这是 [07 篇](07-transferable-pattern.md)「接口先于算子」的第 0 步：先审信源接口，再审技术接口。

## 术语表（新人先读）

| 术语 | 本束用法 | 最小解释 |
|------|----------|----------|
| Loop（循环） | 共享权重的网络层被重复执行的一轮前向 | 同一组参数跑 N 遍，用计算深度换参数效率 |
| Loop residual | 把上一轮**最终状态**塞进下一轮残差流 | 传统反馈接口；本束称「传隐藏状态」 |
| KV | Attention 中由输入投影出的 Key / Value 对 | 本是「当前词元可读的历史内容」，MoLT 把它复用为跨循环记忆 |
| MoLA | Mixture-of-Loops Attention | 一个 softmax 内联合读 sequence KV 与 depth KV（F-024） |
| sequence KV | 沿词元位置提供上下文的 KV | 回答「前面说了什么」 |
| depth KV | 当前词元在不同层/循环留下的 KV | 回答「这个位置自己算到哪一步了」 |
| Embedding restart | 每轮循环重新从词元嵌入出发 | 不承接上一轮残差（F-028） |
| Strict prefix (`j < t`) | 跨循环记忆只读更早位置，排除当前位置 | 与 embedding restart 一起消除同位置跨循环依赖（F-029～F-030） |
| Loop Forcing | 每轮都挂预测损失、并行训练反馈轮 | 类比 teacher forcing，把 T 步串行压成 N 次并行遍历（F-031） |
| MoL / MoL-Hybrid | 单遍解码 / 并行预填充 + 单遍解码 | 生成时只穿过共享堆叠一次（F-033～F-034） |
| Cross-only decoder | 纯交叉注意力解码器 | 不参与编码器反馈，也不依赖其他位置的解码器状态（F-035） |

> 术语「锚点束」「G1/G4」「toctree」属本知识库内部记号，非论文概念；`锚点束` 指目录直挂 `concepts/examples/references` 即计 1 束的计束规则。

完整逐条事实见 [F-001～F-056 事实清单](../references/facts.md)。
