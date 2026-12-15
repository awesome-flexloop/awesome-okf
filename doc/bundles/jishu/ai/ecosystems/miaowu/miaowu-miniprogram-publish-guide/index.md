---
okf_version: "0.2"
type: bundle
title: 四步上线微信小程序：Meoo 发布链的公开指南（教程）
description: 以微信公众号「秒悟Meoo」2026-11-25 公开指南为唯一流程主源，把「审核通过之后怎么让陌生人搜到」拆成账号、授权、提审、发布四步，并给出三类卡点（隐私指引 / 定位与 UGC / 微信登录）与换主体的两清单；全篇区分原文事实（F-001–F-064）、作者主张与编者推断（T-001–T-006）
tags: [meoo, miaowu, wechat-miniprogram, publish, review, filing, privacy, single-source]
generated:
  by: seven-concepts-cmd
  at: "2026-12-15T00:00:00+08:00"
status: draft
stale_after: "2027-05-25"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/R8AiQNSvw3Ljv6YrpqLq2A
    title: 4 步上线微信小程序，Meoo 小程序发布指南！（微信公众号「秒悟Meoo」，2026-11-25）
  - id: S2
    resource: https://docs.meoo.com/features/wechat-miniprogram
    title: 秒悟 Meoo 官方文档 · 小程序搭建与部署
  - id: S4
    resource: https://developers.weixin.qq.com/miniprogram/product/record/record_guidelines.html
    title: 微信开放文档 · 小程序备案操作指引
---

# 四步上线微信小程序：Meoo 发布链的公开指南

> **类型**：操作教程 + 发布判据（tutorial / runbook）——`concepts/` 给四步与判断，`references/` 给事实出处与核验；**不设 `examples/`**：复现需要真实账号、主体资质与管理员扫码，硬造示例会变成臆造（理由见 [knowledge-map.md](references/knowledge-map.md) 第 4 节）。
> **主源**：`S1`（单篇公开指南，2026-11-25 发布，发布方即平台方「秒悟Meoo」）。
> **性质声明**：这是一篇**平台方写给用户的操作指南**，不是第三方评测。它最有价值的部分是「把链条上每个卡点都点出来」，最受限制的部分是「所有界面路径都是快照、所有平台能力都是厂商自述」。
> **口径边界**：微信侧规则按开放文档核（`S4`–`S12`）；平台侧流程按官方文档核（`S2`、`S3`）；**审核时长、授权页勾选、换主体数据保留不外推**。

## 1. 这篇指南回答什么问题

「小程序在 Meoo 做好了、微信也审核通过了，为什么别人还是搜不到？」（F-004）

原文给的答案是：**因为你停在了第三态**——过审了，但还没在平台点「正式发布」（F-025、F-059）。围绕这一句，它把发布链拆成四步、把常见卡点拆成三类：

| 维度 | 指南给出的答案 | 依据 |
|---|---|---|
| 要准备什么 | 主体 + 资料 + 类目 + 备案，缺一项不能提审 | F-009 – F-011 |
| 授权绑什么 | AppID 是标识，管理员扫码才是权限 | F-015、F-057 |
| 提审要注意什么 | 有安全扫描排队窗口，重传会重置进度 | F-023、F-024、F-063 |
| 为什么搜不到 | 过审 ≠ 发布，需手动点「正式发布」 | F-025、F-059 |
| 三类功能为什么不能用 | 定位缺接口权限、UGC 缺声明、登录缺密钥 | F-032 – F-038、F-050 – F-053 |

## 2. 阅读主线

| 段 | 回答什么 | 主要依据 | 篇幅 |
|---|---|---|---|
| ① 全貌 | 四步、三方、四态，先建立坐标系 | F-001 – F-007、F-056 – F-059 | [00](concepts/00-overview.md) |
| ② 账号与备案 | 主体怎么定、备案五环节与排期 | F-008 – F-013、F-043 – F-049 | [01](concepts/01-account-and-filing.md) |
| ③ 绑定与授权 | 授权面、体验成员、域名三态 | F-014 – F-022、F-054 | [02](concepts/02-bind-appid-and-authorize.md) |
| ④ 提审与发布 | 静默窗口、手动发布、发布后三判据 | F-023 – F-026、F-063 | [03](concepts/03-submit-review-and-publish.md) |
| ⑤ 隐私与能力开关 | 权限四面、配置面归属、三类卡点 | F-027 – F-039、F-050 – F-053、F-060 – F-062 | [04](concepts/04-privacy-and-capability-switches.md) |
| ⑥ 报错与换主体 | 三个已知码、人工驳回、两清单 | F-040 – F-042、F-050、F-063、F-064 | [05](concepts/05-troubleshooting-and-subject-change.md) |

交付前把六段落成一张可打勾的表：[06 上线前检查清单（24 项）](concepts/06-publish-checklist.md)（`C-01`–`C-24`，全部为编者整理）。

## 3. 三句话先记住

1. **过审不是上线**。发布是用户在平台侧触发的独立动作（F-025、F-059）——它没有提醒，也不会失败，只是「什么都没发生」。
2. **提审后别手痒**。队列有成本，重传会重置进度（F-024）；官方接口文档对同类重试也有明确告警（F-063）。
3. **报错先分层**。85094 缺声明、61040 缺权限、61039 等得不够（F-050、F-064、F-063）——三个都不是代码错。

## 4. 与同组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-product-guide](../miaowu-product-guide/index.md) | 官方产品功能全景（含小程序与云服务篇） | **上游事实源**：平台能力背景以它为准，本束不重复登记 |
| miaowu-miniprogram-launch-case（见[组索引](../index.md)） | 一个民警从构思到上线复测的案例与「五闸上线」 | 互补：它讲「一个项目怎么走完」，本束讲「发布这一段有哪几个开关」 |
| miaowu-cloud-readiness（见[组索引](../index.md)） | 云服务自测与上线就绪（后端面） | 相邻：它回答「要不要开后台」，本束回答「开好了怎么发出去」 |
| [miaowu-meoo-practice-cases](../miaowu-meoo-practice-cases/index.md) | 7 个实操场景 + 5 步搭建法 | 上游：本束假设页面已能生成并预览 |
| 本束 `miaowu-miniprogram-publish-guide` | 发布链四步 + 三类卡点 + 权限四面 | 把「已过审」推进到「陌生人能搜到」 |

## 5. 文档结构

```{toctree}
:maxdepth: 2

concepts/index
references/index
insights
patterns
log
```

## 6. 已知边界

- **单源且利益相关**：`S1` 由平台方发布，含产品引导；本束把它的流程当**指南**，不当评测。
- **界面是快照**：所有菜单路径（微信侧与平台侧）都会随版本变化；本束在 [verification.md](references/verification.md) 里把界面类条目一律降级为 ⚠️，执行时以实际界面为准。
- **图片未转写**：报错码对照表与提审速查卡是图片（F-006），本束只登记「存在该表」，不转写条目——转写既无授权，也会随平台版本失真。
- **换主体数据保留为厂商自述**：官方 FAQ 未覆盖，落地前应在平台侧自行确认（F-041、⚠️）。
- **不管生成与搭建**：本束从「已有可预览的小程序」开始；生成侧见同组 `miaowu-product-guide` 与 `miaowu-meoo-practice-cases`。
- **时效**：`stale_after: 2027-05-25`。到期或任一平台改版后，优先复核 `S2`（流程与权责）、`S4`（备案环节与时长）、`S6`/`S7`（错误码与提审参数）。
