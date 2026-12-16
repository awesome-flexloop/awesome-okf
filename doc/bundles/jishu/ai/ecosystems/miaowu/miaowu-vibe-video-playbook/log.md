# 更新日志

## 2026-12-16

**New Bundle**: 新增 `miaowu-vibe-video-playbook`（Meoo 官方 Vibe 视频指南站：三路径实操、11 条提示词库与 48 字段内容绑定模板）

* 源：Meoo 官方活动教程站 `https://wgtj69pe2czx.events.meoo.com/`（页脚标注「内容更新：2026.11.17」）的 5 条渲染路由（首页 / 制作教程三路径 / 提示词库 / 案例灵感 / FAQ）与站点 SPA bundle 内嵌教程原稿（20,022 字符）及数据数组，经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 操作教程束
* 结构：`index.md` + `log.md` + `insights.md` + `patterns.md` + `concepts/`（00-overview / 01-three-paths / 02-prompt-library / 03-content-binding-template / 04-case-gallery / 05-recording-and-faq / 06-adoption-checklist）+ `references/`（source-ledger：S1–S9 + F-001–F-064 + T-001–T-012；knowledge-map：三层地图 + 5 条四元组洞察 I1–I5 + 4 条迁移 M1–M4 + examples 两问判定；verification：20 项 P0 核验）；**不设 `examples/`**（站点只有自然语言提示词与操作步骤，无工程源码/实跑记录，两问判定均否，见 knowledge-map §5）
* 状态：`status: flagged`——单源同源（一个官方活动子域 + 其前端产物）、提示词未实跑、无成本/效果/成功率数据（核验项 17–18 ❌、6–7 与 15 ⚠️；项 5、8 已于 2026-12-16 补验 ✅）

**R 阶段（事实采集）**

* 2026-12-16 直取 7 条渲染路由：均可访问、无登录墙/验证码/付费墙；SPA 为 Vite 构建（`assets/index-BULwunMe.js`，516 KB），`document.title` 运行时设为「Meoo Vibe 视频制作教程 · 让想法动起来」
* 从 bundle 提取内嵌教程原稿 `bh`（20,022 字符）与三组数据数组：提示词 11 条、案例 11 条、FAQ 6 条；案例分类计数 8/2/1；案例录制格式 5 `.mp4` / 6 `.webm`
* 登记 64 条编号事实：页面事实 16 条（标题/导航/徽标/四板块/6 精选案例/SPA/7 路由/页脚/内嵌原稿/本地素材引用/教程免责/数据计数/双版 FAQ/录制格式/凭证链接/视觉参考与外链域名）；站点与内嵌原稿主张 48 条（定义 5 + 三路径与关键词 12 + 提示词库详目 14 + 内容绑定模板 8 + 案例 4 + 录制 FAQ 5，含 1 条 derived 规格互锁 F-055）
* `S7` 官方文档入口（docs.meoo.com）与 `S9` 平台首页（meoo.com）仅作为页面挂接入口记录；`S8` 为同主题微信文章版知识包 `miaowu-vibe-video-guide`，作对照不重复计事实

**I 阶段（洞察）**

* 5 条四元组洞察：I-1 关键词是能力路由 / I-2 选路要显式前置 / I-3 固定提示词×内容文档=内容合同 / I-4 录制-格式是独立交付链 / I-5 11 个案例是三维参照而非能力证明
* 迁移层剥离 4 条脱平台实践（M1 内容绑定提示词 / M2 选路决策 / M3 首句槽位化 / M4 录制交付检核）

**E 阶段（萃取）**

* 12 条构造物（T-001–T-012）：三路径选路表、关键词触发表、写法选择表、提示词分类矩阵、内容绑定契约、48 字段清单、规格互锁表、素材先后序决策表、录制导出检核表、证据分层表、授权与安全红线表、案例观察法表
* 新增的是**判据、模板、边界与清单**，不是新事实；站点口径与提示词要求一律分层记录
* 同步萃取原生 Skill `content-binding-prompt-template`（`.agents/skills/content-binding-prompt-template/`），见该目录 `SKILL.md`

**V 阶段（对抗审查）**

* 20 项 P0 核验：**15 项 ✅ / 3 项 ⚠️ / 2 项 ❌**（含 2026-12-16 外链与官方文档补验，详见 `references/verification.md`）
* 关键发现：项 5 经 2026-12-16 官方文档全量检索补验（`guides/choose-model` 命中「极致模式」=生成模式 快速/适中/极致；`features/models` 收录 `Kimi K3.1 Pro`）升 ✅；项 6–7 的「关键词触发专属技能」「录制导出/captureStream」仍降级为站点教程口径或提示词要求；项 8 外链 2026-12-16 补验 11/11 HTTP 200（升 ✅）；项 11–13 机械复核 48 字段、5 条绑定规则与规格互锁；项 14 确认 `auth_key` 凭证链接存在且本束未复制完整 URL；项 16 确认站点无成本数字；项 17–18 判 ❌（无效果/成功率数据、无工程源码与实跑记录）→ `status: flagged`
* 采纳修正：置顶单源提示；双版本 FAQ 不合并；不设 `examples/`；不引用兄弟束的「0.66 元/秒」；外链只记域名路径不声张可用

**C 阶段（闭环）**

* 同步面：`doc/bundles/index.md`（788 束 / jishu 586 / ai 337）、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`（ai 337 / ecosystems 130）、`doc/bundles/jishu/ai/ecosystems/index.md`（miaowu 24 + 行描述）、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`（description + bullet + toctree）、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`（Vibe 视频指南 / 三路径 / 提示词库 / 内容绑定提示词 / 内容绑定模板 / 产品内容介绍 / 分镜契约 / 规格互锁 / 录制导出）
* 同组仓库存在并行会话未提交改动（`miaowu-treasure-tool-awards/log.md`、`patterns.md`），本束不修改、不回退、不纳入本束改动

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / 788 束，frontmatter、计数行、节标题、分组表、toctree 五面一致 |
| toctree 完整性 | `python scripts/check-toctrees.py` | ✅ 全部 index.md 引用有效，所有内容文档均可达 |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 14,199 个文件均为有效 UTF-8 |
| 规模基线 | `python scripts/check-asset-baseline.py` | ✅ 校验通过（基线口径一致、规模数字无矛盾、行尾归一自证成立） |
| 规模基线自检 | `python scripts/check-asset-baseline.py --self-test` | ✅ 自检通过（20 项 PASS，含本次新增 2 条 forbidden 探针） |
| 门禁误判修复 | `scripts/check-asset-baseline.py` | ✅ forbidden 匹配由「全文数字拼接子串」改为「独立数字 token 边界匹配」，`19 组 | 337 | 337 束` 的拼接片段不再误判为引用旧快照值 `9337` |
| 链接检查（束内） | `python ../../.agents/scripts/docs-metadata/check-links.py --path doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook` | ✅ 16 文件 / 78 本地引用全部有效（7 外部链接未联网核验） |
| 链接检查（报告） | `python .agents/scripts/docs-metadata/check-links.py --path docs/retrospective/reports/research/knowledge-content/retrospective-meoo-vibe-video-playbook-20261216.md` | ✅ 12 本地引用全部有效 |
| 报告分类归属 | `python .agents/scripts/retro-methodology/check-report-categorization.py` | ✅ 所有报告均已正确归入分类子目录 |
| Skill 质量门 | `check-skill-quality.py --path .agents/skills/content-binding-prompt-template --score --threshold 100` | ✅ 100/100 |
| Skill 登记面 | `python .agents/scripts/retro-methodology/check-skill-registration.py` | ✅ count_drift=0，cross_surface=0，unregistered_native=0，toml_missing_native=0，toml_drift=0，orphan_mirror=0，changelog_missing=0 |
| 模式独立沉淀（G3 入库） | `python .agents/scripts/retro-methodology/check-pattern-quality.py --path docs/retrospective/patterns/methodology-patterns/ai-collaboration/pattern-content-binding-prompt-template.md` | ✅ 100/100（28 项全通过）；三处索引已登记（ai-collaboration/index.md、ai-collaboration/README.md、methodology-patterns/index.md）+ CATEGORIES.md 重建，上游回写完成；通用版 L1-draft，沉淀 session `sc-20261216-miaowu-vibe-video-playbook-pattern` |

**模式独立沉淀 CMD-LOG**

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261216-miaowu-vibe-video-playbook-pattern | msg=方法论编排开始：内容绑定提示词模式独立沉淀入方法论模式库 | ctx={"scenario":"knowledge","topic":"content-binding-prompt-template","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261216-miaowu-vibe-video-playbook-pattern | msg=模式入库完成：内容绑定提示词（L1-draft），三处索引登记 + 上游回写 + 入库 V 门 6 条意见 | ctx={"pattern":"docs/retrospective/patterns/methodology-patterns/ai-collaboration/pattern-content-binding-prompt-template.md","toml":".meta/toml/docs/retrospective/patterns/methodology-patterns/ai-collaboration/pattern-content-binding-prompt-template.toml","indices":["ai-collaboration/index.md","ai-collaboration/README.md","methodology-patterns/index.md"]}
```

**补验记录（2026-12-16 · 核验项 5 官方文档 / 核验项 8 外链）**

* 逐条 GET 11 个「原作品」外链：**11/11 返回 HTTP 200**；8 个页面标题与案例主题一致，3 个为 SPA 通用/占位 title（`dv5mc9uog7cs`「meoo」、`w5aa4988nff7` 与 `pxgdbnbwj8p3`「meoo-app-name」）
* 官方文档全量检索（docs.meoo.com 81 页）：`guides/choose-model`（lastmod 2026-12-01）命中「极致模式」——生成模式可选快速/适中/极致、极致模式下可抽帧/浏览器预览检查画面；`features/models` 与 `changelog` 收录 `Kimi K3.1 Pro` → 核验项 5 由 ⚠️ 更新为 ✅（教程推荐组合仍不等于效果承诺）
* 未命中项：官方文档 81 页无「Vibe 视频技能 / 关键词触发」与「录制导出 / captureStream / MediaRecorder」条目（`features/skills` 仅「上传/配置技能」、`features/asset-center` 与 `changelog` 仅素材「视频生成」）→ 核验项 6–7 仍为 ⚠️
* 授权复核（项 15）：官方用户协议 `/legal/terms-of-service` 4.2「通过本服务创建的应用归您所有……发布后许可我们及本服务其他用户使用该应用」与 4.2.2「您的内容」知识产权归属及原创/已获合法授权承诺可佐证权属与授权义务，但活动「提交即授权二次传播」仍为站点自述 → 维持 ⚠️
* 结论：20 项分布更新为 **15 ✅ / 3 ⚠️ / 2 ❌**（`status: flagged` 不变：项 17–18 ❌）；边界：官方文档仅证明模型/模式名称存在，不构成效果、成功率或授权背书
* 外链门禁：`python ../../.agents/scripts/docs-metadata/check-links.py --path doc/bundles/jishu/ai/ecosystems/miaowu/miaowu-vibe-video-playbook --check-external` → ✅ 7 个外部链接全部可达
