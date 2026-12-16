# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-treasure-tool-awards`（Meoo 宝藏小工具大赏：双轨评奖、三步参与与授权边界）

* 微信公众号「秒悟Meoo」2026-12-14 公开公告文《「Meoo 宝藏小工具大赏」火热进行中，参与比赛赢大疆 Pocket、拍立得！》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 活动规则解读束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-awards-and-prizes / 02-three-steps / 03-timeline-and-review / 04-faq-and-boundaries / 05-entry-checklist）+ `references/`（source-ledger：S1–S8 + F-001–F-054 + T-001–T-010；verification：24 项 P0 核验；knowledge-map：三层地图 + 复现性判定 + 同组分工）；**不设 `examples/`**（源文无代码/配置/输入输出，两问复现性判定任一为否，见 knowledge-map §3）
* 状态：`status: stable`（24 项 P0 核验：10 ✅ / 14 ⚠️ / 0 ❌；活动存在与主时间区间有独立媒体佐证，奖品/评审/话题/FAQ 为官方单源）；`stale_after: 2027-01-16`

**R 阶段（事实采集）**

* `S1` 为唯一主源：2026-12-16 以浏览器 UA 直取 HTTP 200；正文 213 字符 / 6 段 / 2 图（Logo + 1080 × 10269 长海报），无登录墙；海报按 01–04 四段逐字转录，长图切片 9 段 + 关键区域放大核对
* 登记 54 条编号事实：页面事实 11 条（F-001–F-006、F-032、F-051–F-054），源文主张 43 条（活动与规则 28 条 F-007–F-034、平台发布链 8 条 F-035–F-042、独立媒体与主体 8 条 F-043–F-050）
* `S2`（Meoo 官方文档《小红书小工具创作与发布》）交叉核验发布链（字段限制、预览、送审、审核五态、更新版本）；`S3`（官方活动落地页，即 `S1` 文末「阅读原文」）与海报逐条一致；`S4`–`S6` 2026-12-15 独立媒体报道证实合作、活动存在与活动时间区间；`S7` 企查查核实账号认证主体

**I 阶段（洞察）**

* 5 条四元组洞察：I1 双轨评奖可分轨与兼得 / I2 有效参赛是挂载可交互小工具而非转发 / I3 审核是硬截止闸 / I4 重复投稿不累计、换皮不算新作 / I5 投稿即授权二次传播
* 迁移层 4 条脱平台实践：M1 先分轨再定作品 / M2 交付物写成平台内可核验状态 / M3 审核缓冲倒排 / M4 按规则口径优化而非铺量

**E 阶段（萃取）**

* 10 条构造物（T-001–T-010）：双轨奖项对照表、奖品与名次表、三步参与流程卡、活动时间轴、有效参赛五要件、参赛前 8 问、发布前信息准备表、审核状态对照表、参赛倒排清单、授权与风险检查四问
* 新增的是**规则表、对照表、清单与边界**，不是新事实；发布细节回指官方文档 `S2`
* 同步萃取原生 Skill `xiaohongshu-minitool-publish`（`.agents/skills/xiaohongshu-minitool-publish/`），见该目录 `SKILL.md`
* 复盘报告：`docs/retrospective/reports/research/knowledge-content/retrospective-meoo-treasure-tool-awards-20261216.md`

**V 阶段（对抗审查）**

* 24 项 P0 核验：**10 项 ✅ / 14 项 ⚠️ / 0 项 ❌**（详见 `references/verification.md`）
  * 独立证实：活动存在与时间区间（S3 + S4–S6）、Meoo 上线「小红书小工具」与发布四步（S2 + S4–S6）、账号主体（S7）、发布字段限制（S2）
  * 官方单源（⚠️）：评审期/公布日、奖项口径、奖品清单、话题标签、重复投稿/同质化规则、审核前置与链接存续、授权条款、转发福利
* 对抗审查采纳的修正：① 奖品清单限定为「据海报」单源；② 不写获奖概率或收益承诺（源文无权重/概率/往期数据）；③ 变现口径只标「媒体报道口径」；④ 转发福利与评奖严格分离；⑤ 明确「两轨可兼得」不等于「容易拿奖」

**C 阶段（闭环）**

* 同步面：`doc/bundles/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`
* 主仓同步面：`.agents/skills/README.md`、`.agents/contract/capability-registry/02-skills.md`、`.agents/skills/CHANGELOG.md`、`.meta/toml/.agents/skills/xiaohongshu-minitool-publish/SKILL.toml`、`docs/retrospective/reports/research/knowledge-content/README.md`、`index.md`、报告 TOML 镜像
* 工作树存在并行会话在途改动（多项未跟踪 bundle 与共享索引改动），本轮按共享索引定点追加方式登记，**不纳入他人改动、不代为提交**
* **提交事实**：随后并行协调会话执行了批量提交（子模块 `5c676288 docs(okf): 新增 8 个知识包并同步五级索引计数`，主仓 `edc0eafb1 feat(skills): 新增 8 个原生 Skill 并同步四处登记面`、`a3196201a docs(retrospective): 沉淀 6 份知识沉淀复盘报告并登记索引`、`cb33eecc9 chore(submodule): 前移 awesome-okf-xs 指针至 5c676288`），本束 15 个文件、技能与报告被扫入这些本地提交；主仓 ahead origin/main 14、子模块 ahead origin/main 4，**均未推送**。本节门禁表与报告/TOML 的提交状态回填为提交后的收尾编辑（未提交）

**门禁**（2026-12-16 实跑）

| 门 | 命令 | 结果 |
|---|---|---|
| 链接门（子模块束） | 在子模块根运行 `check-links.py --path doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-treasure-tool-awards --check-frontmatter-paths` | ✅ exit 0：15 个 Markdown、61 条本地引用全部存在，frontmatter `source` 字段无异常 |
| 技能质量门 | `check-skill-quality.py --path .agents/skills/xiaohongshu-minitool-publish --score --threshold 100` | ✅ 100/100，exit 0，无 warn/fail |
| 技能登记面 | `check-skill-registration.py` | ✅ exit 0：covered / 未登记 0 / count_drift 0 / 最新 v1.137 |
| 子模块计数门 | 子模块根运行 `check-bundles-index.py` | ✅ exit 0：9 域 / 65 组 / 787 束（frontmatter、计数行、节标题、分组表、toctree 五面一致；本束为 787 之一） |
| 目标束编码 / toctree 定向复核 | `check-utf8.py <bundle>`、`check-toctrees.py <bundle>` | ✅ exit 0：15 个文件 UTF-8 无 BOM；toctree 条目链接 0 断链 |
| 全树 UTF-8 门 | 子模块根运行 `check-utf8.py` | ✅ exit 0：14,183 个文件均为有效 UTF-8 |
| 资产基线门 | 子模块根运行 `check-asset-baseline.py` | ✅ exit 0：残差 +0；已排除未跟踪新增 md 1 个/5257 字节、未提交修改 md 5 个；total_bundles=787；`.spec/` 泄漏守卫通过 |
| 全树 `check-toctrees.py` | 子模块根运行 | ⏸ 后台任务在本次会话窗口内未返回输出；不计入本轮结论（目标束 toctree 定向复核与计数门已通过） |
| 模式入库（G3 去重门） | 主仓 `check-pattern-quality.py --path docs/retrospective/patterns/methodology-patterns/product-growth/pattern-dual-track-activity-submission.md --verbose`、`check-filename-convention.py --directory .../product-growth`、`check-links.py --paths .../product-growth --check-frontmatter-paths` | ✅ 模式质量 99/100（仅 mermaid 可视化 info 项）；文件名规范通过；新增模式文档 0 断链（目录存量 5 条本地断链 + 37 条 frontmatter 路径问题为历史遗留，不在本任务修复范围）；TOML 可解析且字段一致；去重比对 6 个候选模式裁定不重复；入库版反模式由 7 条扩为 8 条（新增「把可同时拿两奖当获奖概率或权重承诺」） |

> **门禁结果以最后一次复跑输出为准**。`check-bundles-index.py`、`check-utf8.py`、`check-asset-baseline.py` 全树三面于 2026-12-16 补跑通过（exit 0）。

## 2026-12-16 · 信号

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-treasure-tool-awards | msg=方法论编排开始：Meoo 宝藏小工具大赏公告 → OKF Wiki + Skill + 报告 | ctx={"scenario":"knowledge","topic":"miaowu-treasure-tool-awards","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-treasure-tool-awards-pattern | msg=模式独立沉淀开始：双轨活动投稿（质量轨 × 热度轨） → 方法论模式库 | ctx={"scenario":"knowledge","topic":"dual-track-activity-submission","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261216-miaowu-treasure-tool-awards-pattern | msg=模式入库完成：双轨活动投稿（质量轨 × 热度轨）（L1-draft） | ctx={"pattern":"docs/retrospective/patterns/methodology-patterns/product-growth/pattern-dual-track-activity-submission.md","toml":".meta/toml/docs/retrospective/patterns/methodology-patterns/product-growth/pattern-dual-track-activity-submission.toml","indices":["product-growth/index.md","product-growth/README.md","methodology-patterns/index.md"]}
```
