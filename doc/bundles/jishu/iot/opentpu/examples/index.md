# 示例索引：5 个贯穿式走读

首轮三篇示例均从固定提交 `ffe997e` 的真实文件逐字摘引代码与命令，标注源码行号；不伪造运行输出，命令的预期输出给出处而非杜撰。2026-12-19 增量复核续编号新增两篇（03、04），锚定固定提交 `d84db557`，走读 [增量事实登记表](../references/facts-delta.md) 的 F-178~F-208。

| # | 示例 | 走读内容 | 对应 F |
|---|------|---------|--------|
| 00 | [一次矩阵乘穿过六层（MLP swiglu_down）](00-matmul-through-six-layers.md) | 从 `kernels/mlp.py` 的 ol 调用到 MM 指令、isasim 整数累加与 MXU RTL | F-044/F-052/F-056/F-066/F-071 |
| 01 | [三种 backend 的位级对拍（validate --against）](01-bitexact-crosscheck.md) | validate.py 参数、四行对照表、top-1/KL 判据与退出码 | F-091~F-097 |
| 02 | [MoE 专家流的 WAITW + mailbox fence 协议](02-moe-mailbox-waitw.md) | mailbox.py 真实代码、WAITW 轮询语义与 offload 七步协议 | F-023/F-071/F-098/F-105 |
| 03 | [Bend 法则与 shadow 对拍：一条 law 如何杀死 mutant](03-bend-laws-and-shadow.md) | LAWS/PROOF 的分层、`log2_sqrt2` 边界反例与整套件差分流程 | F-178~F-192 |
| 04 | [150 MHz 失败档案：从 r150fp 的 ECC 到 r150o 量产](04-150mhz-failure-gallery.md) | 排除热校准、排除 TMEM 位置、BIST 定位读捕获与 loadcal 选点 | F-193~F-208 |

```{toctree}
:hidden:
:maxdepth: 2

00-matmul-through-six-layers
01-bitexact-crosscheck
02-moe-mailbox-waitw
03-bend-laws-and-shadow
04-150mhz-failure-gallery
```
