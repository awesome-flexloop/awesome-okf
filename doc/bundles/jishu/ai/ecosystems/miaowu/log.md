# 更新日志

## 2026-12-19

**New Bundle**: 新增 `miaowu-super-creator-incentive`（Meoo 超级创作者激励计划：申请资格、权益与项目导入教程）

* 微信公众号「秒悟Meoo」2026-12-18 公开文章《Meoo 超级创作者激励计划来了，免费领 Max 会员！》转化：三项权益（1 个月 Max 会员含 20 万订阅积分 + 每日登录 2,000 积分、每月最高 26 万积分；专人指导项目导入；官方流量扶持）→ 资格两前提（原创创作者/维护者 + 作品可正常访问）+ 三条件任一（真实用户 / 商业收入 / 持续迭代）→ 申请三步（填表、审核联系、权益发放）→ 项目导入迁移边界
* 结构：`index.md` + `log.md` + `concepts/`（index + 00-overview / 01-benefits-and-max / 02-eligibility / 03-application-process / 04-project-import-migration / 05-insights / 06-transferable-pattern）+ `examples/`（index + 2 例）+ `references/`（index / source-ledger / verification / open-questions）
* 性质：官方活动公告**单源**（46 条事实：3 verified / 42 single-source / 1 derived）；「每月最高 26 万积分」为按每日 2,000 积分复算的满勤上限（非到账固定额）；20 项 P0 核验 12✅6⚠️2❌
* 计数同步：`miaowu` 组 26 → 27 束；`ecosystems` 133 → 134 束（19 目录不变）；`ai` 341 → 342 束；`jishu` 590 → 591 束；全局 794 → 795 束（65 组 / 9 域不变）；同时校正 `ecosystems` 分页计数行（129 → 134，原值落后于目录树 5 束）

## 2026-12-15

**New Bundle**: 新增 `miaowu-cloud-readiness`（秒悟 Meoo 云服务自测与上线就绪指南）

* 微信公众号「秒悟Meoo」2026-11-16 公开文章《应用能放心给别人用吗？上线前自测这 3 条！》转化：三问定后端（持久化/身份差异/无人值守）→ 六类云能力对照 → 三个坑（登录≠安全 / 密钥不进前端 / 保存≠刷新）→ 运行时三段分离（开发沙箱 / 已发布应用 / 云服务）→ 共享实例与开发/线上双环境 → 24 条上线前自测清单
* 结构：`index.md` + `log.md` + `concepts/`（00-overview / 01-three-questions / 02-six-capabilities / 03-three-pitfalls / 04-runtime-topology / 05-sharing-and-envs / 06-launch-checklist / 07-boundaries）+ `references/`（source-ledger F-001–F-048 + T-001–T-024 + knowledge-map 6 条洞察 + verification 16 项 P0）；**不设 `examples/`**（源文无命令流与配置片段，两问可复现性判定均为否）
* 性质：平台方自述**单源**；48 条事实中 15 条带 `single-source/flagged`。「认证≠授权」「密钥不进客户端」两条通用判据经 OWASP `S4`/`S5`/`S6` 独立背书，构成可脱平台迁移的 M2/M3
* 时态项：开发/线上双环境原文为「**正在测试**」（F-042），全束按测试态标注，禁止读作已 GA
* 计数同步：`miaowu` 组 8 → 9 束

## 2026-10-29

**New Bundle**: 新增 `miaowu-douzhanggui-case`（秒悟 Meoo 副业案例：「豆掌柜」拼豆店门店管理应用）

* 微信公众号「秒悟Meoo」2026-10-29 公开文章《纳尼?！真有人靠 Meoo 做副业月入过万！》转化：02 年出生的王玉丹为上海一家拼豆店做出门店管理应用「豆掌柜」，跑 5 家店 → 1 家愿试 → 免费试用一个月 + 驻店一周 + 累计数百次迭代 → 2026 年 8 月底以 1 万元成交（含一年内免费维护及需求修改）
* 结构：`index.md` + `log.md` + `concepts/`（00-case-overview / 01-need-discovery-and-tooling / 02-customer-development-and-trial / 03-deal-boundaries-and-insights）+ `references/`（source-ledger F-001–F-060 + verification 19 项 P0：9✅/9⚠️/1❌）；**不设 `examples/`**（源文无可复现操作流程）
* 性质：平台方自述**单源案例**（发布账号即 Meoo 官方公众号）；5 条四元组洞察 + 2 个可迁移模式；「可复制到第二三家」源文明确无答案，判 ❌
* 计数同步：`miaowu` 组 6 → 7 束

## 2026-10-24

**New Bundle**: 新增 `miaowu-growth-skills`（秒悟 Meoo 产品增长 Skill 包：选型与使用教程）

* 微信公众号「秒悟Meoo」2026-10-15 公开文章转化：五类 22 条技能清单 + 七行场景速查 + 六个重点技能实战 + 三步开始/五阶段闭环
* 结构：`concepts/`（00-overview / 01-skill-catalog / 02-six-skills-in-practice / 03-growth-loop / 04-insights-and-boundaries）+ `references/`（source-ledger F-001–F-096 + verification 24 项 P0：18✅/5⚠️/1❌）；**不设 `examples/`**（技能依赖平台账号与详情页，不可独立复现）
* 口径归一：22 条精选 + 空格的键盘 2 个额外平台变体 = 24；再 + 一起Vibe 1 条重复投稿 = 25（24 集合页未直接观测，标 modeled）
* 命名统一：文章共创博主显示名 ↔ 平台技能作者 handle 两层映射，15/22 已匹配（塔斯海条目 likely）
* 计数同步：`miaowu` 组 5 → 6 束

## 2026-10-17

**New Bundle**: 新增 `miaowu-bounty-plaza`（秒悟应用赏金广场 · AI Builder Growth 共创计划）

* 平台侧公开网页「应用赏金广场」的结构化知识束：七阶段增长分类法（找到需求 → 定义产品 → 讲清价值 → 优化体验 → 获取用户 → 持续增长 → 做好内容）+ 25 条共创技能全量清单（22 位创作者）
* 结构：`index.md` + `log.md` + `concepts/`（00-intro / 01-growth-stages / 02-skills-catalog）+ `references/`（source-ledger F-001–F-045 + verification P0 核验）；**不设 `examples/`**（源页无操作可复现性）
* 计数同步：`miaowu` 组 2 → 3 束

## 2026-09-02

**Migration**: 从 SpecWeave docs/knowledge/learning/ 迁入 awesome-okf-xs（07 分类）

* 章节文档 frontmatter 重写为 OKF v0.2（type/title/description/tags/sources/generated/status/stale_after）
* 隐私清洗：个人文件系统路径替换为占位符；中文内嵌引号转全角
* 舍弃：源侧 README.md/index.md（导航）、log.md、seven-concepts-report.md、retrospective*/verification-report*（隐私元数据）
