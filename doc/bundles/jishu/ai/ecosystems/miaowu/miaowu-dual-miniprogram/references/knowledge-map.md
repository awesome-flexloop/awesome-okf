---
type: Reference
title: "知识地图：骨架判定、归属与拆分依据"
description: 记录本束为何不设 examples/、为何落 miaowu 分组、六篇概念文档的分层逻辑，以及信源距离对叙述方式的约束
tags: [knowledge-map, skeleton-decision, placement, meoo]
generated: { by: seven-concepts-cmd, at: "2026-12-15T00:00:00+08:00" }
status: stable
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/1SZeQPLZ3HntxzqpceXmlw
---

# 知识地图

## 1. 信源距离判定

| 项 | 判定 | 影响 |
|---|---|---|
| S1 发布账号 | 平台方自有公众号（厂商自宣） | 所有能力陈述按厂商口径呈现；不写第三方评测口吻 |
| S2/S3/S4 | 平台官方文档 | 可作「官方口径」引用，但不等于独立实测 |
| S6/S7/S8 | 平台方（支付宝 / 微信）官方规则 | 可作规则依据引用；S7 为历史时点 |
| 第三方媒体转述 | 与官方口径不符（四端同发） | **不采信**，仅在核验报告留痕 |

## 2. 骨架判定（操作可复现性两问）

| 问 | 答案 | 依据 |
|---|---|---|
| ① 是否有读者可照做的安装/配置/代码/实测流程？ | **部分有** | 授权三步（切换渠道 / 填 AppID + 扫码 / 预览）为 UI 配置步骤；无命令、无代码、无版本号 |
| ② 这些流程是否经作者实测、具备可复现性？ | **否** | 文章未披露实测记录、输入输出与失败样本；复现需真实账号与主体资质 |

**结论：不设 `examples/`**。理由：第 ② 问为否——把页面上的三次点击包装成「可运行示例」会制造伪结构；同组 [miaowu-miniprogram-launch-case](../../miaowu-miniprogram-launch-case/index.md) 出于同一判据同样未设 `examples/`。

## 3. 归属判定

**采纳**：`jishu/ai/ecosystems/miaowu/miaowu-dual-miniprogram/`

| 候选位置 | 判定 | 理由 |
|---|---|---|
| `miaowu/` 组（本束） | ✅ | 单篇博文落既有分组；本束补「跨渠道复刻」这一能力面 |
| `sheke/industry/` | ❌ | 该处是行业趋势与商业分析，本束是发布链路与规则边界 |
| `jishu/ai/products/` | ❌ | 该处是产品功能教程，本束主体是「同作品第二渠道」的判定 |
| 新建分组 | ❌ | 单篇博文禁止新建分组 |

## 4. 三层知识拆分

| 层 | 文档 | 回答什么 | 主要依据 |
|---|---|---|---|
| 发布事实层 | [00 事件与时间线](../concepts/00-overview.md) | 什么时候、发生了什么、和官方日志差几天 | F-001–F-010、F-038、F-039 |
| 机制层 | [01 构建模型](../concepts/01-dual-build-model.md) | 什么共享、什么独立 | F-029、F-030、F-013 |
| 操作层 | [02 绑定与授权](../concepts/02-bind-appid-and-auth.md) | 两条路径怎么走、失败怎么处置 | F-011、F-012、F-018、F-031、F-034 |
| 差异层 | [03 跨端一致性](../concepts/03-cross-channel-parity.md) | 哪些能力不会自动跟着过去 | F-015、F-016、F-033 |
| 边界层 | [04 备案边界](../concepts/04-filing-boundary.md) | 备案是不是上线前的门 | F-020、F-032、F-042–F-045 |
| 收口层 | [05 社区与清单](../concepts/05-community-and-checklist.md) | 什么条件下才能被看见 | F-022、F-023、F-039 |

拆分原则：**按读者决策顺序排，不按原文段落顺序排**。原文是「能力宣告 → 拓展路径 → 授权简化 → 社区 → 活动」，本束把「备案」单独提成一层，因为它是唯一会锁死排期的维度。

## 5. 同组各束的分工

| 束 | 管什么 | 与本束关系 |
|---|---|---|
| [miaowu-product-guide](../../miaowu-product-guide/index.md) | 官方功能全景（含微信小程序篇） | 上游：平台能力背景以它为准 |
| [miaowu-miniprogram-launch-case](../../miaowu-miniprogram-launch-case/index.md) | 微信单端从构思到上线后复测 | **前置**：本束假设你已有第一端跑通 |
| [miaowu-cloud-readiness](../../miaowu-cloud-readiness/index.md) | 后端与云服务就绪 | 并列：本束不涉及后端形态 |
| 本束 | 同作品跨微信/支付宝两渠道 | 把「第一端能上线」推进到「第二端也站得住」 |
