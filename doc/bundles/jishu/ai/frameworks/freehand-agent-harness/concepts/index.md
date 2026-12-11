# 概念文档

本目录按"先定位、再看设计主张、再深入机制、最后看适用边界"的顺序组织 5 篇概念文档。全部基于公开博文、arXiv 论文与 `microsoft/FreeHand` 源码 commit `bbf24cc` 的交叉核验。

| 文档 | 核心内容 |
|------|---------|
| [00 Freehand 是什么](00-freehand-overview.md) | 项目事实、202 词提示词与单 bash、主流 harness 审计对照、论文自报成绩、源码规模 |
| [01 交还模型的三类决定](01-decisions-returned-to-model.md) | 策略／执行／记忆三轴、预设为何从拐杖变笼子、三个杠杆、消融与代价 |
| [02 运行时机制](02-runtime-mechanics.md) | run_turn 主循环三处扩展、bash 超时与截断、transcript 自编辑四层校验与 last_good 回滚、meter、错误处理表 |
| [03 安全兜底与默认关闭项](03-safety-and-defaults.md) | 无沙箱无审批、每轮快照与撤销边界、用户级 hooks、压缩／进度提醒／环境变量过滤默认关闭 |
| [04 harness 价值随模型能力变化](04-model-capability-dependence.md) | 低档模型反转对照表、成本与得分取舍、选型含义与四条边界 |

```{toctree}
:hidden:
:maxdepth: 2

00-freehand-overview
01-decisions-returned-to-model
02-runtime-mechanics
03-safety-and-defaults
04-model-capability-dependence
```
