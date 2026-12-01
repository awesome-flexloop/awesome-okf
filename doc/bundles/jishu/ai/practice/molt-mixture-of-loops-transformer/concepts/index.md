# Concepts 索引

> 由浅入深六层：事实与术语（00）→ 问题谱系（01）→ 核心算子（02）→ 架构三形态（03）→ 训练与解码（04）→ 数字（05）→ 边界（06）→ 方法论（07）。
> 每篇内引用 `F-xxx` 编号均可回到 [事实清单](../references/facts.md)；`I-x` 为洞察编号，四元组见 [verification.md](../references/verification.md)。

| 文档 | 内容 | 主要事实编号 |
|------|------|--------------|
| [00 · 事实卡与术语表](00-fact-card-and-glossary.md) | 文章/论文身份、「不是什么」清单、九个核心术语的最小解释 | F-001～F-016 |
| [01 · 两堵墙与工作谱系](01-two-walls-and-lineage.md) | 残差循环的表达力墙与效率墙、Table 1 前人工作坐标 | F-017～F-023 |
| [02 · MoLA：把 KV 当记忆](02-mola-kv-memory.md) | sequence KV 与 depth KV、单一 softmax、QK Norm + RoPE、无跨循环门控 | F-024～F-025 |
| [03 · 三种形态对照](03-three-variants.md) | MoLT-R / MoLT-KV / U-MoLT 的可见范围、代价与适用场景 | F-026～F-036 |
| [04 · Loop Forcing 与 MoL 解码](04-loop-forcing-and-decoding.md) | 多轮监督、并行训练、单遍解码、MoL-Hybrid 预填充 | F-031～F-034 |
| [05 · 实验数字分账](05-numbers-and-ledger.md) | 400B 预训练、Qwen 续训、H20 延迟，以及「五列账」读法 | F-037～F-048 |
| [06 · 局限与证据边界](06-limits-and-boundary.md) | 规模、口径、未核验项与四条口径差异裁决 | F-049～F-056 |
| [07 · 可迁移模式「接口先于算子」](07-transferable-pattern.md) | 触发边界、五步做法、四条反模式、检验标准与跨领域迁移（G3） | I-1～I-3 |

```{toctree}
:hidden:
:maxdepth: 2

00-fact-card-and-glossary
01-two-walls-and-lineage
02-mola-kv-memory
03-three-variants
04-loop-forcing-and-decoding
05-numbers-and-ledger
06-limits-and-boundary
07-transferable-pattern
```
