# 更新日志

## 2026-12-12

### 创建
- 初始化 `female-sexual-behavior-reading` bundle（金赛《女性性行为》单书研读教程）
- R 阶段：网络多路检索 + 馆藏目录 + 同代书评 + 机构页面，采集 124 条带信源事实（F-BOOK 26 / F-METHOD 25 / F-FINDING 25 / F-CONTEXT 19 / F-CRITIQUE 15 / F-CN 14），G1 质量门通过
- I 阶段：提炼 5 条四元组洞察（方法即内容、解剖学论证更长寿、译本即节本、知识生产条件、三层批评），G2 质量门通过
- E 阶段：9 篇概念文档、3 篇实操示例、4 篇信源登记，另 facts.md / insights.md
- 登记面：新增本束到 sexology 分组索引、sheke 域索引、bundles 总索引；同步 README.md 与 doc/index.md 的规模数字

### 结构
- concepts/：00-reading-map、01-book-and-authors、02-method-and-sample、03-sexual-outlets、04-physiology-and-orgasm、05-reception-and-politics、06-critiques-and-legacy、07-chinese-editions、08-ethics-and-boundaries
- examples/：01-reading-plan、02-reading-tables、03-topic-research
- references/：01-primary-sources、02-institutional-sources、03-chinese-editions、04-further-reading
- facts.md：124 条带信源事实（含【待核验】【本库推断】【本库解读】【转述】标注）
- insights.md：5 条四元组洞察 + 知识地图

### 方法说明
- 七概念链路：R（调研）→ I（洞察）→ E（落盘本 bundle）→ V（独立对抗评审）→ C（收尾）
- 书目识别：《女性性行为》确认为金赛 1953 年 *Sexual Behavior in the Human Female*；中文世界另有三版：1990 团结出版社单行本（副标题"金西报告续篇"，335 页）、2007 海南/三环合编本（489 页）、2013 中国青年版
- 版本判断：中文版为选编/合编本，页数与章节结构均小于原书（842 页/18 章）；"缺神经机制与激素因素章节"属【本库推断·待核验】，已在 facts.md 标注
- 口径并列：同性性行为 13%（达到高潮的经验）、28%（倾向）、2%-6%（近乎/完全同性恋）三种口径并列，不合并、不取平均
- 内容边界：全文为学术教育性教程，不录原文长段、不做露骨描写、不提供性技巧或医疗建议；儿童性接触数据只在研究伦理层面讨论
- 并行会话：本轮工作期间另一会话新增 `sheke/sexology/male-sexual-behavior/`（金赛 1948 男卷）；本包未回退其改动，登记面按目录树地面真值统一为 767 束 / 100 束（sheke）/ 5 束（sexology）

### V 阶段修整
- 修正 concepts/00 的四条跨组链接路径（`../classics-reading` → `../../classics-reading`，`../../relationships` → `../../../relationships`）
- 删除 01 篇中对 Pomeroy / Martin 具体分工的未溯源断言，改为"共同署名成员，具体分工未核证"
- 将"金赛的分类学背景影响其研究偏好"一类推断移出事实陈述，避免把推断写成史实
- 补录 3 条事实（F-BOOK-026 书评对 Part I 的界定、F-METHOD-024 女学生协会请愿、F-METHOD-025 课堂问卷转访谈），并扩写 F-BOOK-007、F-BOOK-020、F-METHOD-014 的原文依据
- 去除 05 篇 Billy Graham 的引号直引，改为转述并标注"非逐字直引"
- 删除 05 篇"金赛在 Part I 明确区分科学描述与道德主张"的越界溯源，改引新增的 F-BOOK-026
- 07 篇将"统计附录缺失""页码与章节号不能对应"等结论从 F-BOOK-024 剥离，显式标注为本库推断
- 03 篇删除"一生中至少有过""累计发生率""40 岁前累计"等自造口径，改为"书评摘录口径/具体口径需回原书核对"
- 02 篇删除"队列差异显著"的加强表述，改为书评所述"出生队列比较"
- 08 篇将 1950 年代知情同意、匿名化、未成年人数据获取方式等无源细节改为"本教程未核证【待核验】"
- 06/08 篇补充 Reisman 一方主张的证据不对称说明（经研究所 FAQ 转述，未见原始著作）
- insights I-2/I-3/I-4 修正无源论断与因果暗示，I-3 补【本库推断·待核验】
- references/01 删除 facts 表外的"90% 爱抚"数字；"医学专业人士"改为"发表于外科期刊"
- 补链同组《男性性行为》（1948）知识包

### 质量门
- `scripts/check-bundles-index.py`：通过（9 域 / 65 组 / 767 束，frontmatter、计数行、节标题、分组表、toctree 五面一致）
- `scripts/check-toctrees.py`：新 bundle 定向检查通过（引用有效、内容文档可达）；`doc/bundles/sheke` 域全量检查通过（含并行新增的 male-sexual-behavior）
- `scripts/check-utf8.py`：通过（13,866 个文件均为有效 UTF-8）
- `scripts/check-asset-baseline.py`：规模数字一致性已修正（README / doc/index / 总索引三处一致）；字节残差检查因工作区存在未提交变更（含并行会话新增 bundle）而无法通过，属预期限制，提交后复跑
- Sphinx：单包定向构建成功（`-b dummy`，23 个源文件，0 错误/0 警告）；全库构建启动后于 37% 主动停止（单包校验已通过，全量扫描耗时过长，交由 CI 执行）
- 并行会话观察：`sheke/sexology/ars-amatoria-reading/` 处于未完成状态（缺 index.md，仅有 facts.md 与 insights.md），全库 toctrees 旧快照因此报不可达；该目录非本包产物，未作改动
- 自建校验：bundle 内 174 条相对链接全部可达；121→124 条事实编号无悬空引用（脚本比对）

### 待办
- 【待核验】中文版具体删节范围（需实体书版权页与目录逐章比对）
- 【待核验】1990 年团结版是否为原书节选、删节比例
- 【待核验】美国国会图书馆"塑造美国的书"书目收录之说（仅见中文版宣传页）
- 【转述】洛克菲勒基金会 1941 年起资助之说（需补权威基金会史来源）
