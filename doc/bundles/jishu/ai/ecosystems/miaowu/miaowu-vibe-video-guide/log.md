# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-vibe-video-guide`（秒悟 Meoo 知识短片 / Vibe 视频制作指南：三档输入与分镜契约提示词）

* 微信公众号「秒悟Meoo」2026-11-17 公开教程文《B站爆火的知识短片，用 Meoo 就能做！（附提示词）》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 方法解读束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-three-input-modes / 02-prompt-anatomy / 03-heads-and-tails / 04-cost-and-boundaries / 05-adoption-checklist）+ `references/`（source-ledger：S1–S7 + F-001–F-052 + T-001–T-012；knowledge-map：三层地图 + 5 条四元组洞察 + 4 条迁移实践；verification：18 项 P0 核验）；**不设 `examples/`**（源文只有 5 段自然语言提示词，无安装步骤/代码/实测记录，两问可复现性判定均为否，见 knowledge-map §5）
* 状态：`status: flagged`——成本示例（1 分 36 秒 / 64080 积分 / 约 0.66 元/秒）为源文单源自述、无独立出处（P0 核验项 10 唯一 ❌）；投稿活动截止 2026-11-30 已过期

**R 阶段（事实采集）**

* `S1` 单篇厂商教程文为唯一事实源；2026-12-16 以浏览器 UA 直取，HTTP 200，正文 15,026 字符 / 54 段 / 9 图，无登录墙、验证码或付费墙
* 登记 52 条编号事实：页面事实 12 条（标题/账号/时间戳/URL/体量/结构/无作者与无广告标注/9 图与 4 段提示词/含 `auth_key` 链接/零成本明细/活动条款/零成片与实测），源文主张 40 条（导语 3、入口与模型 2、方式一 8、方式二 8、方式三 6、片头片尾 5、成本 3、活动与缺失 5）
* `S2`–`S6`（Meoo 官方文档：网页应用 / 支持模型 / 定价积分 / 素材中心 / 更新日志）用于交叉核验平台能力与计费口径；`S7` 为同库上游产品全景束

**I 阶段（洞察）**

* 5 条四元组洞察：I1 提示词是验收契约不是许愿 / I2 三种方式本质是三档输入 / I3 交付物从一条视频变为可编辑工程+成片 / I4 成本只能当示例量级不能当基准 / I5 官方能力与源文口径要分层
* 迁移层剥离出 4 条脱平台实践（M1 分镜契约提示词 / M2 三档输入决策 / M3 模板变量绑定 / M4 成本与验收双表）

**E 阶段（萃取）**

* 12 条构造物（T-001–T-012）：三档输入决策表、五段式提示词骨架、时间轴分镜表、模板变量绑定规则表、可编辑网页交付契约、成本估算模板、片头/片尾改造表、成片验收清单、三档迭代策略、证据分层表、活动时效检查、安全与版权红线
* 新增的是**判据、模板、边界与清单**，不是新事实；平台能力一律回指官方文档（`S2`–`S6`）
* 同步萃取原生 Skill `vibe-video-prompt-design`（`.agents/skills/vibe-video-prompt-design/`），见该目录 `SKILL.md`

**V 阶段（对抗审查）**

* 18 项 P0 核验：**12 项 ✅ / 5 项 ⚠️ / 1 项 ❌**（详见 `references/verification.md`）
* 关键发现：项 10 成本示例在官方定价页与公开检索中无法独立复核（官方仅公开套餐月费与积分扣减标准，未公开积分包单价；按 Pro 套餐反推约 ¥0.79/秒，与源文 0.66 元/秒口径不同）→ 唯一 ❌，触发 `status: flagged`；项 5–6 证实「网页应用」入口与 `Qwen4-Max` / `Kimi K3.1 Pro` 模型；项 9 证实素材制作与素材中心；项 7–8 检索「极致模式」「录制成 WebM」在已取官方文档与更新日志均未命中；项 12 确认活动截止 2026-11-30 已过期；项 13 确认示例提示词内嵌带 `auth_key` 的 BGM 链接；项 17 确认全文无成片、无实跑记录
* 对抗审查采纳的修正：① 成本表述统一改为「源文示例口径，不可当基准」，index 顶部置顶提示；② 「极致模式」「录制成 WebM」「可编辑网页 + 工程包」明确标注为源文口径 / 提示词要求，不写成平台承诺；③ 不复制带 `auth_key` 的完整链接；④ 活动表述标注已过期；⑤ 不设 `examples/`，不把示例提示词包装成已实测示例

**C 阶段（闭环）**

* 同步面：`doc/bundles/index.md`（total_bundles / 计数行 / mermaid 节点 / 域节标题 / ai 表行，与并行会话新增的 `enterprise-ai-efficiency-workshop` 合并后为 780 束）、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`（description + bullet + toctree）、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`（知识短片 / Vibe 视频 / 分镜契约 / 分镜时间轴 / 极致模式 / Qwen4-Max / Kimi K3.1 Pro / 可编辑网页）
* 同组仓库存在其他并行会话未提交改动（`miaowu-anxun-zhiyan-case/log.md`、`patterns.md`、`jishu/ai/practice/index.md`、`jishu/ai/practice/enterprise-ai-efficiency-workshop/` 与主仓报告草稿），本束不修改、不回退、不纳入本束改动

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / 780 束，frontmatter、计数行、节标题、分组表、toctree 五面一致 |
| toctree 完整性 | `python scripts/check-toctrees.py` | ✅ 全部 index.md 引用有效，所有内容文档均可达（本束补齐 `log.md` 与 concepts/references 索引 toctree 后复跑通过） |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 14080 个文件均为有效 UTF-8 |
| 资产基线口径 | `python scripts/check-asset-baseline.py` | ✅ 校验通过：基线口径一致，规模数字无矛盾，行尾归一自证成立（total_bundles=780；未提交新增 md 31 个被正确排除在 E-05 之外） |
| 链接门（知识包） | 子模块 cwd 下 `check-links.py --path doc/bundles/.../miaowu-vibe-video-guide --check-frontmatter-paths --no-cache` | ✅ 15 个 md、81 条内联链接（本地引用 75 / 外部 6 未检）、frontmatter 路径全部有效、0 断链 |
| 链接门（主仓） | `python .agents/scripts/docs-metadata/check-links.py --paths <本束+技能+报告> --check-frontmatter-paths --no-cache` | ✅ 7 个 md、471 条本地引用全部存在、frontmatter 路径全部有效、0 断链（跳过 1 条散文化 source） |
| 技能质量门 | `python .agents/scripts/retro-methodology/check-skill-quality.py --path .agents/skills/vibe-video-prompt-design --score --threshold 100` | ✅ 100/100，退出码 0 |
| 技能登记面 | `python .agents/scripts/retro-methodology/check-skill-registration.py` | ✅ 本技能四面均对齐（完整Skill 声明=实际=102，本技能行与 TOML 镜像、CHANGELOG v1.130 均在位，count_drift=0、toml_drift=0、changelog_missing=0）；报告 `unregistered_native=1` 为并行会话的 `ai-workflow-first-run`，不属本束，未修改 |

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-vibe-video-guide | msg=知识沉淀开始：学习微信公众号「秒悟Meoo」2026-11-17 知识短片教程并产出 OKF 束 + Skill + 报告 | ctx={"scenario":"knowledge","topic":"miaowu-vibe-video-guide","depth":"deep"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S1 | event=SCENARIO_DETECTED | session=sc-20261216-miaowu-vibe-video-guide | msg=识别为知识沉淀场景 | ctx={"scenario":"knowledge"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261216-miaowu-vibe-video-guide | msg=选择链路 R→I→E→V→C（不引入 F，不设 examples/） | ctx={"chain":"R-I-E-V-C"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261216-miaowu-vibe-video-guide | msg=知识沉淀完成：OKF 束 + 原生 Skill + 复盘报告 | ctx={"bundle":"miaowu-vibe-video-guide","facts":52,"verification":"12✅5⚠️1❌","skill":"vibe-video-prompt-design"}
```
