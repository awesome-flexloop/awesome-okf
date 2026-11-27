---
okf_version: "0.2"
type: Concept
title: "架构：480B 视频模型如何被训练出来"
description: "单流 Transformer 与 Multi-Head Latent MoE、Head Parallel 通信解耦、MagiFSDP/MagiMoE/MagiMuon 训练栈、4T tokens 数据管线与后训练两级放大"
tags: [magi-2, architecture, moe, head-parallel, training]
generated:
  by: "seven-concepts:E"
  at: "2026-11-27T17:15:00+08:00"
status: stable
stale_after: 2027-01-31
sources:
  - id: article-source
    resource: /references/article-source.md
  - id: sand-blog
    url: "https://sand.ai/blog/magi-2/"
  - id: sand-preview
    url: "https://sand.ai/blog/magi-2-preview/"
---

# 架构：480B 视频模型如何被训练出来

> 本概念对应事实：F-010、F-011、F-015、F-017~F-023。全部为官方博文口径；官方尚未发布完整技术报告，架构细节以其后续报告为准。

## 学习目标

- 理解「总参 480B、激活 28B」意味着什么，以及为什么它不是「480B 全都跑一遍」。
- 说清 Head Parallel 解决了传统 Expert Parallel 的哪个具体问题。
- 知道 4T tokens 数据管线与「不过度过滤」的策略为什么影响成品质量。
- 理解后训练的「RL 提质感 + 潜空间上采样回注参考图」两级结构。

## 1. 起点：为什么不是把 MAGI-1 直接放大

MAGI-1 走的是自回归分块（autoregressive chunking）路线，天然支持流式生成与续写；但把分块自回归、统一音视频建模、百 B 级分布式训练三者叠在一起，系统变量会迅速失控。MAGI-2 因此退回更简单的起点：**单流 Transformer**——文本、视频、音频 token 放进同一条连续序列，让运动、口型、声学在同一注意力场里一起演化（F-017）。

MAGI-2 Preview（2026-08）先在这个单流骨架上验证 Multi-Head Latent MoE，做到 ~114B 总参 / ~6B 激活；MAGI-2 再把它扩到 480B / 28B（F-010、F-015）。

## 2. Multi-Head Latent MoE：把 token 切成独立 head

传统 MoE 的流程是「先路由、再分发」：每个 token 动态选 top-k 专家，然后把完整 token 跨设备发送。问题在于：

- 通信量随 top-k 线性增长；
- 每台设备分到的 token 数随路由结果波动；
- 在多模态序列（视频 token 长、音频 token 短、参考图又是另一分布）里，这种波动被放大，产生长尾设备、流水线气泡与显存尖峰。

Multi-Head Latent MoE 的做法是把每个 token 拆成若干独立 head，每个 head 有自己的 router 与专家池。于是可以**先按 head 归属做静态的激活切片交换，再在本地做数据相关的 top-k 路由**（F-018）。跨设备通信量变成固定的 `N · H_latent`，与 top-k 无关；路由抖动被关在单机内部。

```mermaid
flowchart TB
    subgraph OLD["传统 MoE：先路由后分发"]
        T1["token"] --> R1["动态 top-8 路由"]
        R1 --> C1["跨设备 all-to-all<br/>通信量随 top-k 增长"]
        C1 --> G1["专家计算"]
    end
    subgraph NEW["Multi-Head Latent MoE：先静态交换后本地路由"]
        T2["token 拆分为多 head"] --> S2["按 head 归属静态交换切片<br/>形状固定"]
        S2 --> R2["本地 top-8 路由"]
        R2 --> G2["本地专家计算"]
    end
```

官方给出的收益是：在同等总 FLOPs、各自最优配置下，480B 预训练比 LatentMoE 快约 22%（F-019）；受控消融中，8-head 版本在相同参数预算下验证损失低于 Standard MoE、略优于 LatentMoE，等效少用约 23% 计算量（F-020）。

> 注意：22% 与 23% 都是**训练侧**指标，不是推理速度，也不是「比别家模型快 22%」。

## 3. 训练栈：三个「Magi」各管一段

| 组件 | 作用 | 证据 |
|---|---|---|
| Head Parallel | 静态 head 切片交换，通信与 top-k 解耦 | F-018 |
| MagiFSDP | 解耦静态节点间切片交换与分片专家参数/梯度/优化器状态 | F-019 |
| MagiMoE | 优化每层数千个窄专家的本地执行，重叠共享专家计算、激活重算与权重梯度通信 | F-019 |
| MagiMuon | 把 Muon 优化器扩展到分片专家矩阵 | F-019 |

一句话：**Head Parallel 管「怎么换」，MagiFSDP 管「怎么存」，MagiMoE 管「怎么算」，MagiMuon 管「怎么更新」**。四者缺一，480B 都跑不出可用吞吐。

## 4. 数据：4T tokens 与「不筛掉难的」

- 规模：三周内完成约 10 亿样本、4T tokens 的标注，平均每样本约 4k tokens（F-021）。
- 策略：**刻意不做强美学过滤**，保留多人互动、快切、屏显文字、密集环境声（F-022）。
- 结果：官方称在 480B × 4T 规模下，多指、运动崩坏这类小模型需要大量后训练修补的结构性问题，在预训练阶段就大幅消退（F-022 上下文）。

这条经验值得单独记住：**当容量足够大时，过滤数据等于把难题留给后训练**。MAGI-2 选择让预训练直面脏数据，把后训练预算留给「质感」。

## 5. 后训练：RL 提质感 + 上采样回注参考

后训练分两步（F-023）：

1. **RL 提升视觉与声学工艺**：结构连贯性已由预训练解决，RL 不再用于修解剖结构，而是打磨光照层次、表面微纹理、毛发与材质。
2. **潜空间时空上采样**：先生成较低分辨率，再由专用上采样器升到 1080p/25fps，并在放大阶段**回注原始参考图**——因为基础生成已经锚定了人脸与文字的运动轨迹，回注原图能让上采样器直接取用原始外观线索，改善 30 秒长镜头里的小脸一致性与文字可读性。

```mermaid
flowchart LR
    P["文本/图像/音频参考"] --> B["480B 基础生成<br/>低分辨率长时序"]
    B --> U["潜空间时空上采样"]
    R["原始参考图回注"] --> U
    U --> O["1080p 25fps 成片"]
    RL["RL 后训练"] --> B
```

## 6. 这套架构的代价

- **稀疏不等于免费**：28B 激活仍是巨大计算量，且 MoE 对批内负载均衡敏感，推理侧需要专门的路由与调度。
- **单流序列很长**：30 秒 25fps 加音频，token 数远超文本模型，长上下文注意力是隐性成本。
- **上采样是两级生成**：画质上限受基础生成约束，回注只能补细节，不能无中生有。
- **细节仍待技术报告**：专家数量、层数、注意力变体、并行切分策略官方尚未披露，本教程不做推测。

## 小结

MAGI-2 的 480B 不是「堆参数」，而是「参数规模 × 稀疏结构 × 通信设计 × 数据策略」四件事同时到位的结果。理解这一点，才能理解为什么它能把单秒价格压到 0.5 元量级（见 [市场与定价](05-market-and-pricing.md)）。
