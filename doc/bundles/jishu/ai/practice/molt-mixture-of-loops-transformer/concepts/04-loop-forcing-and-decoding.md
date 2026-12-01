---
type: concept
title: "04 · Loop Forcing 与 MoL 解码"
description: "多轮监督目标、把 T 步串行压成 N 次并行遍历的 loop forcing、单遍 MoL 解码与 MoL-Hybrid 预填充调度"
tags: [loop-forcing, mol-decoding, mol-hybrid, teacher-forcing, prefill, strict-prefix, training]
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:30:00+08:00"
status: stable
stale_after: 2027-06-01
sources:
  - id: arxiv-2611-34923
    resource: https://arxiv.org/abs/2611.34923v1
    title: "Mixture-of-Loops Transformer（§3.4 Loop Forcing、§3.5 Decoding、§1、Appendix B.2）"
  - id: xtechcon-molt-2026-11-26
    resource: https://www.x-techcon.com/article/212815.html
    title: "字节 MoLT 中文详实解读（二手，图注与调度叙述）"
---

# 04 · Loop Forcing 与 MoL 解码

[02 篇](02-mola-kv-memory.md) 拆掉了同位置的跨循环依赖；本页回答随之而来的问题：**这样改了之后，训练和推理该怎么配合？** 接口一变，执行方式必须跟着变，否则省下的依赖会被串行递推重新吃回去。

## 训练：Loop Forcing（循环强制）

### 多轮监督目标

所有循环共享同一份真值词元序列与下一词元目标。对循环数 N，每轮各自的交叉熵损失加权求和（F-032）：

```
L_r = −(1/|Ω|) · Σ_{t∈Ω} log p^r_θ(x_{t+1} | x≤t)
L   = Σ_{r=1..N} α_r · L_r,    α_r = w_r / Σ_k w_k
```

在 U-MoLT 里，每个被监督的轮次都要跑解码器与预测头算损失（F-032）。论文 §4.2 比较过权重配比；批判性解读记录 1:1 → 1:4 时第 2 轮 CE 从 3.279 降到 3.272、第 1 轮从 3.306 升到 3.322——**调权重是在两轮之间挪质量，不是凭空多出质量**。

### 并行化的关键

对 MoLT-KV / U-MoLT 给每一轮都挂正权重，就定义了 **loop forcing**（F-031）。思路类比序列预测里的 teacher forcing：

| | 朴素做法 | Loop Forcing |
|---|----------|--------------|
| 反馈轮的记忆来源 | 顺序解码出来的前缀 | 前一轮**严格前缀** memory KV |
| 跨词元递推 | T 步串行 | N 次**并行遍历** |
| 梯度 | 逐轮断开 | 可穿过跨循环反馈，让后轮损失反 refine 前轮计算（也可 detach） |

论文 §3.4 明确：把训练从 T 个串行步压回 N 次并行遍历。支撑这一 shift 的三个设计选择写在 Appendix B.2：**共享读出监督**让 `z¹` 与 `z²` 对齐；**embedding restart** 把每个词元的残差流锚回 `e(x_t)`；**输出归一化与 QK 归一化**把激活与注意力 logits 约束在有界范围（F-031）。缺了这三条，递归生成的前缀记忆会漂移。

## 推理：三种解码调度

§3.5 定义三种 schedule（F-033～F-034）：

**① 固定轮解码（fixed-loop）**：预填充执行 N 次遍历，每轮在提示词位置内并行；每轮各留一份前缀 KV 缓存。生成时每个新词元穿过全部 N 轮、读写各自缓存后才算最终预测。MoLT-R 还要把每轮同位置的归一化输出与选中的局部 KV 传给下一轮——同位置源要求轮次**按序执行**（对应 [01 篇](01-two-walls-and-lineage.md) 的效率墙）。

**② 单遍 MoL 解码**：MoLT-KV / U-MoLT 里，embedding restart + 严格前缀反馈让词元不再依赖自己上一轮输出。于是生成新词元时可以**跳过前序轮，只单遍穿过共享堆叠**：读已缓存的前缀 memory KV，追加自己新产生的记忆 KV。跨词元的「记忆接力」把有效循环深度自然延伸到训练轮数之外（F-033）。论文称这是首个「在训练循环视野之外运行循环 Transformer」的单遍方案；N=2 时相对固定 2 轮把共享堆叠的解码遍历数减半。

**③ MoL-Hybrid 解码**：纯 MoL 让长提示词在预填充阶段被迫逐词元串行，代价很高——批判性解读记录 MoLT-KV 在 4096 词元下纯 MoL 预填充约 **73.8 秒**（F-051）。因此预填充先用 1 轮或 2 轮**并行**前向快速建好前缀记忆（分别记为 `MoL-Hybrid-1` / `MoL-Hybrid-2`），进入生成阶段再无缝切回单遍 MoL（F-034）。

```
预填充（并行）：k 轮前向 → 建前缀 memory KV
生成（单遍）  ：每个新词元 1 次遍历 → 读缓存 + 追加记忆
```

## 为什么「几乎不损质量」这句话要小心

中文解读写：7168 个续写词元的核验里困惑度变化在 −0.012 到 +0.039 之间（F-048）。批判性解读给的是「相对固定 2 轮解码，MoL-Hybrid 的 CE 变化在 −0.0005 到 +0.0014」。**PPL 与 CE 是不同量纲，两值不能互推、更不能合并成一句**。本束按口径差异 E-1 并列登记，不替原表裁决（见 [06 篇](06-limits-and-boundary.md)）。

此外，Hybrid 与「空缓存 sweep」并非严格等价，质量只在 8 个窗口上核验（F-052）。所以这里的正确读法是：**在论文给定的小规模核验窗口内，单遍解码与固定 2 轮的输出差异很小**；不是「任意规模、任意批次都无损」。

> 💡 **把因果链记住**：`embedding restart + j<t 掩码` → 消除同位置跨循环依赖 → `loop forcing` 让训练并行 → `MoL` 让解码单遍 → 长提示词预填充变贵 → `MoL-Hybrid` 补丁。每一步都是上一步的接口后果，不是并列的特性清单。这也是 [07 篇](07-transferable-pattern.md) 要提炼的「顺接口推执行方式」。
