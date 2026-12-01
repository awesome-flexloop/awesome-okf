---
okf_version: "0.2"
type: Concept
title: "Seed Audio 1.5 概念教程索引"
description: "Seed Audio 1.5 bundle 的概念教程导航——概览、统一条件空间、任务谱系与评测、指令级分轨、长时生成与时间戳、视频翻配、生产手册、接口与生态"
tags: [seed-audio-1-5, concepts, index]
generated:
  by: "seven-concepts:E"
  at: "2026-12-01T12:36:00+08:00"
status: stable
stale_after: 2027-01-31
---

# Seed Audio 1.5 概念教程索引

| 教程 | 核心内容 | 对应事实 |
|------|---------|---------|
| [概览：从「会说」到「会交付」的三级跳](00-overview.md) | 1.0→1.5 能力对照、三项升级各自拆掉的约束、关键数字速览、五层口径约定与已知边界 | F-001 ~ F-017、F-037 ~ F-047 |
| [统一条件空间：三模态为什么必须在同一条时间轴上对齐](01-unified-condition-space.md) | 视频定时刻/文本补语义/音频定身份；对齐粒度差；「简单叠加输入」为何失效；冲突优先级缺口；提示词优化 Skill | F-007、F-018 ~ F-021、F-027 |
| [任务谱系与评测口径](02-task-taxonomy-and-eval.md) | T2A/TA2A/TV2A/TAV2A 拆解；可用率/优良率/CMOS/MOS 的软肋；官方数字逐项证据强度；读者自建验收法 | F-028 ~ F-034、F-044、F-060 |
| [指令级分轨：把「后期工序」内化成生成约束](03-instruction-level-stems.md) | 预设分轨 vs 指令级分轨；联合表征；任意组合提取；重组四不变量；96% 可用与「能进机房」之间的差距 | F-006、F-023 ~ F-025、F-033、F-035 |
| [长时生成与全要素时间戳](04-long-form-and-timestamps.md) | 拼接为何失败（四类跨时间约束）；压缩声学表征上的长序列建模；时间戳扩覆盖面而非提精度；分层排轴法 | F-004、F-009、F-022、F-040、F-045、F-036 |
| [视频翻配：30 种目标语言背后，难的不是翻译](05-dubbing-and-multilingual.md) | 翻配四步流程；时长硬约束与副语言迁移；31 个语种标签 vs 30 种语言；与 ElevenLabs 的不对称竞争 | F-008、F-026、F-032、F-035、F-060、F-062、F-065 |
| [生产落地手册（非官方推导）](06-production-playbook.md) | 需求四问；模态选择矩阵；六段式声音剧本；分轨写法；12 项验收清单；七个常见坑 | F-014、F-018 ~ F-026、F-046 ~ F-053 |
| [接口现状、定价与生态路线图](07-api-and-ecosystem.md) | 三层可用面；现行 1.0 完整契约；判断 1.5 上线的方法；三种不可比价格口径；两条 Agent 路线；接入五问 | F-010 ~ F-017、F-036、F-046 ~ F-053、F-061 |

## 阅读路径

```mermaid
flowchart TD
    A["00 概览"] --> B["01 统一条件空间"]
    B --> C["02 任务谱系与评测"]
    B --> D["03 指令级分轨"]
    B --> E["04 长时生成与时间戳"]
    E --> F["05 视频翻配"]
    C --> G["06 生产落地手册"]
    D --> G
    E --> G
    F --> G
    G --> H["07 接口与生态"]
```

- **判断能不能用**：00 → 02 → 07
- **判断怎么用**：00 → 01 → 06
- **做专业后期**：03 → 04 → 06
- **做出海**：05 → 07

```{toctree}
:maxdepth: 2

00-overview
01-unified-condition-space
02-task-taxonomy-and-eval
03-instruction-level-stems
04-long-form-and-timestamps
05-dubbing-and-multilingual
06-production-playbook
07-api-and-ecosystem
```
