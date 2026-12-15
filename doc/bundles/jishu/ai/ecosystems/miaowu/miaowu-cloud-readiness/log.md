# 更新日志

## 2026-12-15

**New Bundle**: 新增 `miaowu-cloud-readiness`（秒悟 Meoo 云服务自测与上线就绪指南）

* 微信公众号「秒悟Meoo」2026-11-16 公开文章《应用能放心给别人用吗？上线前自测这 3 条！》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 判断型教程束
* 结构：`index.md` + `log.md` + `concepts/`（00-overview / 01-three-questions / 02-six-capabilities / 03-three-pitfalls / 04-runtime-topology / 05-sharing-and-envs / 06-launch-checklist / 07-boundaries）+ `references/`（source-ledger：S1–S6 + F-001–F-048 + T-001–T-024；knowledge-map：三层地图 + 6 条四元组洞察 + 4 条迁移实践；verification：16 项 P0 核验）；**不设 `examples/`**（源文无命令流/配置片段，两问可复现性判定均为否，见 knowledge-map §5）

**R 阶段（事实采集）**

* `S1` 单篇公开文章为唯一事实源；2026-12-15 以公开浏览器 UA 直接请求（HTTP 200），无登录墙/验证码/付费墙，未保存全文镜像、未逐字转录
* 登记 48 条编号事实：页面事实 7 条（标题/账号/时间戳/URL/体量 2082 字符与 9 处配图/章节顺序/文末引导），作者主张 41 条（三问 5、六能力 6、三个坑 6、运行时拓扑 5、共享与双环境 13），其中 15 条带 `single-source/flagged`
* `S2`（同库产品束云服务篇）、`S3`（官方入口）与 `S1` 同源，明确声明**不构成独立核验**；`S4`–`S6`（OWASP 三份 Cheat Sheet）仅对通用工程判据提供独立背书

**I 阶段（洞察）**

* 6 条四元组洞察：I1 完成度是两个度量（功能覆盖度 ≠ 会话存续度）/ I2 登录与权限不在同一层 / I3「关掉还能跑」是拓扑问题而非平台魔法 / I4 配置反馈 ≠ 运行反馈 / I5 共享同时放大收益与影响面 / I6 时态词是平台文章里最先丢失的信息
* 迁移层剥离出 4 条可脱平台成立的实践（M1 三问定后端 / M2 认证与授权分开查 / M3 密钥不进前端 / M4 创建后必试运行），并逐条标注「需自行验证」

**E 阶段（萃取）**

* 24 条构造物（T-001–T-024），其中 `T-021` 即 24 条上线前自测清单本体，分数据 4 / 权限 5 / 密钥 4 / 实时 3 / 运行 5 / 变更 3 六组；每条标 `editorial_inference` + `derived_from` 指向 F 编号
* 新增的是**判据、清单、模板与分级**，不是新事实；平台能力一律不二次断言，回指 `S2`

**V 阶段（对抗审查）**

* 16 项 P0 核验：结论为 **6 项 ✅ / 2 项 ⚠️ / 1 项 ❌ / 7 项口径限定**（详见 `references/verification.md`）
* 关键发现：#8 「开发/线上双环境」原文为「**正在测试**」（F-042），全文按测试态标注、禁止读作已 GA；#12 平台能力主张（多项目共享实例 / 数据访问代理 / 三段分离）无法与同库产品束交叉，全部降级为 `single-source/flagged`；#11「保存≠刷新」未找到逐条权威对应，按「常识 + 厂商口径」处理，不写协议级断言；#14 确认源文**零量化指标**，据此拒绝一切成本与容量结论

**C 阶段（闭环）**

* 注册五层索引并完成计数对账：本束自身贡献为 `miaowu` 8→9、`ecosystems` 114→115、`jishu/ai` 320→321、`jishu` 569→570、总索引 `total_bundles` 771→772
* **并发登记事实（据实记录）**：写入过程中另一会话在同一工作树连续新增 4 个束（`miaowu-miniprogram-launch-case`、`miaowu-dual-miniprogram`、`miaowu-miniprogram-publish-guide`、`miaowu-ai-support`），合并后目录树真值为 **776 束**、`miaowu` 13 束、`ecosystems` 117 束。四面计数由双方各自推进后最终统一为 776；本条目只声明本束贡献 **+1**（771→772 这一格），不回改他方行、不合并他方计数，也不把对方数字记为本束功劳
* 同步面：`doc/bundles/index.md`（frontmatter / 计数行 / mermaid 节点 / 域节标题 / ai 表行）、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`（bullet + toctree + description）、`doc/index.md`、`README.md` 对应计数行、`doc/bundles-knowledge-system.md`
* 门禁运行记录见下方「门禁」小节

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / **776 束**（含并发会话的 4 个束），frontmatter、计数行、节标题、分组表、toctree 五面一致 |
| toctree 完整性 | `python scripts/check-toctrees.py` | ✅ 全部 `index.md` 引用有效，所有内容文档均可达 |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 14019 个文件均为有效 UTF-8 |
| 资产基线口径 | `python scripts/check-asset-baseline.py` | ✅ 三处规模数字一致；行尾归一残差 **+0** |
| Sphinx 构建 | `python -m sphinx -b dummy -E doc _build/dummy` | ✅ exit 0；**本束 0 告警**（既有告警集中在 `jishu/document/myst/myst-tutorial` 与 `wenxue/english/english-grammar`，与本束无关） |
| 本束链接 | 本地脚本扫描相对链接 + frontmatter `resource` | ✅ 105 条 Markdown 相对链接 + 6 条 frontmatter 相对路径，0 断链 |
| 中文搜索词 | `doc/_search/okf-userdict.txt` | ✅ 增补 6 个复合词（云服务 / 云函数 / 定时任务 / 实时订阅 / 数据访问代理 / 上线自测） |

> 首轮链接自检发现 2 处断链（`references/` 层跨束链接少退一级）与 4 处 frontmatter `resource` 层级错误，均已修正后复跑通过；修正过程见上方「V 阶段」与本节复跑结果。
