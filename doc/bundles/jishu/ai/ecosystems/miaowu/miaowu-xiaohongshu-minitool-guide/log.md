# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-xiaohongshu-minitool-guide`（秒悟 Meoo 创作并发布「小红书小工具」指南：六步直发链与《捕梦网》规格提示词）

* 微信公众号「秒悟Meoo」2026-12-15 公开教程文《Meoo 支持创作并发布「小红书小工具」》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 操作指南 + 提示词方法解读束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-create-and-prompt / 02-authorize-and-preview / 03-submit-review-and-update / 04-mount-activity-and-boundaries / 05-adoption-checklist）+ `references/`（source-ledger：S1–S6 + F-001–F-057 + T-001–T-012；knowledge-map：三层地图 + 5 条四元组洞察 + 4 条迁移实践；verification：18 项 P0 核验）；**不设 `examples/`**（源文只有自然语言示例提示词与界面点击步骤，无命令/代码/实测记录，两问可复现性判定均为否，见 knowledge-map §5）
* 状态：`status: flagged`——「业内首个支持点选直发」（F-014）与「变现功能全量开放」均为阿里云单方口径、媒体同稿转载，无独立依据（P0 核验项 7 唯一 ❌、项 11 ⚠️）；示例提示词《捕梦网》未实跑

**R 阶段（事实采集）**

* `S1` 单篇厂商教程文为唯一事实源；2026-12-15/16 以浏览器 UA 直取，正文 6,794 字符 / 86 段 / 17 图，无登录墙、验证码或付费墙
* 登记 57 条编号事实：页面事实 12 条（标题/账号/时间戳/URL/体量/六节结构/12 条 alt/状态表为截图/1 条阅读原文链接/无署名无广告/零量化与零实测/《捕梦网》七节提示词），源文主张 45 条（导语 4、创建与提示词 31、授权与预览 3、送审与状态 2、更新 1、挂载 1、模板与活动 3）
* `S2` Meoo 官方文档《小红书小工具创作与发布》用于交叉核验操作链、发布信息字段与尺寸限制、审核五态与更新步骤；`S5` 小红书小工具开发者文档用于印证受限沙箱纯 Web 环境、`window.xhs` API、资源打包与外链限制、AI 内测配额与模型下线公告；`S3`/`S4` 同稿媒体用于印证合作日期、活动期限与变现口径；`S6` 为同库上游产品全景束

**I 阶段（洞察）**

* 5 条四元组洞察：I1 点选直发把对话式发布压成固定状态机 / I2 上线是状态关的接力 / I3 发布信息与类目权限是硬约束 / I4 能力边界由宿主沙箱与 JS API 决定 / I5 长提示词是可逐帧验收的规格书
* 迁移层剥离出 4 条脱平台实践（M1 点选式发布链 / M2 规格化生成艺术提示词 / M3 发布信息硬约束前置 / M4 能力边界先验）

**E 阶段（萃取）**

* 12 条构造物（T-001–T-012）：六步直发链操作卡、发布信息登记表、审核状态五态处置表、更新流程卡、源文与官方文档差异对照表、生成艺术提示词七段骨架、逻辑帧—秒换算表、质点—约束网格参数卡、风场与粒子分段参数表、鸟状态机与断线参数卡、四阶段验收单、能力边界与提交前合规清单
* 新增的是**判据、模板、对照表与清单**，不是新事实；平台能力与运行环境一律回指 `S2`/`S5` 官方文档
* 萃取原生 Skill `xiaohongshu-minitool-capability-gate`（v1.0.0，质量门 100/100，四处登记）：因并行会话已产出 `xiaohongshu-minitool-publish`（发布链）与 `generative-art-prompt-design`（提示词契约）两个重叠技能，按去重原则不复刻，改萃取本束独有的「宿主能力边界与生命周期」五道闸（G1–G5，依据 `S5` 与本束 T-012/洞察 I4）

**V 阶段（对抗审查）**

* 18 项 P0 核验：**10 项 ✅ / 7 项 ⚠️ / 1 项 ❌**（详见 `references/verification.md`）
* 关键发现：项 5–6 官方文档印证创作入口与发布链；项 7「业内首个」无独立依据（唯一 ❌）→ `status: flagged`；项 8–10 揭示源文按钮文案、发布字段与状态表均需以官方文档为准；项 12–13 由小红书开发者文档补齐运行环境与 AI 配额边界；项 15 确认活动截止 2027-01-10 未过期但细则不全；项 16 确认示例提示词未实跑
* 对抗审查采纳的修正：① 「业内首个」「变现全量开放」统一标注阿里云/源文口径，不写成事实；② 桌面/移动端与 DPR、验收条款明确为示例提示词要求，不写成平台承诺；③ 不把截图步骤包装成已实测示例，不设 `examples/`；④ 活动条款写明截止日与「细则以官方通知为准」；⑤ 按钮文案保留两套措辞并提示以实际页面为准

**C 阶段（闭环）**

* 同步面：`miaowu/index.md`（描述 + bullet + toctree，已写入）；全库五级索引（`doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`）由并行会话提交 `5c676288`（「新增 8 个知识包并同步五级索引计数」）按目录树地面真值同步为 **9 域 / 65 组 / 787 束**（本束已计入），`check-bundles-index.py` 复核通过（五面一致）
* 本束 15 个文件已进入子模块提交 `5c676288`；原生 Skill `xiaohongshu-minitool-capability-gate` 及四处登记进入主仓提交 `edc0eafb1`（并行会话的批量提交一并纳入，本会话未改写他人内容）
* 门禁复核（2026-12-16）：`check-bundles-index.py` 通过（787 束）；`check-utf8.py` 通过（14,182 文件）；`check-toctrees.py` 本束 0 问题（余 17 条均指向并行会话的 `miaowu-online-exhibition-guide` 尚未入 `miaowu/index.md` toctree）；`check-links.py --check-frontmatter-paths` 本束与报告均通过；`check-skill-quality.py` 100/100；`check-skill-registration.py` 全零漂移
* 并发残留：其他并行会话在 `miaowu/` 同一目录新增多束（`miaowu-digital-book-guide`、`miaowu-digital-art-guide`、`miaowu-online-exhibition-guide`、`miaowu-remix-video-guide`、`miaowu-treasure-tool-awards` 等）并持续提交，其中 `miaowu-online-exhibition-guide` 尚未入 toctree 导致 `check-toctrees.py` 仍有 17 条报错；本束**未回退、未修改他人束内容**，仅保证本束自身可被索引抵达并在报告中如实披露残余漂移
