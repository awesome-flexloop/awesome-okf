# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-digital-book-guide`（秒悟 Meoo 数字图书 Skill 指南：把一本书做成可听、可看、可玩的互动阅读）

* 微信公众号「秒悟Meoo」2026-11-26 公开文章《满屏文字的电子书，还能这样读？》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 教程解读束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-book-types-and-skills / 02-demo-case-shushu-dongwu / 03-production-workflow / 04-reuse-and-boundaries / 05-adoption-checklist）+ `references/`（source-ledger：S1–S7 + F-001–F-060 + T-001–T-008；verification：20 项 P0 核验 12✅8⚠️0❌；knowledge-map：三层地图 + 5 条四元组洞察 + 4 条迁移实践）；**不设 `examples/`**（源文无命令/配置/素材规格/可访问示例，两问可复现性判定均为否，见 knowledge-map §5）
* 状态：`status: draft`——源文是平台方官方公众号产品教程，无任何成效/价格/模型/耗时数据；三款 Skill 名称未在官方文档列出（核验项 9 ⚠️）；示例书《数数动物》经核验为 CC BY 3.0 开放授权故事书（S7）

**R 阶段（事实采集）**

* `S1` 单篇厂商教程文为唯一事实源；2026-12-16 直取，HTTP 200，正文 1,825 字符 / 33 段 / 11 图，无登录墙、验证码或付费墙
* 登记 60 条编号事实：页面事实 12 条（标题/账号/时间戳/URL/体量/配图/无作者与无广告/无成本与效果信息/无第三方引用/阅读原文为跟踪域名/页面引导图/图片图注），源文主张 44 条（三款 Skill 与两类人群 8、示例玩法 12、制作流程与检查 16、复用与首次尝试 8），缺失披露 4 条
* `S2`–`S5`（Meoo 官方文档）用于交叉核验 Skill 定义、技能市场「行业应用」、网页应用载体与定价；`S6` 为同库上游；`S7`（Global Storybooks 0327）用于核验示例书《数数动物》的存在与 CC BY 3.0 授权

**I 阶段（洞察）**

* 5 条四元组洞察：I1 同源三层互动不是外挂小游戏 / I2 被 Skill 固化的是书型规则 / I3 完整性检查要卡在预览之前 / I4 复用的单位是体验壳 / I5 第一本先选有权使用且资料齐全的书
* 迁移层剥离出 4 条脱平台实践（M1 书型最小单元表 / M2 素材清单+登记+缺项清单 / M3 预览三查 / M4 体验壳与内容层分离）

**E 阶段（萃取）**

* 8 条构造物（T-001–T-008）：书型最小单元表、四步对账表、三款书型素材清单、体验壳/内容层分离表、预览三查验收单、同源判定三问、适用性四问、首次尝试选书三条过滤
* 新增的是**判据、模板、边界与清单**，不是新事实；平台能力一律回指官方文档（S2–S5）
* 同步萃取原生 Skill `book-to-interactive-reading`（`.agents/skills/book-to-interactive-reading/`），见该目录 `SKILL.md`

**V 阶段（对抗审查）**

* 20 项 P0 核验：**12 项 ✅ / 8 项 ⚠️ / 0 项 ❌**（详见 `references/verification.md`）
  * 8 项 ⚠️：三款 Skill 名称未见官方文档（项 9）、图书 Skill 机制仅见源文（项 10）、阅读原文为跟踪域名（项 11）、手册需扫码获取（项 12）、模型未披露（项 15）、书型素材规则仅源文（项 17）、交互细节仅截图（项 18）、授权提醒仅一句（项 20）
* 关键发现：项 5–8 证实 Skill 机制/技能市场分类/网页应用载体存在；项 13 证实示例书为 CC BY 3.0 开放授权故事书；项 14、16 确认源文无任何价格/模型/效果/耗时数据
* 对抗审查采纳的修正：① 全束加注「三款 Skill 名称未在官方文档核实」；② 不把示例书开放授权推广为「所有绘本可上传」；③ 把「互动题有据可查」限定为「回指原书内容」而非评测；④ 不引用任何效果/成本/时长；⑤ 封面图注/配图一律标「截图仅见原文」

**C 阶段（闭环）**

* 同步面：`doc/bundles/index.md`、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`
* 主仓面：新增 Skill `book-to-interactive-reading` 与四处登记、复盘报告与索引、spec 四件套

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 通过：9 域 / 65 组 / 787 束（快照，含并行会话在建束），frontmatter、计数行、节标题、分组表、toctree 五面一致（退出码 0；并行会话持续新增束时计数会再次漂移，以最后一次复跑为准） |
| toctree 完整性 | `python scripts/check-toctrees.py` | ⚠️ 脚本退出码 1，但 48 处问题**全部来自并行会话在建束**（`miaowu-digital-art-guide`、`miaowu-online-exhibition-guide`、`miaowu-remix-video-guide`、`miaowu-treasure-tool-awards`、`miaowu-xiaohongshu-minitool-guide` 缺失 index/log 或 toctree 未收录）；**`miaowu-digital-book-guide` 零命中** |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 通过：14,174 个文件均为有效 UTF-8（退出码 0） |
| 资产基线口径 | `python scripts/check-asset-baseline.py` | ✅ 通过：基线口径一致，规模数字无矛盾（退出码 0） |
| 链接门（子模块束） | `check-links.py --path doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-digital-book-guide --check-frontmatter-paths` | ✅ 通过：15 个 Markdown / 本地引用 80 个全存在 / frontmatter 路径 15 文件有效（退出码 0） |
| 技能质量门 | `check-skill-quality.py --path .agents/skills/book-to-interactive-reading --score --threshold 100` | ✅ 100/100（退出码 0） |
| 技能登记面 | `check-skill-registration.py` | ✅ 通过：count_drift=0 / cross_surface=0 / unregistered_native=0 / changelog_missing=0 等全 0（退出码 0） |

> **门禁结果以最后一次复跑输出为准**。本表只回填已实跑项。`check-toctrees.py` 红灯源自并行会话的在途束，非本束引入，按共享工作树纪律不代改他人产出。

## 2026-12-16 · 信号

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-digital-book | msg=方法论编排开始：秒悟 Meoo 数字图书 Skill 指南 → OKF Wiki + Skill + 报告 | ctx={"scenario":"knowledge","topic":"miaowu-digital-book-guide","depth":"standard"}
```
