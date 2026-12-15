# 更新日志

## 2026-12-15

**New Bundle**: 新增 `miaowu-ai-support`（秒悟 Meoo AI 客服与工单升级教程）

* 微信公众号「秒悟Meoo」2026-12-02 公开文章《Meoo 上线 AI 智能客服！》经 `seven-concepts-cmd`（知识沉淀场景，R→I→E→V→C）转化为 OKF v0.2 操作型教程束
* 结构：`index.md` + `log.md` + `concepts/`（00-overview / 01-two-channels-and-names / 02-screenshot-first-triage / 03-escalation-to-ticket / 04-three-question-families / 05-error-playbook / 06-ask-effectively / 07-boundaries）+ `references/`（source-ledger：S1–S8 + F-001–F-038 + T-001–T-012；knowledge-map：三层地图 + 5 条四元组洞察 + 4 条迁移实践；verification：18 项 P0 核验）；**不设 `examples/`**（源文无命令流/配置片段/输入输出，两问可复现性判定均为否，见 knowledge-map §5）

**R 阶段（事实采集）**

* `S1` 单篇厂商公告为唯一事实源；2026-12-15 以公开浏览器加载（标题与正文完整可见），无登录墙/验证码/付费墙，未保存全文镜像、未逐字转录
* 登记 38 条编号事实：页面事实 8 条（标题/账号/时间戳/URL/体量 776 字符与 31 行/章节结构/零量化/未给模型与知识库范围），源文主张 30 条（命名与入口 6、截图与排查 4、转人工与工单 6、三类场景 11、负向事实 3）
* `S2`（官方 FAQ）用于交叉核验；`S6`–`S8`（IT之家/新京报/潮新闻）仅对「平台身份与发布时间」提供独立背书，不覆盖 AI 客服本身

**I 阶段（洞察）**

* 5 条四元组洞察：I1 双名是渠道化命名而非笔误 / I2 卖点不是"答得快"而是"交接无损" / I3 三类问题对应三种信息缺口，只有证据类真需要截图 / I4 客服回答质量继承知识库术语一致性（官方内部「云函数 vs 边缘函数」分裂）/ I5 「何时该提工单」本有官方数字判据，AI 客服只是把它变成可对话入口
* 迁移层剥离出 4 条脱平台实践（M1 AI 客服选型四问 / M2 提问按缺口分三型 / M3 报错提报四要素 / M4 公告与 FAQ 合读法）

**E 阶段（萃取）**

* 12 条构造物（T-001–T-012）：渠道→名称映射、入口可用性判定、提问四要素模板、证据四级分级、转人工三段式、工单摘要自查四问、三类信息缺口分类器、五类报错→FAQ 条目索引、四条升级判据、AI 客服选型四问、公告与 FAQ 合读法、术语双写规则
* 新增的是**判据、模板、分级与索引**，不是新事实；平台能力不二次断言，能回指官方 FAQ 的一律回指

**V 阶段（对抗审查）**

* 18 项 P0 核验：结论为 **7 项 ✅ / 5 项 ⚠️ / 3 项 ❌（单源）/ 3 项补充核验**（详见 `references/verification.md`）
* 关键发现：#5、#6 双名与三入口在官方 FAQ 中**完全未收录**，降级为 `single-source`；#8「提交工单＋客服协助」获官方 FAQ 两处印证；#10「冻结应用」官方口径更细（**30 天**数据可恢复窗口）；#16「SSL 卡在申请中」官方给出**10–30 分钟签发 / 超 1 小时提工单**的数字阈值，成为本束「公告＋FAQ 合读法」的最强证据；#14 发现官方内部术语分裂（`S2` 边缘函数 vs `S4`/`S5` 云函数）；#13「积分包」在官方口径中**无对应概念**（仅「每日赠送积分有效期 7 天」）；#7 确认源文零量化
* 对抗审查采纳的修正：① 将「小 Me 与喵仔是否同一机器人」从正文断言改为放弃核验项；② 05 章原拟统一使用「云函数」，改为双写「云函数（边缘函数）」；③ 06 章「不问截图」原则加上「路径类」限定，避免与 02 章的截图主张冲突

**C 阶段（闭环）**

* **门禁**：见下方门禁表；本束写作与门禁运行期间，同组另有在途产物（`miaowu-cloud-readiness`、`miaowu-miniprogram-launch-case`）由并行会话持续写入，本条目只声明本束自身的登记增量，不回改他方内容与计数
* 同步面：`doc/bundles/index.md`（frontmatter / 计数行 / mermaid 节点 / 域节标题 / ai 表行）、`doc/bundles/jishu/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/ecosystems/index.md`、`doc/bundles/jishu/ai/ecosystems/miaowu/index.md`（bullet + toctree + description）、`doc/index.md`、`README.md`、`doc/bundles-knowledge-system.md`、`doc/_search/okf-userdict.txt`

**门禁**

| 门 | 命令 | 结果 |
|---|---|---|
| 总索引对账 | `python scripts/check-bundles-index.py` | ✅ 9 域 / 65 组 / 776 束，五面一致（含同组并行会话同期落盘的束） |
| toctree 完整性 | `python scripts/check-toctrees.py` | ✅ 全部 index.md 引用有效，所有内容文档均可达 |
| UTF-8 | `python scripts/check-utf8.py` | ✅ 14019 个文件均为有效 UTF-8 |
| 本束链接自检 | 本地脚本扫描 97 条相对链接 + 2 条 frontmatter `resource` | ✅ 0 断链（首轮发现 7 处跨束链接少退一级，已修正；另将 2 处指向同期未提交兄弟束的链接改为纯文本，避免提交后指向不存在的目标） |
| Sphinx 全库构建 | `python -m sphinx -b dummy -E -q doc _build/dummy` | ✅ **exit 0**；全库 25 条告警中**与本束相关的为 0 条**（告警集中在 `zhexue/methodology/first-principles` 的既有 `myst.header` / `docutils` 项） |

> **门禁结果以最后一次复跑输出为准**。本表在写作时不预填状态：五项均为提交前后实跑所得；Sphinx 一项在全库构建完成后回填，未完成的阶段不以「通过」冒充。
