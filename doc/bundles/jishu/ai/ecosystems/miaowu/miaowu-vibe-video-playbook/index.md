---
okf_version: "0.2"
type: bundle
title: "Meoo Vibe 视频指南（官方教程站）：三路径实操、11 案例与 11 条提示词库"
description: 以 Meoo 官方活动教程站「Vibe 视频指南」（wgtj69pe2czx.events.meoo.com，页脚标注内容更新 2026.11.17）为唯一事实源，拆出三条制作路径（直接输入提示词 / 上传参考文件 / 结合素材生成）、关键词触发「专属 Vibe 视频技能」口径、11 条提示词库（4 direct / 2 reference / 5 materials）与规格互锁、内容绑定式产品演示模板（7,439 字符固定提示词 + 48 字段《产品内容介绍》+ 5 条绑定规则）、11 个案例样张与录制/导出 FAQ（6 问）；站点为平台方单源自述、提示词未实跑，status: flagged
tags: [meoo, miaowu, vibe-video, knowledge-video, prompt-library, content-binding, case-gallery, recording, single-source, flagged]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T13:10:00+08:00"
verified:
  by: "process:seven-concepts-v"
  at: "2026-12-16T13:15:00+08:00"
status: flagged
stale_after: "2027-05-17"
sources:
  - id: S1
    resource: https://wgtj69pe2czx.events.meoo.com/
    title: Meoo Vibe 视频指南 · 首页（官方教程站，内容更新 2026.11.17）
  - id: S2
    resource: https://wgtj69pe2czx.events.meoo.com/#/learn/direct
    title: Meoo Vibe 视频指南 · 制作教程（三条路径）
  - id: S3
    resource: https://wgtj69pe2czx.events.meoo.com/#/prompts
    title: Meoo Vibe 视频指南 · 提示词库（11 条）
  - id: S4
    resource: https://wgtj69pe2czx.events.meoo.com/#/examples
    title: Meoo Vibe 视频指南 · 案例灵感（11 例）
  - id: S5
    resource: https://wgtj69pe2czx.events.meoo.com/#/faq
    title: Meoo Vibe 视频指南 · 常见问题（6 问）
  - id: S6
    resource: https://wgtj69pe2czx.events.meoo.com/assets/index-BULwunMe.js
    title: 站点 SPA bundle 内嵌教程原稿与提示词/案例/FAQ 数据
  - id: S7
    resource: https://docs.meoo.com/
    title: Meoo 产品文档入口
  - id: S8
    resource: ../miaowu-vibe-video-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 知识短片（Vibe 视频）制作指南（对照束）
  - id: S9
    resource: https://meoo.com/
    title: Meoo 秒悟首页
---

# Meoo Vibe 视频指南（官方教程站）：三路径实操、11 案例与 11 条提示词库

> ⚠️ **单源与口径提示**：本束 `status: flagged`。全部事实来自 Meoo 官方活动子域 `wgtj69pe2czx.events.meoo.com` 的渲染页（`S1`–`S5`）与同一站点的前端构建产物（`S6`），**同源、平台方自述**，无第三方评测、无实跑记录。站点只给「教程推荐」与「提示词要求」，不构成对生成效果、成功率或计费的承诺：`Kimi K3.1 Pro` +「极致模式」已在 2026-12-16 官方文档补验（`features/models`、`guides/choose-model`，核验项 5 ✅；推荐组合不等于效果承诺）；「关键词触发 Meoo 专属 Vibe 视频技能」为站点口径（核验项 6 ⚠️）；「支持录制导出 / `Canvas.captureStream` + `MediaRecorder`」见于站点徽标、FAQ 与提示词，不等于官方功能文档（核验项 7 ⚠️）；站点不含任何成本/积分数字（核验项 16）。**11 条提示词均未实跑**（核验项 17–18 ❌）。
>
> **类型**：操作教程 + 提示词库拆解（tutorial / prompt-library analysis）。`concepts/` 讲三路径、提示词库、内容绑定模板、案例与录制；`references/` 给事实出处、核验记录与知识地图；**不设 `examples/`**：站点只提供自然语言提示词与操作步骤，无可独立运行的命令、工程源码或实测产物，两问可复现性判定均为否（见 [knowledge-map.md](references/knowledge-map.md) §5）。
> **主源**：`S1`–`S5` 五条渲染路由 + `S6` 内嵌教程原稿（20,022 字符）与数据数组；`S7`/`S9` 为页面挂接的官方入口；`S8` 为同主题另一来源（微信教程文）的既有知识包，作对照、不重复计事实。
> **口径边界**：站点页脚自称「教程依据提供的 Meoo 文档整理 · 内容更新：2026.11.17 · 案例版权归原作者所有」；本束取证日 2026-12-16，未对 `S7` 文档逐页重新核验，平台能力精确口径沿用 `S8` 的 2026-12-16 核验。凭证样式链接（logo、Word 模板的 `auth_key` 参数）只记事实、不复制完整 URL（F-015）。

## 1. 这个站点回答什么问题

它是一份「跟着做」的交互式教程站：把「用一句话做出 Vibe 知识视频」拆成 **四条叙事板块**（THE IDEA → GET INSPIRED → MAKE YOUR FIRST VIDEO → COPY & CREATE）与 **五类可操作页面**：

| 页面 | 路由 | 回答什么 |
|---|---|---|
| 首页 | `/` | Vibe 视频是什么、能做出什么、从哪里开始（F-001–F-005） |
| 制作教程 ×3 | `#/learn/direct` · `#/learn/reference` · `#/learn/materials` | 三条路径的逐步操作、推荐模型/模式、关键词触发、写法 A/B（F-022–F-033） |
| 提示词库 | `#/prompts` | 11 条可直接复制的提示词全文（F-034–F-047） |
| 案例灵感 | `#/examples` | 11 个案例的分类、页内成片与原作品外链（F-056–F-059） |
| 常见问题 | `#/faq` | 录制/导出、WebM vs MP4、音频缺失排查、适用边界（F-060–F-064） |

站点还内嵌一篇 20,022 字符的教程原稿（`S6`），与渲染页同源但更细（含使用场景表、Q&A 3 问、3 张步骤截图与本地素材文件名，F-009–F-010、F-013）。

## 2. 核心结论（先读这六条）

1. **三路径是同一条流水线的三种入口**：`direct`（只有想法）→ `reference`（有参考与文档）→ `materials`（有/要生成素材）；教程首步统一「网页应用模块 + `Kimi K3.1 Pro` + 极致模式」，并用「知识短片 / 知识科普 / 角色故事 / 演示短片」关键词触发专属技能（F-023–F-025、T-001）。
2. **提示词库不是范文集，而是分类矩阵**：11 条按 `method`（direct 4 / reference 2 / materials 5）× `tag`（知识科普、分镜脚本、发布会开场、产品介绍、素材优化、素材生成、生活短片）索引；既有 45 字符的追加指令，也有 7,439 字符的固定模板（F-035、T-004）。
3. **最值得复用的是「内容绑定契约」**：7,439 字符固定提示词锁死规格/分镜/交付，48 字段《产品内容介绍》提供可变内容，5 条绑定规则约束取值、递归展开、一致性、禁止泄露与缺失先问——换产品只换文档，不改结构（F-048–F-050、T-005、T-006）。
4. **规格三件互锁**：38 秒 × 30 fps = 1140 帧（提示词自证）、30 秒 × 60 fps = 1800 帧（本束计算）、128 BPM = 每拍 0.46875 秒；改时长必须同步改分镜与帧数（F-038、F-040、F-055、T-007）。
5. **录制不是「改后缀」**：WebM 与 MP4 是格式之别，站点明确「只把 .webm 改名为 .mp4 不会转换视频格式」；录制要保持页面在前台、导出后回放检查、音频缺失要查三处（F-061–F-063、T-009）。
6. **11 个案例只能当样张与选型参照**：分类为知识科普 8 / 产品介绍 2 / 发布会开场 1；标注「案例版权归原作者所有」「原站限制网页嵌入」；录制格式 5 个 `.mp4` + 6 个 `.webm`，站点未说明生成方式（F-014、F-056–F-059、T-012）。

## 3. 关键数字速览

| 口径 | 数值 | 出处 |
|---|---:|---|
| 渲染路由 | 7 条 | F-007 |
| 提示词 | 11 条（direct 4 / reference 2 / materials 5） | F-012、F-035 |
| 案例 | 11 个（知识科普 8 / 产品介绍 2 / 发布会开场 1） | F-012、F-056 |
| FAQ | 6 问（另内嵌原稿 3 问） | F-012、F-013 |
| 产品内容文档字段 | 48 个 `{{…}}` | F-048 |
| 产品演示规格 | 38 秒 / 1920×1080 / 16:9 / 30fps / 1140 帧 / 11 镜 | F-040、F-054 |
| 音乐节片头规格 | 30 秒 / 16:9 / 目标 60fps / 128 BPM / 8 场 | F-039、F-055 |
| 操作演示录屏 | 1:18 | F-032 |
| 页脚内容更新 | 2026.11.17 | F-008 |

## 4. 怎么读本束

| 你的目的 | 建议路径 | 产出 |
|---|---|---|
| 想快速了解这个站点 | 本页 → [00 概览](concepts/00-overview.md) | 一页建立站点地图与可信度判断 |
| 准备动手做第一条短片 | [01 三路径实操](concepts/01-three-paths.md) → [06 落地清单](concepts/06-adoption-checklist.md) | 选路 + 首句关键词 + 逐步操作 |
| 想批量做产品演示 | [03 内容绑定模板](concepts/03-content-binding-template.md) → [patterns.md](patterns.md) | 固定提示词 + 48 字段文档 + 绑定规则 |
| 想在 11 条提示词里选模板 | [02 提示词库](concepts/02-prompt-library.md) | 11 条矩阵 + 字符量级 + 规格互锁 |
| 想选案例或参考技术栈 | [04 案例画廊](concepts/04-case-gallery.md) | 11 案例三维归档 + 原作品外链 |
| 录制或导出失败 | [05 录制与 FAQ](concepts/05-recording-and-faq.md) | 录制检核表 + 音频三查 |
| 要对外引用或复核 | [verification.md](references/verification.md) → [source-ledger.md](references/source-ledger.md) | 20 项 P0 核验 + 编号事实出处 |

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [miaowu-vibe-video-guide](../miaowu-vibe-video-guide/index.md) | 同一活动主题的**微信教程文**解读（三档输入 / 五段骨架 / 片头改造 / 成本单源 / 活动过期） | **最近邻对照束**：该束回答「提示词骨架怎么抽象成方法」，本束回答「官方指南站具体给了哪些路径、提示词、案例与 FAQ」；站点版未重复成本数字，也未含已过期活动条款 |
| [miaowu-product-guide](../miaowu-product-guide/index.md) | Meoo 官方文档功能全景（14 官方页 150 条事实） | 平台能力口径的**上游事实源**；本束的功能类说法均需回指它或标注站点口径 |
| [miaowu-digital-art-guide](../miaowu-digital-art-guide/index.md) · [miaowu-remix-video-guide](../miaowu-remix-video-guide/index.md) · [miaowu-digital-book-guide](../miaowu-digital-book-guide/index.md) | 同一平台其他活动教程站（数字艺术 / 二创视频 / 数字图书） | 同系列活动教程站，互不重复：本束只管 Vibe **视频**（知识短片）站 |
| [miaowu-xiaohongshu-minitool-guide](../miaowu-xiaohongshu-minitool-guide/index.md) · [miaowu-online-exhibition-guide](../miaowu-online-exhibition-guide/index.md) | 平台其他能力线的教程解读 | 同属 Meoo 教程系列；本束不涉及小程序提审、发布或展厅交互 |
| [miaowu-happywan-guide](../miaowu-happywan-guide/index.md) | 视频模型接入公告 | 该束是「视频生成模型」公告解读；本束是「代码动画/网页录制成片」教程，机制不同 |

## 6. 文档结构

```{toctree}
:maxdepth: 2

concepts/index
insights
patterns
references/index
log
```

## 7. 已知边界

- **单源同源**：`S1`–`S6` 同属一个官方活动子域及其前端产物；`S7`/`S9` 为页面挂接的官方入口；无第三方独立评测或实跑记录。
- **提示词未实跑**：11 条提示词与 3 路径步骤未在本轮执行，不给出效果、成功率、耗时或积分结论（核验项 17–18 ❌）。
- **站点无成本信息**：全文无积分、单价或套餐数字，仅「本页是教程，不会直接发起收费生成」与「申请专属积分」入口（F-011、核验项 16）。
- **能力口径分层**：「极致模式」与 `Kimi K3.1 Pro` 已见 2026-12-16 官方文档（`guides/choose-model`、`features/models`，核验项 5 ✅）；「关键词触发专属 Vibe 视频技能」「录制导出方式」仍以站点教程口径记录、未在官方文档命中（核验项 6–7 ⚠️）。
- **外部链接与授权**：11 个「原作品」外链已逐条请求核验（2026-12-16，11/11 HTTP 200；核验项 8 ✅；仅链路可达，不构成内容或授权背书）；logo 与 Word 模板链接带 `auth_key` 参数（F-015），本束不复制完整链接；音乐、照片、儿童肖像、Logo 与参考视频需使用者自证授权（T-011）。
- **时效**：页脚内容更新 2026.11.17，取证日 2026-12-16，`stale_after: 2027-05-17`；模型名与界面入口以平台当前界面为准（F-011、F-023）。
- **复核优先项**：6、7、17、18（见 [verification.md](references/verification.md)）。
