# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-software-delivery-case`（秒悟 Meoo 软件交付提效案例：从 120 人月到 8 人月）

* 微信公众号「秒悟Meoo」2026-12-08 公开文章《从 120 人月到 8 人月 ，Meoo 赋能软件交付新效率!》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 案例解读束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-baseline-and-bottlenecks / 02-three-practices / 03-transfer-playbook / 04-evidence-and-boundaries / 05-adoption-checklist）+ `references/`（source-ledger：S1–S12 + F-001–F-046 + T-001–T-012；knowledge-map：三层地图 + 5 条四元组洞察 + 4 条迁移实践；verification：18 项 P0 核验）；**不设 `examples/`**（源文无命令流/配置片段/输入输出，两问可复现性判定均为否，见 knowledge-map §5）
* 状态：`status: flagged`——核心成效数字（约 120 人月 → 约 8 人月、近 10 人 → 最多 2 人、近 12 个月 → 约 4 个月）为厂商/客户自述粗估、无独立来源（P0 核验项 7 唯一 ❌）

**R 阶段（事实采集）**

* `S1` 单篇厂商客户案例文为唯一事实源；2026-12-16 以浏览器 UA 直取，HTTP 200，正文 1,747 字符 / 29 段 / 10 图，无登录墙、验证码或付费墙
* 登记 46 条编号事实：页面事实 10 条（标题/账号/时间戳/URL/体量/结构/无作者与无广告标注/10 图/零财务量化/零结果量化），源文主张 36 条（改造前基线 4、改造后基线 5、两个卡点 7、三个做法 8、借建建议与 CTA 8、事实性缺失 4）
* `S2`–`S6`（Meoo 官方文档）用于交叉核验平台能力与计费口径；`S7`–`S9`（轻鼎官网 / App Store / 天眼查）独立证实「深圳微桥网络技术有限公司」与「轻鼎 ERP」存在与归属；`S10`–`S11` 仅背书 Meoo 团队版与平台身份；`S12` 为同库上游事实源

**I 阶段（洞察）**

* 5 条四元组洞察：I1 被砍掉的是转述链路不是编码速度 / I2 一人全栈靠三个替代物 / I3 成本门槛决定 AI 可用时长而非工具有没有 / I4 案例数字粗估且两端口径不对齐 / I5 适用边界由四个前提决定
* 迁移层剥离出 4 条脱平台实践（M1 五段测量 / M2 一人一项目角色重划 / M3 截图参考替代设计稿先行 / M4 试点三件套单核心模块先行）

**E 阶段（萃取）**

* 12 条构造物（T-001–T-012）：人月对照与口径标注、交付五段损耗拆解、两卡点诊断表、角色分工矩阵、三种替代物、保留给人的两件事、试点三件套五步、人月测算模板、厂商自述引用检查四问、适用边界判定表、上线前验收点清单、迁移工具门槛判断
* 新增的是**判据、模板、边界与清单**，不是新事实；平台能力一律回指官方文档（S2–S5）
* 同步萃取原生 Skill `ai-delivery-team-slimming`（`.agents/skills/ai-delivery-team-slimming/`），见该目录 `SKILL.md`

**V 阶段（对抗审查）**

* 18 项 P0 核验：**10 项 ✅ / 7 项 ⚠️ / 1 项 ❌**（详见 `references/verification.md`）
* 关键发现：项 7 核心成效数字在 Web 检索中**无任何独立出处**，且源文自标「粗估」「据团队自己的判断」→ 唯一 ❌，触发 `status: flagged`；项 5–6 证实微桥/轻鼎实体真实但**不覆盖数字**；项 10 对话修改 + 实时预览获 `S2`/`S3` 印证；项 11–14 部分印证（官方用「看图写码」而非「样式复刻」、单库共享未见文档、积分按 token 扣减但无成本对比）；项 16–17 确认厂商自述与零量化
* 对抗审查采纳的修正：① 所有数字表述统一保留「粗估／自述」限定，结论不写「节省 93%」；② 把「核心成效数字」从正文断言降级为 flagged 边界并置顶提示；③ 「测试集中在上线前」明确为上线闸，不写成取消测试；④ 平台能力与案例成效分两层引用

**C 阶段（闭环）**

* 同步面：`doc/bundles/index.md`（total_bundles / 计数行 / mermaid 节点 / 域节标题 / ai 表行）、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`（顺手修正既有计数漂移 117→119 并 +1 至 120）、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`（description + bullet + toctree）、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`
* 同组仓库存在其他并行会话未提交改动（`miaowu-miniprogram-launch-case/log.md`、`patterns.md`），本束不修改、不回退、不纳入本束提交

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / 777 束，frontmatter、计数行、节标题、分组表、toctree 五面一致 |
| toctree 完整性 | `python scripts/check-toctrees.py` | ✅ 全部 index.md 引用有效，所有内容文档均可达 |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 14034 个文件均为有效 UTF-8 |
| 资产基线口径 | `python scripts/check-asset-baseline.py` | ✅ 校验通过：基线口径一致，规模数字无矛盾，行尾归一自证成立（total_bundles=777；未提交新增 md 15 个被正确排除在 E-05 之外） |
| 链接门（主仓） | `python .agents/scripts/docs-metadata/check-links.py --paths ... --check-frontmatter-paths --no-cache` | ✅ 本地引用 1881 条全部存在；frontmatter 路径全部有效；0 断链（3 条既存目录链接警告在无关技能，不属本束） |
| 技能质量门 | `python .agents/scripts/retro-methodology/check-skill-quality.py --path .agents/skills/ai-delivery-team-slimming --score --threshold 100` | ✅ 100/100，32 项全 PASS，退出码 0 |
| 技能登记面 | `python .agents/scripts/retro-methodology/check-skill-registration.py` | ✅ count_drift=0，unregistered_native=0，toml_drift=0，changelog_missing=0 |
| Sphinx 全量构建 | `python -m sphinx -b dummy -E -q doc <temp>` | 进程超时移至后台（14k 文档全量构建耗时），未作为通过依据；toctree 完整性以 `check-toctrees.py` 为准 |

> **门禁结果以最后一次复跑输出为准**。本表只回填已实跑项；Sphinx 全量构建未完成，不以「通过」冒充。

## 2026-12-16 · 模式沉淀

`patterns.md` 中的「一人一项目」交付单元已独立沉淀入方法论模式库：

- 通用版模式文档：[one-owner-project-delivery-unit.md](../../../../../../../../../docs/retrospective/patterns/methodology-patterns/ai-collaboration/one-owner-project-delivery-unit.md)（去重比对 5 个候选：`human-ai-collaboration-70-30-rule`、`incremental-single-file-ai-development`、`five-gate-launch-acceptance`、`role-minimization-principle`、`single-output-work-slicing`；成熟度按库等级表重裁维持 L1-draft；入库 V 门 4 视角 6 条意见，采纳 5 / 部分采纳 1；入库版反模式扩为 7 条，并新增早期预警信号与四点适用前提）
- 伴生 TOML：`.meta/toml/docs/retrospective/patterns/methodology-patterns/ai-collaboration/one-owner-project-delivery-unit.toml`
- 三处索引：`ai-collaboration/index.md` toctree、`ai-collaboration/README.md` 表行、`methodology-patterns/index.md` 总表；本包 `patterns.md` 顶部已加沉淀说明并保留为案例版

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-software-delivery-pattern | msg=模式沉淀开始：把「一人一项目」交付单元独立化入方法论模式库 | ctx={"scenario":"knowledge","topic":"one-owner-project-delivery-unit","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261216-miaowu-software-delivery-pattern | msg=模式沉淀完成：模式文档 + 伴生 TOML + 三处索引 + 上游回写 | ctx={"pattern":"one-owner-project-delivery-unit","subarea":"ai-collaboration","v_opinions":6}
```
