# 更新日志

## 2026-12-13

### 续修（登记面收口）
- 复核发现 2026-12-12 的 V 阶段 P0「已登记」声明未完全落地：`doc/index.md` 两处仍为 766，`README.md` 徽章仍为 767（正文与合计已是 768）
- 已修正：README 徽章 767→768；`doc/index.md` 两处 766→768；与总索引 frontmatter 768 对齐
- 检索词典：`doc/_search/okf-userdict.txt` 增补「奥维德」「爱经」「欲经」「卡玛苏特拉」，避免中文连写查询切词 0 命中

### 复核（本次实跑）
- `scripts/check-bundles-index.py`：通过（9 域 / 65 组 / 768 束，五面一致）
- `scripts/check-toctrees.py`：本束与 `doc/bundles/sheke` 域全量通过
- 单包 Sphinx `-b dummy`：24 个源文件构建成功，0 错误/0 警告
- 束内相对链接 167 条：0 断链
- facts.md：211 条事实编号齐全；束内引用 1008 处，本地未定义 0；`references/04` 的 F-ANCIENT-030、F-WEST-033～036 为 classics-reading 跨包引用，已在目标包核实存在
- UTF-8/BOM 与 frontmatter：24 个文件、20 个 frontmatter 块均通过

### 说明
- README 徽章曾在本轮被并行会话回写为 767，已再次校正为 768；若后续并行提交再次覆盖，以总索引 frontmatter 为准

## 2026-12-12

### 创建
- 初始化 ars-amatoria-reading bundle（落点：`doc/bundles/sheke/sexology/`，经用户确认"奥维德《爱经》为主、印度《欲经》与本库房中文献作对照坐标"）
- R 阶段：三路子代理并行联网调研（《爱经》检索路 / 《欲经》检索路 / 三方对照检索路），采集 211 条带信源事实（F-ARS 19 / F-EXI 12 / F-REC 16 / F-CHN 16 / F-SCH 10 / F-TXT 20 / F-KS 14 / F-KST 14 / F-KSC 13 / F-KSW 16 / F-KSCN 14 / F-CMP 16 / F-POW 9 / F-CEN 10 / F-RES 12），信源登记 A1—A57、K1—K39、X1—X39（含空号说明），G1 质量门通过
- I 阶段：6 条四元组洞察（I-1 合法性锚在读者设定 / I-2 第三卷的女性读者是构造位置 / I-3 中文"爱经"是两条书名—文本链 / I-4 三方权威来源与制度后果不同 / I-5 被禁史与被研究史相反 / I-6 规模数字分歧本身是知识），G2 质量门通过
- E 阶段：落盘 bundle 根 index.md、facts.md、insights.md、log.md，concepts/ 10 篇、examples/ 3 篇、references/ 4 篇及三个子目录 index.md

### 结构
- index.md：OKF v0.2 frontmatter（type OKF、status draft、stale_after 2027-12-12）+ 内容边界声明 + 📚快速导航 + 🚀分读者路径 + 🎯定位对比表（与 classics-reading、fangzhong-bajia-reading、mawangdui-fangzhong-reading、弗洛姆《爱的艺术》分工）+ 📖推荐学习路径 + hidden toctree
- facts.md：211 条事实按十五板块分组制表，事实编号与信源编号两级可回查，文末附三路信源登记表；【待核验】条目原样保留；含两处对任务预设的【订正】（"militat omnis amans"出自 Amores 1.9.1；《埃涅阿斯纪》开篇戏仿在 Amores 1.1.1—4）
- insights.md：6 条四元组洞察 + 知识地图（mermaid）
- concepts/：00 阅读地图、01 成书与版本、02 三卷讲读、03 放逐与制度、04 接受史与审查史、05 中文译介、06 学术研究地图、07《欲经》对照、08 三方对照、09 阅读边界与伦理
- examples/：01 选书实操、02 精读示范、03 分阶段阅读计划
- references/：01 原文与译本信源、02 学术研究信源、03 中文版本与研究信源、04 关联 bundle 交叉引用
- log.md：本文件

### 调研来源摘要
- 《爱经》检索路：Loeb Classical Library LCL 232、The Latin Library 三卷与 Remedia、Dickinson Classics Online（肖馨瑶译注）、Goold《The Cause of Ovid's Exile》、Hejduk 导言、James、OUP Hollis、CUP Gibson、中国作家网 2024／2019／2022 三篇、澎湃 2024、国家社科基金报告、各高校 OPAC 与图书数据库
- 《欲经》检索路：OUP Doniger & Kakar 2002 授权预览、Doniger 两篇论文、Matringe 2017、剑桥 Jayamaṅgalā 写本目录、NYPL 1885 目录、Project Gutenberg #27827、内蒙古大学出版社 2007 与辽宁教育出版社 2011 两个中译本书目
- 三方对照检索路：Stanford Encyclopedia of Philosophy、《汉书·艺文志》电子文本、孙孝忠《战国秦汉的房中文献概述》、高罗佩《中国古代房内考》书评与中译附录、Shusterman《Ars Erotica》书评、Hardgrove、Grant、孟宪武等比较研究
- 未取到：维基百科中英文版相关条目（WebFetch 返回空）、Cambridge Core 图书页（安全验证拦截）、OUP 官网页（返回空，官方简介改由零售商转录页取用并标注为转录）

### 方法说明
- 七概念链路：场景 4 知识沉淀 R（调研）→ I（洞察）→ E（落地本 bundle）→ V（对抗审查）→ C（落盘收尾，未提交）
- 事实描述纯客观登记，不含因果推断词；争议条目（成书年代四说、行数两组口径、体位 64／65 并列、另附节数 67 口径、lex Papia Poppaea 年份两说、海关查扣年份两说）如实并列，不择一
- 未获权威信源确认者保留【待核验】标注，未作断言；中译本 ISBN、底本、行号等一律以可核验书目为准，查不到即标注
- 原文引用遵守学术引介尺度：仅引篇名、卷行号范围、核心命题与少量代表性短句，无露骨描写

### V 阶段（对抗审查与修正）
- 独立评审员按四视角（魔鬼代言人／新人／老板／未来）只读审查，结论「有条件通过」，给出 1 项 P0 + 6 项 P1 + 9 项 P2
- P0（索引未登记）：已在 `sheke/sexology/index.md` 分组导航表与 toctree、`sheke/index.md`、`doc/bundles/index.md`（frontmatter／计数行／域节标题／分组表束数列／概览 mermaid 五面）、`README.md`、`doc/index.md` 完成登记，sexology 5→6 束、sheke 100→101 束、总计 767→768 束
- P1 修正：①Circus 误译「马赛」→「赛车场」；②时代文艺 2013 版不再归入戴译再版链，改为「译者与底本台账未登记【待核验】」；③「67 节」改标为节数口径而非体位数口径；④references 用途列按 facts.md 信源栏逐行反查，删除失配 F 编号（复检失配数 0）；⑤references/04 事实总数 190→211；⑥三步法出处按目标文件实际表述改写
- P2 修正：丙／丁级版本线索标注、lex Iulia de adulteriis coercendis 年份加【待核验】、James 论文年份统一为「印刷卷期 2008，剑桥页面另标 2013-02-28 在线发布」、中文入门路径首推改为 2024 年译注、验收问题括注补全、落盘口吻清理、18 个内容文件 verified 时间戳更新为 2026-12-12T22:30:00+08:00
- 机械校验：束内相对链接与跨包链接全部可达（0 断链）、无绝对路径链接、无未定义 F 编号、frontmatter 字段齐备

### 已知限制
- 并列口径（成书年代四说、行数两组、体位 64／65 与节数 67、lex Papia Poppaea 年份两说、海关查扣年份两说）目前在多篇重复登记，尚未收敛为 facts.md 单一主表，后续维护时需同步各处
- 拉丁原文行号与引文未逐字对照校勘本（需 Loeb／Teubner 原书），本轮只核 F 编号与台账一致性
- 本束未提交、未推送；提交需用户另行授权
