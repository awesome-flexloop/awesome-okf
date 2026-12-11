---
okf_version: "0.2"
type: bundle
title: "Freehand：只给模型一个 bash 的极简 Agent Harness"
description: "微软研究院开源 agent harness Freehand 的系统化中文教程——202 词提示词与单 bash 工具、三类决定交还模型、transcript 自编辑与 last_good 回滚、无沙箱的执行后撤销兜底、小模型上的结论反转。技术综述与源码拆解，非操作教程。"
tags: [freehand, agent-harness, microsoft, 极简harness, bash工具, transcript自编辑, 上下文工程, 模型选型]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
    title: "拆了微软 Freehand 的源码：只给模型一个 bash，它靠什么兜底（互联网架构师，2026-12-10）"
  - id: paper
    url: https://arxiv.org/abs/2612.02442
    title: "Freehand: The Bitter Lesson Comes to Agent Harnesses（arXiv:2612.02442，v2 2026-12-09）"
  - id: repo
    url: https://github.com/microsoft/FreeHand/tree/bbf24cc
    title: "microsoft/FreeHand 源码 commit bbf24cc"
  - id: source
    resource: /references/article-source.md
  - id: verify
    resource: /references/verification.md
---

# Freehand：只给模型一个 bash 的极简 Agent Harness

> **内容性质**：技术综述与源码拆解，**非操作教程**。按"操作可复现性两问"判定不设 `examples/`——原文是源码阅读笔记，没有端到端可照做的安装／配置／调用流程。
>
> ⚠️ **作者自报数据提示**：论文为未经同行评审的预印本，文中全部成绩（得分、成本、耗时）均为**作者自报**，未见独立复现。引用时请注明。
>
> ⚠️ **成本数字版本差异**：博文与论文 v1 称"成本低 49%"，论文 v2（2026-12-09）已修订为"**45% lower cost**"。详见[核验报告](references/verification.md)。

## 这篇教程回答什么

主流 agent harness（Codex、Claude Code、Gemini CLI）在模型看到任务之前，就替它定好了提示词、工具集、超时和上下文压缩阈值。Freehand 把这三类决定全部交还给模型：约 200 词的运行时描述、一个 bash 工具、一份模型可以自己编辑的对话历史，外加每轮一行开销仪表。

本 bundle 要回答的问题是：**这些决定交还之后，框架自己必须补上什么？**

答案是：减掉的职责并没有消失，而是转成了 transcript 回滚、协议错误恢复、文件快照这些代码。`agent.py` 一半以上的代码在处理模型调用失败——极简是对模型那一侧的极简。

## 核心结论

1. **极简是结构性的，不是营销**。系统提示词实测恰好 202 词，静态前缀约 0.35K token，对照 Codex CLI 的 ∼15.1K／23 个工具、Gemini CLI 的 ∼9.5K／16 个工具。
2. **交还一个决定，必须同时交出对应的杠杆**。只给 shell 而不给自设超时、不给可编辑历史、不给开销仪表，模型依然做不了决定。
3. **收益不来自"工具少"，而来自"决定少"**。同样只提供 bash 但仍固定工作流与超时的 mini-swe-agent，得分更低且成本更高。
4. **协议层的问题框架必须自己扛**。消息格式、签名、调用与结果的配对，模型改 transcript 也修不好——这部分由 last_good 回滚与错误恢复兜底。
5. **无沙箱、无审批，安全靠执行后撤销**。每轮文件快照 + 用户级 hooks；网络请求、工作目录外的修改、已 push 的提交都撤不回。
6. **harness 的好坏是模型能力的函数**。换上同门中低档模型，原厂 harness 重新领先 5.1–6.7 分。

## 文档导航

| 文档 | 内容 |
|------|------|
| [00 Freehand 是什么](concepts/00-freehand-overview.md) | 项目事实、极简配置、主流 harness 审计对照、论文成绩与源码规模 |
| [01 交还模型的三类决定](concepts/01-decisions-returned-to-model.md) | 策略／执行／记忆三轴、预设为何从拐杖变笼子、三个杠杆 |
| [02 运行时机制](concepts/02-runtime-mechanics.md) | 主循环、bash 工具、transcript 自编辑与回滚、meter、错误处理 |
| [03 安全兜底与默认关闭项](concepts/03-safety-and-defaults.md) | 无沙箱兜底、快照与 hooks、默认关闭的三项功能 |
| [04 harness 价值随模型能力变化](concepts/04-model-capability-dependence.md) | 小模型反转对照、选型含义 |
| [事实登记簿（F-001~F-098）](references/article-source.md) | 全文事实编号登记 |
| [核验报告与勘误](references/verification.md) | P0 核验、勘误、源码级比对 |
| [变更日志](log.md) | 生成与审查记录 |

## 已知边界

1. **成绩为作者自报**，未经同行评审，未见独立复现。
2. **数字随论文版本漂移**：v1（2026-12-01）→ v2（2026-12-09）修订了成本幅度（49%→45%），作者数 10→15、页数 31→34 亦有变化。
3. **源码事实锚定 `bbf24cc`（2026-12-03 main）**。仓库 main 已前移到 0.1.5 Preview（2026-12-09），行数与实现细节可能已变。
4. **项目处 alpha 阶段**：README 自述 Alpha，无沙箱无审批，支持 macOS／Linux（WSL2 可运行 CLI 与 Web UI，原生 Windows 尚待支持）。
5. **低档模型对照仅覆盖 Terminal-Bench 4**；前沿模型对照覆盖 5 基准 11 组设置。
6. **31 项单源／部分核验声明**（作者推断、论文正文转述未逐字对表等）已在核验报告逐条标注，引用时需甄别。

## 主题关联

| 相关 bundle | 关系 |
|---|---|
| [Microsoft Agent Framework](../microsoft-agent-framework/index.md) | 同属微软 agent 体系，但 MAF 是功能完备的框架（代理／工作流／托管／FIDES 安全），Freehand 是反方向的极简 harness——两者构成"加法 vs 减法"的对照 |
| [通用 Agent 的 Coding Harness](../../practice/coding-harness-general-purpose-agents/index.md) | 从 Thoughtworks Radar 视角定义 coding harness 的能力与护栏差异，可与 Freehand 的"交还决定"主张对照阅读 |

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
references/index
log
```
