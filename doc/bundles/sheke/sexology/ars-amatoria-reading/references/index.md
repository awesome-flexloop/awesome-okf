# 信源登记索引

本目录登记"奥维德《爱经》专题阅读教程"所依据的信源，供概念文档溯源引用与读者延伸核对。信源编号分三路：`A*`（《爱经》检索路）、`K*`（《欲经》检索路）、`X*`（三方对照检索路），与 [facts.md](../facts.md) 文末的信源登记表完全一致，正文括注的编号可据此回查。三路编号各自独立，跨路不重排。

## 可信度分级约定

| 级别 | 定义 | 适用信源类型 |
|----|------|------------|
| 甲 | 学术出版物／出版社官方／官方机构／馆藏目录 | 大学出版社与学术出版社页面、期刊论文、馆藏写本与书目目录、国家级机构报告 |
| 乙 | 高校与研究机构页面、学术期刊、图书馆目录、署名媒体文章 | 高校机构库、学位论文、OPAC 书目、署名专栏文章 |
| 丙 | 媒体报道、个人学术站、镜像站、商业书库 | 报刊报道、学术镜像站、电商与图书数据库 |
| 丁 | 百科、论坛、商业博客、二手书平台 | 百科词条、讲稿转载、二手书平台（仅作线索核对，不作事实唯一依据） |

## 信源登记总表（按四类分组）

### 一、原文与译本信源 → [01-primary-texts-and-translations.md](01-primary-texts-and-translations.md)

| 类别 | 代表信源 | 用途 |
|------|---------|------|
| 拉丁文本与校勘本 | Loeb Classical Library LCL 232（Mozley 译、Goold 修订）、The Latin Library 三卷与 Remedia | 命题与行号范围回查 |
| 公版英译 | Project Gutenberg #47677（Riley 译）、1709 年 Jacob Tonson 多译者本 | 接受史与译本链 |
| 注疏本与学术译本 | OUP Hollis《Ars Amatoria Book I》、CUP Gibson《Book III》、Penguin Green《The Erotic Poems》 | 研究坐标与读法建议 |
| 《欲经》原文与译本 | OUP Doniger & Kakar 2002、Project Gutenberg #27827（Burton 译）、UPenn 目录 Daniélou 1995、剑桥 Jayamaṅgalā 写本 | 对照坐标与译本链 |

### 二、学术研究信源 → [02-scholarship-sources.md](02-scholarship-sources.md)

| 类别 | 代表信源 | 用途 |
|------|---------|------|
| 放逐与版本研究 | Goold《The Cause of Ovid's Exile》、Hejduk 导言、Stover、Cambridge Companion 第 14 章 | 放逐原因与年代口径 |
| 性别与读者研究 | James《Women Reading Men》、Weiberg、Gibson 注疏导论 | 卷三读者设定与性别研究 |
| 《欲经》研究 | Doniger 两篇、Matringe、Hardgrove、Grant | 对照坐标与译本批评 |
| 比较研究 | Shusterman《Ars Erotica》书评、Alka 等（丙级，仅作线索） | 三方对照的研究现状 |

### 三、中文版本与研究信源 → [03-chinese-editions-sources.md](03-chinese-editions-sources.md)

| 类别 | 代表信源 | 用途 |
|------|---------|------|
| 署名媒体与学术文章 | 中国作家网 2024／2019／2022 三篇、澎湃 2024、江晓原《上海文学》、吴岳添《中国社会科学报》 | 中文译介史与研究综述 |
| 学术平台与机构 | Dickinson Classics Online（肖馨瑶）、国家社科基金报告、北大中文系李零简介 | 译注与项目成果 |
| 书目与版本线索 | 各高校 OPAC、bookdao、当当、豆瓣、二手书平台（丙／丁级） | ISBN 与版次线索，须另行核验 |

### 四、关联 bundle 交叉引用 → [04-cross-references.md](04-cross-references.md)

| 关联 bundle | 关系 |
|------------|------|
| sheke/sexology/classics-reading | 性学经典通览；其西方古典与译本两节为本束的起点概览，本束为其专题深化 |
| sheke/sexology/fangzhong-bajia-reading | 《汉书·艺文志》房中八家研读；三方对照中的中国房中坐标 |
| sheke/sexology/mawangdui-fangzhong-reading | 马王堆房中简帛阅读；问对体与托名结构的实证底座 |
| sheke/relationships/art-of-loving | 弗洛姆《爱的艺术》；与"爱的技艺"命题的现代对照，须注意同名不同书 |

## 信源使用说明

- 概念文档通过 frontmatter 的 `sources` 字段引用本束工作文档（`/facts.md`、`/insights.md` 与同目录概念文档）
- 信源编号 `A*`／`K*`／`X*` 与 facts.md 文末登记表一致；正文每条事实括注 F 编号，事实再指向信源编号，两级可回查
- 标注【待核验】的条目引用时须保留标注，不得自行补写未核实的出版社、年份、ISBN 或行号
- URL 照录信源登记表原文、不改写；个别 URL 含中文字符，访问时以浏览器自动转义为准
- 丙／丁级来源（镜像站、商业书库、百科）仅作线索，不得作为某条事实的唯一依据

```{toctree}
:hidden:
:maxdepth: 7

01-primary-texts-and-translations
02-scholarship-sources
03-chinese-editions-sources
04-cross-references
```
