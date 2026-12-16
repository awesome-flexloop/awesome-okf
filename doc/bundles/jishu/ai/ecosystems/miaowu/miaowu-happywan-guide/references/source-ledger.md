---
type: reference
title: 信源台账（S1–S7 · F-001–F-027 · T-001–T-010）
description: miaowu-happywan-guide 束的信源清单与编号事实台账——S1 单篇厂商公众号公告为唯一事实源，S2–S5 官方文档用于交叉核验能力、入口与定价同步状态，S6–S7 同库上游束作术语与边界对照；F-001–F-013 为可机械复核的页面事实，F-014–F-027 为源文主张与缺失项；T-001–T-010 为本束推断构造物
tags: [meoo, miaowu, happywan, video-generation, source-ledger, single-source]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T12:30:00+08:00"
status: draft
stale_after: "2027-06-08"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/campQ_Dg374pUvJKRc6JdA
    title: HappyWan 全球首发接入 Meoo，一次生成一个故事！（微信公众号「秒悟Meoo」，2026-12-08）
  - id: S2
    resource: https://docs.meoo.com/changelog
    title: 秒悟更新日志 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S4
    resource: https://docs.meoo.com/features/asset-center
    title: Meoo 素材中心 - Meoo 官方文档
  - id: S5
    resource: https://docs.meoo.com/pricing
    title: 订阅套餐&积分说明 - Meoo 官方文档
  - id: S6
    resource: ../../miaowu-product-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 产品功能全景指南
  - id: S7
    resource: ../../miaowu-vibe-video-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 知识短片（Vibe 视频）制作指南
---

# 信源台账

## 1. 信源清单

| ID | 类型 | 标题 | 定位 | 可用范围 |
|---|---|---|---|---|
| `S1` | 厂商公众号公告（微信） | [HappyWan 全球首发接入 Meoo，一次生成一个故事！](https://mp.weixin.qq.com/s/campQ_Dg374pUvJKRc6JdA) | 微信公众号「秒悟Meoo」`gh_56db2b150d94`，2026-12-08 18:29 | **唯一事实源**：本束全部 F 编号均出自此篇（含其 4 张配图） |
| `S2` | 官方文档 | [秒悟更新日志](https://docs.meoo.com/changelog) | `docs.meoo.com/changelog`，2026/12/8 条目 | 交叉核验：HappyWan / HappyWan-Prime 上线、45 秒一次性直出、时段与画面级精准编辑、数十种语言和方言、两条使用方式 |
| `S3` | 官方文档 | [支持模型介绍](https://docs.meoo.com/features/models) | `docs.meoo.com/features/models`（2026-12-16 抓取） | 交叉核验：模型页当前列出的视频模型（Wan 3.0 Video / Prime、HappyHorse 1.1）；**未收录 HappyWan** |
| `S4` | 官方文档 | [Meoo 素材中心](https://docs.meoo.com/features/asset-center) | `docs.meoo.com/features/asset-center`（2026-12-16 抓取） | 交叉核验：素材制作 Tab、直连模式、视频生成两玩法（全能参考 / 首尾帧）、预计积分显示 |
| `S5` | 官方文档 | [订阅套餐&积分说明](https://docs.meoo.com/pricing) | `docs.meoo.com/pricing`（2026-12-16 抓取） | 交叉核验：视频模型积分扣减表**无 HappyWan 行** |
| `S6` | 同库知识包 | [miaowu-product-guide](../../miaowu-product-guide/index.md) | 本分组 | 上游产品功能事实源（术语、素材中心、模型命名习惯） |
| `S7` | 同库知识包 | [miaowu-vibe-video-guide](../../miaowu-vibe-video-guide/index.md) | 本分组 | 同属 Meoo 视频内容创作，边界对照（提示词契约 vs 模型公告） |

> **独立性与同源声明**：`S2`–`S5` 均为 Meoo 平台方官方口径，与 `S1` 同源（平台方一手材料），**不构成对 `S1` 量化能力与活动条款的独立第三方核验**；`S6`、`S7` 为本库对同一官方材料的既有整理。截至 2026-12-16，未见第三方评测或公开样片。

## 2. 页面事实（F-001–F-013，可机械复核）

| 编号 | 事实 | 类型 | 信源 | 定位 |
|---|---|---|---|---|
| F-001 | 文章标题为「HappyWan 全球首发接入 Meoo，一次生成一个故事！」 | page_fact | S1 | `<h1>`／`og:title` |
| F-002 | 发布账号为「秒悟Meoo」（`user_name=gh_56db2b150d94`） | page_fact | S1 | 页面账号信息 |
| F-003 | 发布时间为 2026-12-08 18:29（`ct=1796725783`，UTC+8） | page_fact | S1 | 页面时间行 |
| F-004 | 永久链接为 `https://mp.weixin.qq.com/s/campQ_Dg374pUvJKRc6JdA` | page_fact | S1 | 地址栏 |
| F-005 | 正文文本层约 **427 字符 / 15 个非空文本行**（去标签后按行切分），配图 **4 张**（2026-12-16 抓取快照） | page_fact | S1 | 正文节点 |
| F-006 | 正文为三块：导语（上新/能力）→「如何体验 HappyWan」（方式一、方式二）→「转发或投稿，赢定制好礼｜2026.12.14 截止」 | page_fact | S1 | 小标题层 |
| F-007 | 页面无作者署名（`meta author` 为空）、无参考文献列表、无「广告／赞助／推广」标注；发布账号即平台方官方公众号 | page_fact | S1 | 页面头部与正文 |
| F-008 | 4 张配图依次为：① Meoo 品牌头图；②「全球首发 HappyWan 接入 Meoo」海报（Meoo × HappyWan，@meoo.com）；③ Meoo 素材制作界面截图（alt「Meoo 素材制作的 HappyWan 视频生成入口」）；④ 应用构建对话截图 | page_fact | S1 | 正文 `<img>` |
| F-009 | UI 截图显示「视频生成 / 全能参考」模式；模型下拉列出 5 项并带档位标签：HappyWan（较贵）、HappyWan Prime（超贵）、Wan 3.0 Video（较贵）、Wan 3.0 Video Prime（超贵）、HappyHorse 1.1（较贵） | page_fact | S1 | 配图③模型下拉 |
| F-010 | UI 截图显示当前设置为 `1080P`、`9:16`、`27秒`；顶部 Tab 含 网页应用 / 手机APP / 小程序 / 素材制作 / 技能创建；输入框占位「描述想生成的视频内容」 | page_fact | S1 | 配图③界面 |
| F-011 | 对话截图显示用户消息「点单首页给我用 HappyWan 模型重新生成视频。」；助手标识 `Meoo · Qwen4-Max`；过程行「阅读 4 个文件，调用 2 个工具」；右侧预览为「一隅咖啡」页面含视频区域 | page_fact | S1 | 配图④ |
| F-012 | 活动条款：转发本文到朋友圈+截图私信 Meoo 后台，抽送 10 个定制水壶；提交用 Meoo 生成的视频并附提示词、参考图等，入选者获 Meoo 定制 T 恤、作品收录进 Meoo 官号推文；截止 2026.12.14；点击文末「阅读原文」投稿 | page_fact | S1 | 文末活动段 |
| F-013 | 全文**没有** HappyWan 价格/积分、积分包、样片链接、生成耗时、成功率、评测数据或与同类模型的对比；仅给入口与活动 | page_fact | S1 | 全文检索 |

## 3. 源文主张（F-014–F-027，平台方自述口径）

### 3.1 导语：上新与能力（F-014–F-019）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-014 | HappyWan 现已全球首发接入 Meoo，应用创作和素材制作都能用 | author_claim | S1 | 第 1 句 | 入口获 `S2` 印证；「全球首发」无第三方佐证 |
| F-015 | 从多模态参考到长叙事生成，创作能力全面进阶 | author_claim | S1 | 第 2 句 | 定性表述，single-source |
| F-016 | 单次可生成最长 45 秒的视频，最多支持 70 个参考素材 | author_claim | S1 | 第 3 句 | 45 秒获 `S2` 同口径；70 个仅源文（single-source） |
| F-017 | 复杂动作和打斗场面衔接更连贯，人物、光影和材质也更有真实感 | author_claim | S1 | 第 3 句 | 营销表述，无评测数据（single-source） |
| F-018 | 模型支持数十种语言（和方言见 `S2`） | author_claim | S1 | 第 3 句 | `S2` 印证「数十种语言和方言」 |
| F-019 | 支持精准编辑，成片灵活可改 | author_claim | S1 | 第 3 句 | `S2` 印证「时段与画面级精准编辑」 |

### 3.2 如何体验（F-020–F-021）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-020 | 方式一：直接在「素材制作」选择视频生成，选择 HappyWan 模型 | author_claim | S1 | 方式一段 | `S2` 同构印证；`S4` 印证素材制作与视频直连入口 |
| F-021 | 方式二：在 Meoo 应用构建的素材制作环节，直接指明用 HappyWan 模型来生成视频 | author_claim | S1 | 方式二段 | `S2` 印证「构建应用时如需添加视频，直接对话说明用 HappyWan」 |

### 3.3 活动与表述（F-022–F-025）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-022 | 转发本文到朋友圈，截图私信 Meoo 后台；抽送 10 个定制水壶 | author_claim | S1 | 活动段 | single-source |
| F-023 | 提交用 Meoo 生成的视频（附提示词、参考图等），入选者获 Meoo 定制 T 恤，作品收录进 Meoo 官号推文 | author_claim | S1 | 活动段 | single-source |
| F-024 | 活动截止 2026.12.14；点击文末「阅读原文」前往投稿 | author_claim | S1 | 活动段 | 页面明确；以 2026-12-16 复核已过期 |
| F-025 | 「全球首发」为源文表述，未定义首发口径（模型/功能/平台）亦无第三方佐证 | author_claim | S1 | 标题与第 1 句 | single-source（核验项 9 ❌） |

### 3.4 事实性缺项（F-026–F-027）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-026 | 全文未披露：HappyWan 与 HappyWan Prime 的区别、价格/积分、分辨率/帧率/音频参数表、模型版本/厂商、样片与失败率 | author_claim | S1 | 全文 | 事实性缺失（见 F-013） |
| F-027 | 活动细则缺失：未说明兑奖方式、参与地区、评选细则与联系流程 | author_claim | S1 | 活动段 | 事实性缺失 |

## 4. 编者构造物（T-001–T-010，非源文事实）

| 编号 | 构造物 | 类型 | 依据 |
|---|---|---|---|
| T-001 | 信源分层表（官方日志印证 / 页面事实 / 源文单源 / 仅截图可见 / 缺失项） | 分层表 | F-001–F-027、`S2`–`S5` |
| T-002 | 双入口速查表（素材制作直连 / 应用构建对话） | 决策表 | F-020–F-021、F-009–F-011、`S4` |
| T-003 | 五档视频模型看板（截图档位标签 × 官方模型页收录状态） | 对照表 | F-009、`S3`、`S5` |
| T-004 | 能力证据三层表（官方页印证 / 厂商单源 / 未披露） | 分层表 | F-014–F-019、`S2`、`S3` |
| T-005 | 参数与缺口核对表（分辨率/比例/时长/参考数/语言/编辑/价格） | 检查表 | F-010、F-013、F-016、F-018–F-019 |
| T-006 | 活动时效检查（截止 2026-12-14，取证日 2026-12-16 已过期） | 时效检查 | F-012、F-024 |
| T-007 | 单源公告落盘模板（F 连续编号 + page_fact/author_claim 分开 + status flagged + stale_after +6 个月） | 模板 | 本束台账结构、核验项 1–4 |
| T-008 | 发布公告三问决策表（更新日志是否印证？模型页是否同步？定价页是否同步？） | 决策表 | 核验项 5–8 |
| T-009 | 构建对话写法四要素（指代对象 + 指定模型 + 动作 + 结果校验） | 模板骨架 | F-011 |
| T-010 | 公告→可验证教程五步（锁页面事实 → 逐图读图 → 查官方日志/模型页/定价页 → 分层结论 → 写时效与缺口） | 步骤 | 本束全流程 |

## 5. 放弃核验清单

1. **「70 个参考素材」**：`S2` 更新日志与 `S4` 素材中心页均未提及，界面截图只显示「全能参考」入口未显示数量上限；无账号无法实传验证。放弃机械核验，标 single-source。
2. **「全球首发」**：无跨平台时间线、无第三方报道或定义；放弃量化核验，按公告修辞处理。
3. **「复杂动作 / 打斗 / 真实感」**：`S2` 用「画质真实细腻、风格多元」定性表述；无样片、无评分或对比测试；放弃效果核验。
4. **HappyWan 积分与价格**：`S5` 定价页 2026-12-16 抓取无 HappyWan / HappyWan-Prime 计费行；截图仅「较贵 / 超贵」标签；放弃价格推算（不用其他模型行反推）。
5. **实际生成效果**：本任务未登录 Meoo 实跑（需账号与积分），不生成冒充实跑结果的样例；`examples/` 不建立（见 [knowledge-map.md](knowledge-map.md) §5）。
6. **对话截图中的「一隅咖啡」项目**：仅见单张截图，无项目链接、提示词与生成记录；放弃复现与归因。

## 6. 口径提醒

- **「官方印证」只到平台方文档层**：`S2`–`S5` 与 `S1` 同源；能证明「平台宣布并记录了该能力/入口」，不能证明「第三方实测达到」。
- **编号一致但来源不同的两组数字**：「45 秒」在 `S1` 与 `S2` 一致；「70 个参考素材」只在 `S1`；引用时分开标注。
- **截图不是规格表**：`1080P / 9:16 / 27秒` 是配图③的当前会话设置（F-010），不是 HappyWan 的固定参数或默认值承诺。
- **模型命名差异**：`S1` 截图「HappyWan Prime」，`S2` 「HappyWan-Prime」；`S3` 模型页尚未收录两者。
- **活动已过期**：截止 2026-12-14，早于取证日 2026-12-16；不得作为现行福利引用。
- **模型页/定价页滞后**：复核优先项为核验项 7、8、10、11（见 [verification.md](verification.md)）。
