# 参考资料索引：信源先行的四件套（+ 增量复核）

本包首轮事实溯源到固定提交 `ffe997e9a8b8607b07b3d1bb3c1132db0faf044e`；2026-12-19 增量复核把信源推进到固定提交 `d84db55712aba0d40811d7762cb052f05d55b7e5`，新增的参考文件与首轮并列，不改写首轮已入库内容。

| 资料 | 内容 |
|------|------|
| [源码地图与信源固定](source-code-map.md) | G0 固定记录、模块地图、4 个 target、C01-C32 计数台账、官方阅读路径、R3 二十条对账 |
| [事实登记表 F-001~F-123](facts.md) | 十组（A-J）123 条事实，逐条带 pinned 源码链接 |
| [架构洞察四元组](insights.md) | I-1~I-10：首轮五条 + 增量五条（大卡瓶颈、被证明的模拟器、负载下的校准、负结果资产、物理设计回路） |
| [V 阶段验证报告](verification.md) | G1-G5 各门证据、符号核验、勘误记录（V 阶段回填） |
| [增量源码地图（d84db557）](delta-d84db55-source.md) | 本轮 G0 固定记录、340 提交增量范围、模块地图变化、C33-C44 计数台账（含旧新对照） |
| [增量事实登记表 F-124~F-248](facts-delta.md) | 8 节 125 条增量事实，逐条带 pinned 源码链接与计数方法注释 |

```{toctree}
:hidden:
:maxdepth: 2

source-code-map
facts
insights
verification
delta-d84db55-source
facts-delta
```
