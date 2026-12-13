# 更新日志

## 2026-12-12

### 创建
- 初始化 male-sexual-behavior 知识包（《男性性行为》/ *Sexual Behavior in the Human Male*, 1948 阅读教程）
- R 阶段：官方机构页（金赛研究所 History / FAQ / Diversity of sexual orientation）、学术文献（AJPH 2003 传记、JASA 1953 统计审查、PMC / NIH Bookshelf、SAGE 教材）、书目记录（Project MUSE 目录、LIBRIS、图书馆 OPAC）与中文报道/百科交叉核对，采集 108 条带信源事实（F-BOOK 22 / F-METHOD 20 / F-FIND 18 / F-CRIT 20 / F-LEGACY 14 / F-CN 14），G1 质量门通过
- I 阶段：提炼 5 条四元组洞察（测量范式、存在性证据 vs 人口估计、量表维度、争议可追溯性、中文节译链），G2 通过
- E 阶段：落盘 10 篇概念正文、3 篇示例正文、5 篇信源正文，另含 4 个目录页，G3 通过

### 结构
- concepts/：00-reading-map, 01-book-anatomy, 02-method-interview, 03-sample-and-inference, 04-outlet-taxonomy, 05-kinsey-scale, 06-findings-map, 07-critique-controversy, 08-legacy-and-afterlife, 09-chinese-reception（+ index.md）
- examples/：01-reading-plan, 02-table-reading, 03-citing-and-misreading（+ index.md）
- references/：primary-sources, methodology-sources, reception-sources, chinese-sources, cross-references（+ index.md）
- facts.md：108 条带信源事实（含【口径】【待核验】【对照】标注）
- insights.md：5 条四元组洞察 + 知识地图

### V 阶段：独立对抗审查与修复
- 以 fresh-context 子代理执行四视角审查（魔鬼代言人 / 新人 / 老板 / 未来），共收集约 40 条素材，修入以下问题：
  - 因果与立场标注：07 的"研究自由与资助结构"论述、07 对指控证据链的判断、08 的"实验室范式补位"与"数值差异归因"均补【本库分析】；08 的"成为基本命题"改为"被后续研究反复观察"
  - 口径矛盾：03 节标题"同口径"与正文"不可相减"自相矛盾，改为"口径不同，数值不可直接相减"，并删除"一个数量级"表述
  - 信源等级：06 中 69% 由 B 降为 C（批评文献转述）；2.88 次/周标注"媒体长文转述"；06 的 A 级定义补"只担保数字转述准确，不担保方法评价"
  - 事实台账纯度：F-CRIT-008、F-CN-012、F-CN-013 标【对照】，避免与"来源陈述型"事实混同；F-FIND-012、F-FIND-015 补"C 级：娱乐/立场媒体转述，仅作参考"
  - 引用错配：01 中"统计附录"与 F-METHOD-012 的错误引用改为指向 1998 年版目录记录与 references/primary-sources.md；02 中 F-METHOD-019 的错配改为"方向一致"
  - 无信源数字：07 的"44 页"补页码算式（673–716）；examples/01 的"80%"改为"大部分"；03 补现代对照数据的时效提示
  - 计数口径：index 与 log 的"10 篇 / 3 篇 / 5 篇"注明"不含目录页"；子目录 index.md 按 OKF 保留文件名惯例不设 frontmatter
  - 导航与链接：修正 references/cross-references.md 的 6 处相对路径层级（classics-reading、房中八家、马王堆、relationships、personal-growth、yixue、meta、总索引），修正 concepts/01、04、09 的跨包链接层级
- 全包 155 条相对链接复验：0 断链；20 个文件 frontmatter 校验：0 缺失

### 质量门与索引登记
- `scripts/check-bundles-index.py`：通过（9 域 / 65 组 / 767 束，五面一致）
- `scripts/check-utf8.py`：通过（13,868 个文件均为有效 UTF-8）
- `scripts/check-toctrees.py`：本包全部文档可达、无孤立页；该次运行报出的 14 项问题全部来自并行会话在途的 `ars-amatoria-reading`（缺 index.md、未登记），与本包无关
- Sphinx 全量 dummy 构建（`-b dummy -E -q`）：退出码 0，本包 25 个文件零 warning；以本包 index 为单目标复跑一次同样 exit 0；构建日志中的 warning 均来自既有包（first-principles、myst-tutorial、english-grammar）与并行会话在途包
- `scripts/check-asset-baseline.py`：三处规模数字已同步 767（无"规模数字矛盾"）；剩余失败项仅为"工作区行尾归一残差"，属本次未提交变更导致的预期项，提交后复跑即可
- 索引登记：sheke/sexology（4→5 束）、sheke（99→100 束）、bundles/index.md（766→767 束）、README.md 与 doc/index.md 三处规模数字同步 767；并行会话的 `female-sexual-behavior-reading` 已由其自行登记，本包只补齐自己这一束，未改动其文件

### 方法说明
- 七概念链路：R（调研）→ I（洞察）→ E（落地本 bundle）→ V（独立对抗评审）→ C（质量问题闭环）
- 内容纪律：全书只讨论研究设计、统计口径、出版史与学术争议，不转录露骨描写；1948 年语境的术语保留原词并标注时代性
- 数字纪律：37%/10%/8% 等关键数字以金赛研究所官方汇总页为准；二手转述值标【口径】；1989/1990 中文版书目信息标【待核验】
- 引用纪律：明确区分"原文陈述""机构立场""本库分析"三类语句，机构立场与同行审查并列呈现

### 已知限制
- 英文原书未在本地取得全文，页码与章节结构依据 Project MUSE 目录与书目记录；逐页引用前需核对实体书或馆藏扫描件
- 第 4 章 Validity of the Data 的起始页码未在目录记录中给出
- 1989/1990 年中文版的书目信息仅见百科单源，未取得馆藏编目核实
- 现代对照数据（NSSHB/GSS/MSM）为二手汇总，未逐篇回源原始论文，已在 03 与 06 标注调查年份与时效提示
