---
type: reference
title: 信源台账（S1–S7 · F-001–F-060 · T-001–T-008）
description: miaowu-digital-book-guide 束的信源清单与编号事实台账——S1 单篇厂商教程文为唯一事实源，S2–S5 官方文档用于核验 Skill 机制/技能市场/网页应用/定价，S6 为同库上游，S7 用于核验示例书《数数动物》的开放授权；F-001–F-012 为可机械复核的页面事实，F-013–F-056 为源文主张，F-057–F-060 为缺失披露事实；T-001–T-008 为本束推断构造物
tags: [meoo, miaowu, digital-book, source-ledger, single-source]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:30:00+08:00"
status: draft
stale_after: "2027-05-26"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/rHffnvDh6qf3h6XVFFzHcg
    title: 满屏文字的电子书，还能这样读？（微信公众号「秒悟Meoo」，2026-11-26）
  - id: S2
    resource: https://docs.meoo.com/features/skills
    title: 技能创建和使用 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/skill-marketplace
    title: 技能市场 - Meoo 官方文档
  - id: S4
    resource: https://docs.meoo.com/features/web-apps
    title: 网页应用搭建 - Meoo 官方文档
  - id: S5
    resource: https://docs.meoo.com/pricing
    title: 订阅套餐&积分说明 - Meoo 官方文档
  - id: S6
    resource: ../../miaowu-product-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 产品功能全景指南
  - id: S7
    resource: https://global-asp.github.io/storybooks-chinese/stories/zh/0327/
    title: 数数动物 - 中文故事集（Global Storybooks，CC BY 3.0）
---

# 信源台账

## 1. 信源清单

| ID | 类型 | 标题 | 定位 | 可用范围 |
|---|---|---|---|---|
| `S1` | 厂商教程文（微信文章） | [满屏文字的电子书，还能这样读？](https://mp.weixin.qq.com/s/rHffnvDh6qf3h6XVFFzHcg) | 微信公众号「秒悟Meoo」，2026-11-26 18:08 | **唯一事实源**：本束全部 F 编号均出自此篇 |
| `S2` | 官方文档 | [技能创建和使用](https://docs.meoo.com/features/skills) | `docs.meoo.com/features/skills` | 交叉核验：Skill 定义为「模块化的能力封装机制」（专业知识 + 操作流程 + 最佳实践） |
| `S3` | 官方文档 | [技能市场](https://docs.meoo.com/features/skill-marketplace) | `docs.meoo.com/features/skill-marketplace` | 交叉核验：技能市场分类含「行业应用」；支持搜索、浏览、详情、添加与「使用技能」 |
| `S4` | 官方文档 | [网页应用搭建](https://docs.meoo.com/features/web-apps) | `docs.meoo.com/features/web-apps` | 交叉核验：网页应用支持 web/H5 双端、一句话生成、预览与部署、创建时可选模型 |
| `S5` | 官方文档 | [订阅套餐&积分说明](https://docs.meoo.com/pricing) | `docs.meoo.com/pricing` | 交叉核验：平台按积分计费、四档套餐（源文未提价格，成本需另查） |
| `S6` | 同库知识包 | [miaowu-product-guide](../../miaowu-product-guide/index.md) | 本分组 | 平台功能全景上游事实源（术语与平台能力对照） |
| `S7` | 开放故事书网站 | [数数动物 - 中文故事集 0327](https://global-asp.github.io/storybooks-chinese/stories/zh/0327/) | Global Storybooks（中文故事集） | **示例书核验**：《数数动物》存在，作者 Zanele Buthelezi / Thembani Dladla / Clare Verbeek，插图 Rob Owen，CC BY 3.0 |

## 2. 页面事实（F-001–F-012，可机械复核）

| 编号 | 事实 | 类型 | 信源 |
|---|---|---|---|
| F-001 | 文章标题为「满屏文字的电子书，还能这样读？」 | page_fact | S1 |
| F-002 | 发布账号为「秒悟Meoo」（`gh_56db2b150d94`，`alias=Ali_Meoo`） | page_fact | S1 |
| F-003 | 发布时间为 2026-11-26 18:08（`ct=1795687715`，UTC+8） | page_fact | S1 |
| F-004 | 永久链接为 https://mp.weixin.qq.com/s/rHffnvDh6qf3h6XVFFzHcg | page_fact | S1 |
| F-005 | 正文约 1,825 字符、33 个自然段 | page_fact | S1 |
| F-006 | 正文配图 11 张；未使用 h1–h3 标题层级 | page_fact | S1 |
| F-007 | 页面无作者署名、无广告/赞助标注；发布账号即平台方官方公众号 | page_fact | S1 |
| F-008 | 全文没有价格、套餐、积分、模型名称、生成耗时、投入成本或效果数据 | page_fact | S1 |
| F-009 | 全文没有独立第三方引用、参考文献、用户评价、准确率或测试样本 | page_fact | S1 |
| F-010 | 「阅读原文」的 `msg_source_url` 为 https://gakb11evb5w0.events.meoo.com（Meoo 事件跟踪域名），不是独立体验页地址 | page_fact | S1 |
| F-011 | 页面底部含引导图（图注「扫码联系 Meoo 小助理」）与带章节编号 01–04 的示意图 | page_fact | S1 |
| F-012 | 页面图片带图注：人文社科图书作品样式、文学名著伴读作品样式、《数数动物》的三种玩法、Meoo 制作《数数动物》的界面、《数数动物》有声绘本听读页 | page_fact | S1 |

## 3. 源文主张（F-013–F-056）

| 编号 | 事实 | 类型 | 信源 |
|---|---|---|---|
| F-013 | 近期 Meoo 上架了三款数字图书 Skill | author_claim | S1 |
| F-014 | 三款 Skill 支持把图书转成可阅读、可收听的数字内容 | author_claim | S1 |
| F-015 | 三款 Skill 覆盖少儿绘本、文学名著和人文社科 | author_claim | S1 |
| F-016 | 在 Meoo 创作时选择对应 Skill、上传图书资料，就可以开始制作 | author_claim | S1 |
| F-017 | 家长场景：尝试制作亲子阅读内容，比如给绘本加上朗读和互动小游戏，和孩子一起边听边玩 | author_claim | S1 |
| F-018 | 出版团队场景：探索图书的数字化呈现，比如把章节、配图和朗读整合成可在线体验的数字样书 | author_claim | S1 |
| F-019 | 配图展示「人文社科图书作品样式」与「文学名著伴读作品样式」 | author_claim | S1 |
| F-020 | 三款 Skill 已精选至 Meoo 技能市场——行业应用 | author_claim | S1 |
| F-021 | 作者用其中的少儿绘本 Skill，把《数数动物》做成了一本在线有声绘本 | author_claim | S1 |
| F-022 | 读者可以跟着旁白听故事，点开知识卡认识书里的动物，还能玩排序和配对游戏 | author_claim | S1 |
| F-023 | 图注称《数数动物》的三种玩法为「听故事、看知识卡、玩游戏」 | author_claim | S1 |
| F-024 | 有声绘本、动物知识和互动游戏都从同一个故事展开 | author_claim | S1 |
| F-025 | 读者可以一边看当前页画面，一边听对应的台词，也可以切换到其他段落 | author_claim | S1 |
| F-026 | 想多了解长颈鹿或斑马，可以打开动物知识卡看看它们有什么特点 | author_claim | S1 |
| F-027 | 读完可以按动物数量做排序，或者在「翻翻乐」里找出相同的图卡 | author_claim | S1 |
| F-028 | 「故事放映室」：读者一边看插画一边听对应的故事台词；当前段落、台词和播放控制出现在同一界面，方便继续播放或切换到其他段落 | author_claim | S1 |
| F-029 | 「故事里的秘密」：知识卡用图片和简短说明介绍动物特点；「观察日记」把注意力重新带回故事中的画面 | author_claim | S1 |
| F-030 | 「游戏乐园」：读者可按动物数量完成「排排看」，也可在「翻翻乐」中寻找相同图卡 | author_claim | S1 |
| F-031 | 这几种体验始终与原书内容保持联系：读者听到的动物、看到的图像，也会出现在后面的认识和练习中 | author_claim | S1 |
| F-032 | 让同一本书有了连续探索的路径 | author_claim | S1 |
| F-033 | 制作第一步：选择适合书型的 Skill，附上图书资料（如 PDF），再用一句话提出需求，就可以开始创作 | author_claim | S1 |
| F-034 | 示例需求原句：「请使用少儿绘本 Skill，把附件中的《数数动物》做成可以互动的阅读网站。」 | author_claim | S1 |
| F-035 | 选定 Skill 后，Meoo 会按原书的页序或章节整理内容，再生成这类图书需要的素材 | author_claim | S1 |
| F-036 | 少儿绘本 Skill：每个可播放的正文页配一条无声视频和一段独立的童声旁白 | author_claim | S1 |
| F-037 | 文学名著伴读 Skill：按章节组织正文，配图和朗读 | author_claim | S1 |
| F-038 | 预览前，Skill 会提示缺少的必备内容或素材 | author_claim | S1 |
| F-039 | 预览时，可以逐页核对画面和台词是否对应、旁白能否播放、互动题是否有据可查 | author_claim | S1 |
| F-040 | 制作数字图书时，文字、图片、声音和视频需要对应起来，读者操作时也需要有连贯的反馈 | author_claim | S1 |
| F-041 | 听读示例：一段内容需要找到相应的画面和台词，再通过播放、暂停、切段等操作呈现给读者 | author_claim | S1 |
| F-042 | 换到下一段时，内容与状态也要一起变化 | author_claim | S1 |
| F-043 | 这些制作步骤和交互规则已经封装在 Skill 中 | author_claim | S1 |
| F-044 | 按书本 Skill 手册的制作流程：先按原书目录组织文字，再根据素材清单生成插图、朗读和视频，并登记到对应内容中 | author_claim | S1 |
| F-045 | 不同书型使用各自的内容规则和素材要求 | author_claim | S1 |
| F-046 | Skill 包含内容和素材的完整性检查：预览前系统检查必做内容；发现缺项时列出需要补齐的项目，供 Meoo 继续处理 | author_claim | S1 |
| F-047 | 使用者可以在预览中体验听读和互动，再通过对话调整 | author_claim | S1 |
| F-048 | Skill 保留一套共用的阅读体验：页面怎样排列、入口如何跳转、播放怎样控制、答题怎样反馈 | author_claim | S1 |
| F-049 | 换一本书时，沿用这套体验，再根据新书生成内容 | author_claim | S1 |
| F-050 | 这让使用者可以把更多注意力放在成品上：这本书呈现得是否合适、读者能否顺畅进入内容、还有哪些地方需要调整 | author_claim | S1 |
| F-051 | 做完一本数字样书后，可以用同一套 Skill 制作下一本：沿用页面布局和交互方式，按新书替换文字和素材 | author_claim | S1 |
| F-052 | 如果下一本是文学名著或人文社科读物，也可选用对应的数字图书 Skill | author_claim | S1 |
| F-053 | 第一次尝试，可以先选一本有权使用、资料齐全的绘本 | author_claim | S1 |
| F-054 | 做出第一版后，听一段旁白、看一页画面、试一次互动，再根据预览效果调整 | author_claim | S1 |
| F-055 | 文末引导点击「阅读原文」体验《数数动物》 | author_claim | S1 |
| F-056 | 文末引导扫码联系小助理，发送关键词「图书」获取《图书模版制作手册》 | author_claim | S1 |

## 4. 缺失披露事实（F-057–F-060）

| 编号 | 事实 | 类型 | 信源 |
|---|---|---|---|
| F-057 | Skill 只用中文品类名（「少儿绘本 Skill」「文学名著伴读 Skill」「人文社科图书 Skill」），无 Skill ID、版本号、开发者或市场详情链接 | missing_info | S1 |
| F-058 | 未披露价格、积分消耗、模型、生成耗时、素材数量上限或支持的文件格式清单（只举例 PDF） | missing_info | S1 |
| F-059 | 未给出准确率/效果数据、测试样本或用户评价 | missing_info | S1 |
| F-060 | 未给出三款 Skill 的独立页面链接或示例《数数动物》的独立可访问入口 | missing_info | S1 |

## 5. 构造物（T-001–T-008，编者推断）

| 编号 | 构造物 | 用途 | 位置 |
|---|---|---|---|
| T-001 | 书型最小单元表（绘本 → 页；名著 → 章） | 先定单元再定素材 | [03 §1](../concepts/03-production-workflow.md) |
| T-002 | 四步对账表（素材清单 → 登记到内容 ID → 必做项检查 → 缺项清单） | 把完整性检查显性化 | [03 §2](../concepts/03-production-workflow.md)、[patterns §3](../patterns.md) |
| T-003 | 三款书型素材清单（人文社科一栏待补） | 素材清单模板 | [03 §1](../concepts/03-production-workflow.md) |
| T-004 | 体验壳 / 内容层分离表 | 复用单位判定 | [04 §1](../concepts/04-reuse-and-boundaries.md) |
| T-005 | 预览三查验收单 | 预览验收 | [03 §3](../concepts/03-production-workflow.md)、[05 §3 D](../concepts/05-adoption-checklist.md) |
| T-006 | 同源判定三问（同一主干 / 前后呼应 / 可回指原书页） | 判「同源」还是「外挂」 | [02 §2](../concepts/02-demo-case-shushu-dongwu.md) |
| T-007 | 适用性四问（书型清楚 / 权利清楚 / 资料齐 / 有验收人） | 先判断要不要做 | [05 §1](../concepts/05-adoption-checklist.md) |
| T-008 | 首次尝试选书三条过滤（授权清楚 / 资料齐全 / 篇幅短） | 第一版选书 | [05 §2](../concepts/05-adoption-checklist.md)、[insights I-5](../insights.md) |

## 6. 放弃的核验（6 项）

| # | 想核什么 | 放弃原因 |
|:--:|---|---|
| 1 | 三款 Skill 逐一实测 | 需登录 Meoo 账号，本环境无法执行 |
| 2 | 《图书模版制作手册》内容 | 需扫码联系小助理获取，无公开可访问渠道 |
| 3 | 示例《数数动物》逐页体验 | 「阅读原文」`source_url` 为跟踪域名，无可达体验页（F-010） |
| 4 | 人文社科图书 Skill 的内容规则 | 源文未展开（F-045），仅给样式图 |
| 5 | 积分消耗实测 | 需账号且活动/定价会变，仅登记官方定价文档（`S5`） |
| 6 | 同类图书 Skill 生态横向对比 | 超出单源范围，无第二个可信源 |

## 7. 口径提醒（5 条）

1. 源文是**平台方官方公众号教程**，有利益相关性，不是第三方评测（F-007）。
2. 「可阅读、可收听、可互动」是能力描述，不是效果承诺；无任何效果数据（F-059）。
3. 未给成本/耗时/模型，不要从源文估算；成本另查官方 `S5`。
4. 示例书《数数动物》是开放授权故事书（CC BY 3.0，`S7`），不代表所有绘本都可以上传。
5. 文中 Skill 名称是中文品类名，未与技能市场实际条目一一对齐（F-057）。
