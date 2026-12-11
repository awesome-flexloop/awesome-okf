---
okf_version: "0.2"
type: Concept
title: "Freehand 是什么：一个只给模型 bash 的 Agent Harness"
description: "Freehand 的定位、论文与仓库事实、极简配置与论文自报成绩——5 基准 11 设置全部击败原厂 harness 的由来与边界。"
tags: [freehand, agent-harness, microsoft, arXiv, 极简harness, bash]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
  - id: paper
    url: https://arxiv.org/abs/2612.02442
  - id: repo
    url: https://github.com/microsoft/FreeHand/tree/bbf24cc
  - id: source
    resource: /references/article-source.md
  - id: verify
    resource: /references/verification.md
---

# Freehand 是什么：一个只给模型 bash 的 Agent Harness

> **内容性质**：技术综述／源码拆解，非操作教程。本 bundle 依据一篇源码阅读博文，对照 arXiv 论文与 `bbf24cc` 源码逐条核验后重写；文中代码片段为源码摘录，非本 bundle 原创设计。

## 先厘清 Harness 是什么

文章给了一个朴素定义：Harness 是模型外面那层壳，负责把对话发给模型、执行模型要调的工具、再把结果塞回去（F-010）。Claude Code、Codex 都属于这一类。

论文的表述更精确：harness 是"把上下文发给模型、执行模型动作、把观测送回的那个循环"。围绕这个循环，主流 harness 越长越重——Codex 配数千词行为规范加二十多个可调用入口，Claude Code 打包二十多个工具并持续注入运行时提醒，Gemini CLI 强制"研究→策略→执行"生命周期（F-091、F-092）。

Freehand 的主张是：这些预设对弱模型是拐杖，对前沿模型是笼子。

## 项目事实

| 项 | 值 | 出处 |
|---|---|---|
| 论文 | 《Freehand: The Bitter Lesson Comes to Agent Harnesses》 | F-003 |
| arXiv 编号 | 2612.02442 | F-003 |
| 首次提交 | 2026-12-01 18:59:11 UTC（v1） | F-004 |
| 最新修订 | 2026-12-09 16:03:09 UTC（v2） | F-004 |
| 代码仓库 | `microsoft/FreeHand` | F-005 |
| 许可证 | MIT | F-005 |
| PyPI 包名 | `freehand-ai` | F-005 |
| 版本状态 | v0.1.0（2026-12-02 提交）→ 0.1.5 Preview（2026-12-09 提交线索），alpha 阶段 | F-009 |

论文署名与篇幅在两个版本间有变化：v1 为 10 位作者、31 页 15 表；v2 为 15 位作者、34 页 17 表（F-007、F-008）。

## 它给模型的东西少到什么程度

四件事，构成论文一句话原则——**给模型一个 shell、一份它自己的记忆、一块仪表，其余让它自己决定**：

1. **系统提示词 202 个英文单词**（F-011）。实测 `prompt.md` 的 `wc -w` 正是 202。
2. **工具只有一个 bash**（F-012）。连命令超时都由模型自己设定。
3. **上下文由模型自己编辑**（F-013）。对话历史是环境里一个可编辑文件。
4. **每轮结束追加一行状态统计**（F-014）：轮次、上下文大小、token、花费、耗时。

开局上下文约 0.35K token（F-039），与动辄上万 token 的主流 harness 差一个数量级。论文 Table 1 的审计对照（F-091）：

| Harness | 静态前缀 | 默认工具数 |
|---|---|---|
| Codex CLI | ∼15.1K | 23 |
| Gemini CLI | ∼9.5K | 16 |
| Claude Code | ∼8.5K | 22 |
| DeepSeek Harness | ∼6.5K | 34 |
| OpenCode | ∼5.2K | 10 |
| Pi | ∼1.2K | 4 |
| **Freehand** | **∼0.35K** | **1（bash）** |

## 论文自报的成绩

> ⚠️ **以下全部为作者自报数据**。论文是未经同行评审的预印本，未见独立复现（F-098）。

论文在 5 个基准、3 家前沿模型家族共 11 组设置上对比各模型的原厂 harness（F-015）：

- **每组设置得分最高、成本最低**（F-015）
- 相对原厂 harness **平均高 5.1 分**（F-016，论文原文 "5.1 points"）
- **成本下降**：v1 摘要为 49% lower cost，v2 摘要已修订为 **45% lower cost**（F-017，见下）
- 同机受控复跑中，其他 harness **耗时多 17–62%**（F-018）
- 同时优于 OpenCode、Pi、DeepSeek Harness，以及一个仍固定工作流与超时的 bash-only 基线 mini-swe-agent（F-019）

### ⚠️ 成本下降幅度的版本差异

| 时点 | 表述 |
|---|---|
| arXiv v1（2026-12-01） | 49% lower cost |
| arXiv v2（2026-12-09） | **45% lower cost** |
| 博文（2026-12-10 发布） | 成本低 49% |

博文引用的是 v1 数字，而论文在前一天已修订为 45%。引用该数字时应标注时点，详见 [核验报告](../references/verification.md)。

另需注意口径：5.1 是**分（points）**的绝对差，不是相对提升率。部分中文二手报道写作"提分 5.1%"，属口径漂移，本 bundle 一律按论文原文。

## 一个重要限定：它是为前沿模型设计的

README 首屏直接写着 "Use it with a frontier model"，并说明用弱模型时传统 harness 仍然更好（F-084）。这与论文的低档模型对照结果一致——换成同门中低档模型，排序反转，原厂 harness 重新领先（F-080~F-083）。

这一点是理解 Freehand 的关键：**它不是"更好的 harness"，而是"在模型足够强时更好的 harness"**。详见 [harness 价值随模型能力变化](04-model-capability-dependence.md)。

## 源码规模

核心代码量不大（F-020~F-025）：

| 文件 | 行数 | 职责 |
|---|---|---|
| `prompt.md` | 202 词 | 系统提示词 |
| `runtime/agent.py` | 1872 | 主循环、bash 工具、transcript 同步、错误恢复 |
| `runtime/providers.py` | 1763 | 适配 OpenAI Responses / Anthropic / Chat Completions 三协议 |
| `runtime/compaction.py` | 260 | 自动压缩，默认关闭 |
| `snapshots.py` | 388（博文称"约 400"） | 每轮文件快照，供 /undo |

其余大头是给人用的界面：`ui.py`、`tui.py` 加 `web/` 下的 js 与 css，体积是 `agent.py` 的十倍以上（F-025）。博文的观察是——**Freehand 的极简只在模型那一侧**，人这一侧的界面做得并不省。

## 延伸

- 它把哪三类决定交还模型 → [交还模型的三类决定](01-decisions-returned-to-model.md)
- 源码级机制（主循环、bash、transcript 自编辑、meter）→ [运行时机制](02-runtime-mechanics.md)
- 没有沙箱靠什么兜底 → [安全兜底与默认关闭项](03-safety-and-defaults.md)
