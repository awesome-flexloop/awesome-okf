---
okf_version: "0.2"
type: bundles-index
title: "知识包总索引"
description: "awesome-okf-xs 知识包（bundles）学科导航——按学科逻辑组织的开源项目源码中文教程与人文经典教程"
total_bundles: 811
groups: 65
domains: 9
---

# 知识包总索引（Bundles Index）

> **OKF (Open Knowledge Format)** 知识包是面向开源项目源码与人文经典的系统化中文教程，遵循 [OKF v0.2 规范](meta/okf-spec/index.md)，每个知识包包含概念文档（concepts/）、实战示例（examples/）、信源参考（references/）三层结构。
>
> 当前共 **811 个知识包**，按学科逻辑分为 **9 个技术域、65 个分组**（8 个学科域 + 1 个规范锚点）。

***

## 学科生态概览

```mermaid
flowchart TD
    meta["📐 meta/ 规范与格式（3 束）：okf-spec 规范锚点 · okf-ecosystem 生态工具 · okf-desktop 桌面阅读器"]
    guoxue["📜 guoxue/ 国学（53 束）：儒道释法墨易·河洛·阳明心学·算学·了凡·史记人物·桑弘羊"]
    zhexue["💭 zhexue/ 哲学（8 束）：Ψhē 自指递归理论体系 · 思维方法论 · Agent Session 协作"]
    kexue["🔬 kexue/ 科学（17 束）：化学·物理学中西元典·国外数学经典·中西数学对读·前沿资讯"]
    wenxue["✒️ wenxue/ 文学（2 束）：中国古典文学经典 · 英语语法"]
    yixue["🌿 yixue/ 医学与养生（10 束）：中医经典·黄帝内经·道医·养生·房中"]
    sheke["👥 sheke/ 社会科学（110 束）：职场管理·企业提效·AI经营力·亲密关系·性学经典·金融经济与理财·营销·个人成长（含 AI 能力边界与灰色手段）·AI 行业趋势·具身智能·数字自由职业·数字经济与数字资产·民间信俗·市场与有效市场"]
    yishu["🎤 yishu/ 艺术（9 束）：艺术疗愈六束（总览·美术·音乐·舞动戏剧·表达性·中国）·声乐教学两束（美通咽音·手势教学）·红歌教学一束（曲谱库·赏析·歌谱合规·柯尔文手势）"]
    jishu["⚙️ jishu/ 技术（599 束）：AI·文档工程·构建·通信·容器·数据·云API·IaC·物联网等 19 生态分组"]
    meta -->|"规范约束"| jishu
    jishu -->|"AI 辅助人文内容生成"| guoxue
    kexue -->|"科学元典与算学互参"| guoxue
    yixue -->|"医理与道家思想互参"| guoxue
    zhexue -->|"理论体系对观"| guoxue
    sheke -->|"传统伦理与现代关系学"| guoxue
```

***

## 推荐入门路径

- **人文读者**：[国学](guoxue/index.md)（儒家四书 → 老庄 → 周易 → 阳明心学）→ [医学与养生](yixue/index.md) → [科学](kexue/index.md) 元典选读
- **技术读者**：[meta/okf-spec](meta/okf-spec/index.md)（格式规范）→ [jishu/python](jishu/python/index.md) → [jishu/build](jishu/build/index.md) → [jishu/document](jishu/document/index.md) → [jishu/ai](jishu/ai/index.md)
- **跨学科读者**：[国学/算学](guoxue/suanxue/index.md) ↔ [科学/数学](kexue/math/index.md) 中西数学对读；[国学/道家](guoxue/daojia/index.md) ↔ [医学与养生/道医](yixue/daoyi/index.md) 医道互参

***

## 九域分组导航

### 📐 [规范与格式](meta/index.md) · 3 束 · 3 组

| 分组                                              | 束数 | 说明                                                 |
| ----------------------------------------------- | -- | -------------------------------------------------- |
| [📐 规范与格式（okf-spec 锚点）](meta/okf-spec/index.md) | 1  | OKF v0.2 规范本体——目录结构、文档类型、交叉引用、术语、版本、信任与验证；阅读知识包前必读 |
| [🔧 OKF 生态系统（okf-ecosystem）](meta/okf-ecosystem/index.md) | 1  | okf-kit Python CLI 核心与 okf-desktop 桌面阅读器——Bundle 数据模型、爬取构建流水线、增量同步、MCP/Chat/HTTP 三模服务架构 |
| [🖥️ OKF 桌面应用（okf-desktop）](meta/okf-desktop/index.md) | 1  | OKF Desktop 桌面阅读器完整教程——架构总览、快速开始、UI 界面、API 与数据流、打包分发、FAQ |

### 📜 [国学](guoxue/index.md) · 53 束 · 17 组

| 分组                                                  | 束数 | 说明                                                             |
| --------------------------------------------------- | -- | -------------------------------------------------------------- |
| [📜 儒家（Confucianism）](guoxue/confucian/index.md)    | 1  | 四书（大学·中庸·论语·孟子）权威阅读教程：原文双源核对、五条注疏脉络、三层解读                       |
| [📜 孔子（Confucius）](guoxue/confucius/index.md)       | 1  | 孔子本人相关著作（六经与《论语》）权威阅读教程——归属辨析、双源核对原文、注本分级                      |
| [📜 老子（Laozi）](guoxue/laozi/index.md)               | 6  | 《老子》（《道德经》）——帛书《老子》阅读教程、老子著作原文与解读（出土文献基准、历代注本三线并收）、老子文化生态圈（现金流闭环）、去 AI 味与活人感（帛书「反者道之动」透镜）             |
| [📜 庄子（Zhuangzi）](guoxue/zhuangzi/index.md)         | 1  | 《庄子》（《南华经》）三十三篇全文阅读教程（内篇自著 / 外杂篇后学分层）                          |
| [📜 墨子（Mozi）](guoxue/mozi/index.md)                 | 1  | 《墨子》研读教程——十论、墨经、城守与三篇原文精读                                      |
| [☯ 阴阳家（Yinyangjia）](guoxue/yinyangjia/index.md)     | 1  | 先秦阴阳家学派（邹衍、五德终始、大九州）——书志著录、辑佚残篇与传世材料的存佚分层阅读                    |
| [☰ 周易（Zhouyi）](guoxue/zhouyi/index.md)              | 1  | 《周易》经传原文与权威解读——今本六十四卦经文全本（384 爻）、十翼选读、四大出土文本系统异文、历代注本与现代注本三线并收 |
| [🔢 河图洛书（Hetu-Luoshu）](guoxue/hetu-luoshu/index.md) | 1  | 河图洛书与宋代图书学——名实三层框架、先秦原典双源核对、汉易数理零件、宋清图式考辨、出土文献与西传证据链           |
| [⚖️ 法家（Legalism）](guoxue/legalism/index.md)         | 5  | 先秦至汉法家脉络——《韩非子》《商君书》《管子》及申不害·慎到辑佚的实抓原文核对、概念谱系与校本信源，附桑弘羊财政实践与《盐铁论》三源对读               |
| [📜 黄帝经典（Huangdi）](guoxue/huangdi/index.md)         | 1  | 《黄帝阴符经》知识包——权威原文双源核对版阅读教程                                      |
| [🪷 佛家核心经典](guoxue/buddhism/index.md)               | 5  | 《心经》《金刚经》《六祖坛经》《阿弥陀经》《法华经》选读——般若、禅宗、净土、天台诸宗核心经典（中国化汉传佛教）       |
| [🗡️ 鬼谷子（Guiguzi）](guoxue/guiguzi/index.md)         | 1  | 《鬼谷子》——先秦纵横家经典原文与解读教程                                          |
| [☯ 道家（Daojia）](guoxue/daojia/index.md)              | 19 | 道家著作全谱系——先秦诸子/黄老之学/魏晋玄学注疏/道教经典四段谱系，段—家—著三级分层，段下十九束             |
| [🧑‍🏫 王阳明心学（Yangming）](guoxue/yangming/index.md)   | 5  | 《传习录》精读、心即理·知行合一·致良知·四句教教义、功夫论实践、生平年谱与弟子流派及东亚传播                |
| [🧮 算学（Suanxue）](guoxue/suanxue/index.md)           | 1  | 中国传统数学典籍——中国算经阅读教程（《九章算术》《周髀算经》、刘徽、宋元四大家）                      |
| [📜 了凡（Liaofan）](guoxue/liaofan/index.md)           | 2  | 《了凡四训》古典层原文与阐释层现代解读双轨并收——立命改过之学与智然《了凡生意经》企业家研修课程对照阅读         |
| [📜《史记》人物（Shiji Figures）](guoxue/shiji-renwu/index.md) | 1  | 《史记》列传人物研读——首束汲黯（？—约前112）：黄老治术、直谏伦理、《汲郑列传》合传结构与「卧治」形象层累，附异文对勘 |

### 💭 [哲学](zhexue/index.md) · 8 束 · 2 组

| 分组                              | 束数 | 说明                                  |
| ------------------------------- | -- | ----------------------------------- |
| [Ψhē 理论体系](zhexue/psi/index.md) | 4  | ψ=ψ(ψ) 自指递归理论体系——哲学、数学形式化、宇宙本论、意识研究 |
| [🧭 思维方法论（Methodology）](zhexue/methodology/index.md) | 4  | 可迁移的思维方法与理性实践工具——第一性原理、费曼学习法+AI、教与学（定义谱系/教学法/学习科学/本质与真需求），以及 Agent Session 版本化协作|

### 🔬 [科学](kexue/index.md) · 17 束 · 3 组

| 分组                                  | 束数 | 说明                                                   |
| ----------------------------------- | -- | ---------------------------------------------------- |
| [⚗️ 化学经典](kexue/chemistry/index.md) | 7  | 中西化学经典双线索——西方（波义耳、拉瓦锡、道尔顿、门捷列夫）与中国（参同契、抱朴子、天工开物）     |
| [🔭 物理学经典](kexue/physics/index.md)  | 6  | 中西物理学经典多线索——阅读指南（21 部元典）、原文逐段精读、量子/相对论/热统专题精读与中国九部典籍 |
| [📐 数学（Math）](kexue/math/index.md)  | 4  | 国外数学经典阅读、中西数学对读、勾股定理专题与前沿资讯速报（经典 + 前沿 AI 数学进展）    |

### ✒️ [文学](wenxue/index.md) · 2 束 · 2 组

| 分组                                            | 束数 | 说明                                         |
| --------------------------------------------- | -- | ------------------------------------------ |
| [📜 经典阅读（Classics）](wenxue/classics/index.md) | 1  | 中国古典文学经典阅读教程——沈复《浮生六记》阅读教程（版本源流·伪书考辨·闲情美学） |
| [🔤 英语（English）](wenxue/english/index.md) | 1  | 英语语言学习知识包——语法著作精读、广读方法论与术语对照 |

### 🌿 [医学与养生](yixue/index.md) · 10 束 · 6 组

| 分组                                                         | 束数 | 说明                                                  |
| ---------------------------------------------------------- | -- | --------------------------------------------------- |
| [📜 中医经典（Classics）](yixue/tcm/index.md)                    | 5  | 中医典籍谱系总览与经典精读——难经、伤寒杂病论、神农本草经、黄帝外经；原文双源核对、托名/辑复分层呈现 |
| [📕 黄帝内经（Huangdi Neijing）](yixue/huangdi-neijing/index.md) | 1  | 《黄帝内经》（《素问》《灵枢》）阅读教程——权威底本逐字原文、异文双录、三层解读与八篇精读       |
| [🏥 医学经典（Medicine）](yixue/medicine/index.md)               | 1  | 东亚医学经典阅读教程——《医心方》成书结构、亡佚引书辑佚、写本刊本流传与选读方法            |
| [💊 道医（Daoyi）](yixue/daoyi/index.md)                       | 1  | 道医经典权威阅读教程——医道同源、道门医家、道藏医书、出土方技、医道流派与辨伪信源           |
| [🌿 养生经典（Yangsheng）](yixue/yangsheng/index.md)             | 1  | 养生经典阅读教程——《黄帝内经》至《老老恒言》六部核心经典与食养/导引/道教扩展脉络          |
| [🛏️ 房中（Fangzhong）](yixue/fangzhong/index.md)              | 1  | 中国古代性文化（房中）典籍阅读教程——目录著录、马王堆出土文献、《医心方》辑佚链与学术史研究      |

### 👥 [社会科学](sheke/index.md) · 110 束 · 10 组

| 分组                                              | 束数 | 说明                                        |
| ----------------------------------------------- | -- | ----------------------------------------- |
| [🏢 职场与管理（Workplace）](sheke/workplace/index.md) | 10 | 人力资源（职业地图·六大模块·劳动法合规）与行政办公（行政运营·公文写作·OKR 目标管理·论文写作·SOP 标准作业程序·企业提效·AI经营力）     |
| [💕 亲密关系与两性情感](sheke/relationships/index.md)    | 9  | 两性关系经典著作与公开文章转化教程——学术实证、哲学经典、通俗实践与单源观点边界              |
| [🧭 性学经典（Sexology）](sheke/sexology/index.md)    | 6  | 性学/性文化经典著作阅读教程、《汉书·艺文志》房中八家专题研读、马王堆房中简帛深读、金赛《女性性行为》（1953）单书研读（样本口径·数据·机制·出版史·三版译本）与金赛《男性性行为》（1948）单书深读（访谈方法·抽样边界·九类出口·金赛量表·争议·中文节译链）、奥维德《爱经》专题阅读教程（三卷讲读·放逐与制度·接受史·中文译介·《欲经》与房中三方对照） |
| [💰 金融经济与个人理财（Finance）](sheke/finance/index.md) | 4  | 金融经济通识（金融体系·货币信用·利率估值·银行监管·宏观政策·国际金融·风险危机·中国金融·数字金融，104 条事实/45 信源/4 篇算例）与个人投资实操（收益数学、资产类别、配置与行为纪律、中国市场制度）、庞氏骗局系统教程（SEC 定义三要素、百年案例、必然崩盘数学、法律边界、10 条红旗信号、五步救济、受害者心理）；不荐产品、不预测市场 |
| [📣 市场营销（Marketing）](sheke/marketing/index.md) | 9  | 营销实操通识——营销本质、STP、定位与品牌、4P/4C、顾客旅程、AARRR、内容私域与合规底线；另含"先卖后做"需求验证博文转化（案例 P0 核验、一周验证法与批判边界）、真需求发现通识（问/看/算/试四路径、MVP 验证谱系与名言勘误）、梁宁《真需求》全书精读（价值—共识—模式三角、三个30年商业故事）、Lazada「一键轻出海」东南亚跨境博文转化（厂商自宣与独立信源分层、镜像店+国内中转仓机制）、陈军《渠道战略》全书学习教程（公开信源版：七步渠道闭环、三查系统、五星评定、驻站式陪跑，flagged：未获取原书正文，严格区分目录事实/演讲旁证/本包推断）与陈军《大营销管控（第2版）》全书学习教程（公开信源版：同心圆七模块、三重境界、超级客户、4×5 作战地图、三查系统、五星评定、深绑定，60 条事实、未获取原书正文标 flagged）；另含 toB 与 toC（AI/SaaS）对照束（35 信源/59 事实/6 口径冲突：采购中心与六任务、全渠道与 PLG 漏斗、NRR/GRR/CAC 回本期、企业 AI 支出与四级治理、消费级 AI 留存与集中、中国 SaaS 三口径，4 模式+3 工具）；另含上善渠道·掌门一班招募页学习教程（公开信源版：渠道能力三层定义、0 学费+8000 押金承诺装置、45 天以终为始闭环、四则典故核验、10 题报名表与尽调清单，58 条事实，单源标 flagged） |
| [🌱 个人成长与自我提升（Personal Growth）](sheke/personal-growth/index.md) | 20 | 「人和人之间的事情，AI 永远做不了的」AI 能力边界多信源研究综述（能力/结构/制度三层边界、42 条事实、四条四元组洞察、四问边界法与工具位—当事人位分置自检表，stable）；女性魅力与情商综合教程（吸引力科学、魅力模型、第一印象、情商能力/混合模型、情绪觉察与调节、共情、界限与自信，附 30 天实操路线）；男性魅力与情商综合教程（吸引力科学、男性气质、男性情绪社会化、情商模型与男性圈批判、界限与自信，附 30 天实操路线）；开源循证生活决策手册 HowToLiveBetter《高性价比人生指南》精读（证据分级×性价比模型、33 章导览、21 条核验精读、19 项 P0 核验）；榜样人物方法论精读簇（游本昌/胡歌/陶行知+三人关联洞察枢纽包）；「人的进化六阶段真需求」笔记提纲教程（情绪内耗→联合创造六阶链+教会检验+实事求是合一底座+《诫子书》古典锚点，48 条四层事实，提纲出处 flagged/draft）；自有主题《守护品质生活》生活方案知识树（11 域结构、五要素条目、信源分层、订阅/推荐/埋点可变现 MVP 网站对应）；心理学知识使用边界教程（归因偏差/目的偏差/知识-实践距离三个自设框架、知识·能力·成熟三层、幸福感作为可研究目标，66 条事实、8 条参考源逐条回源 2 条逐字核验，draft/单源）；微信博文转化的行为设计教程（确定性误区×福格行为模型 B=MAP 转述勘误×提示与遗忘机制，30 条事实，福格模型已独立溯源、应用偏差显式勘误，行业声明降级，商业转化已披露，draft/单源）；《抗衰基因药与 NMN 带货文分层解读》（微信博文转化，flagged：ER-100 首针人体时间线勘误、75%/寿命翻倍成效数字失实、厂商自述分层、私域带货已披露）；AI 能力边界两束（「人和人之间的事情，AI 永远做不了的」能力/结构/制度三层边界·42 条事实·四问边界法与工具位—当事人位分置自检表；「在具体场景解决具体问题的灰色手段，AI 替代不了的」白灰黑三色·能力/结构/资格三层边界·48 条事实·灰白黑三色分诊法与地图—行者分置自检表） |
| [🏭 AI 行业与商业趋势（Industry）](sheke/industry/index.md) | 48 | AI 行业快照分析——AI 变现指南、自动赚钱系统、Copilot 成本、国产大模型对比、EMS 能源、硬件设计、运营商 Token 经营、AI 中试基地采购趋势、Ling 3.1 Flash 首测、监管治理、平台生态、AI 内容系统、AI 一人公司自述拆解、厂商白皮书解读（OPC/WorkBuddy，非操作教程）、互联网大厂从业者增量判据与赛道选择（知乎专栏转化，flagged）、零基础 AI 实操赚钱项目教程（微信博文转化，flagged：门槛与版权已按官方口径勘误）、AI 科学创新工坊双赛道活动规则解构 + AI Works 一键代部署增补（知乎专栏转化，flagged：第二弹细节为平台单源、含 5 项源文勘误，108 条事实/28 项 P0）、千问Go!「我的应用」公告解构（厂商公告解读，flagged：能力均为厂商口径、无独立实测）、头条号变现体系（今日头条创作者变现规则级拆解，flagged：121 条事实挂 18 个官方源）、知乎盐言作者平台（中长篇创作与签约完结闸门、征稿活动规则解剖，flagged：111 条事实全平台单源）、WorkBuddy 1024 造物挑战大赛规则解构与定制参赛方案（flagged：全部事实为活动页单源、117 条事实/18 条缺口）、豆包直播间嵌入抖音电商厂商动态解构（微信博文转化，flagged：核心新功能无官方口径、价格实例单次实测不可复核，43 条事实/9 项 P0 核验通过）、抖音算力扩张与 AI 电商厂商动态解构（微信博文转化，flagged：源文含 1 项确定数据错误——廊坊数据中心 40 应为 36、多组口径冲突，36 条事实/15 项 P0 核验通过）、AI 图像服务与内容变现（48 条事实、四路径与分层授权，flagged：收益及准入未实证、视频部分核读）、壁纸主题选择与上传判断（课程日更转化：九类主题清单、三问筛选与术语勘误，flagged：单源课程材料、32 条事实）、微信小店（平台规则级拆解：入驻·保证金·结算·全域场景·优选联盟·合规，104 条事实/8 组口径冲突，flagged：规则高频修订、增长数据为媒体转述）、剪流AI 员工手机（官网全站解构·四档定价·证据分层·三账验收）、快手发布壁纸作品引流（口令·发布·作业交付，ASR 转写讲师演示口径，flagged：53 条事实/平台能力仅部分核验）、具身智能及数字自由职业、AI 漫剧 OPC 转向（知乎专栏转化：成本结构塌陷·内容判断力·注意力第一性原理与总量/分配两层模型·组织职能上移·强预测降级，flagged：单源访谈、62 条事实/22 项 P0 核验/12 条勘误，预测与假设计算不得当事实，非制作教程、非建议） |
| [💠 数字经济与数字资产（Digital Economy）](sheke/digital-economy/index.md) | 2 | 口径先行、官方信源优先的通识双束——数字经济（定义谱系与近义概念辨析·国家统计局令第 33 号 5 大类 32 中类 156 小类分类与信通院「四化」框架差异·核心产业 126 个行业小类构成·产业数字化四条路径·数据要素·平台经济·官方与机构三口径规模数据对照·治理与争议边界）与数字资产（三口径辨析·财会〔2023〕11 号入表两条路径与「可入表≠增值」·三权分置与两套并行登记·数据交易所与定价双轨·加密资产与稳定币风险实证·e-CNY·NFT/RWA/DeFi·境内监管链条逐条登记与境内/境外四方口径并列不混同）；不荐产品、不评币种、不预测价格 |
| [🏮 民间信俗与民俗场景（Minsu）](sheke/minsu/index.md) | 1  | 民俗场景实地指南——源流先行、官方口径优先、冲突口径并列；首束杭州求姻缘地点指南（月老民俗·寺院参拜·黄龙洞月老祠·相亲角，78 条事实内嵌信源） |
| [📈 市场与有效市场（Markets）](sheke/markets/index.md) | 1  | 市场机制与有效市场通识——上半部市场机制（定义与功能·供需价格·价格发现与信息·套利均衡·市场失灵与效率边界）、下半部有效市场假说（EMH 三形态·随机游走与理性预期·证据之争·行为金融与 AMH·投资政策治理含义），78 条事实双信源溯源、争议双侧并置、不荐产品不预测市场 |

### 🎤 [艺术](yishu/index.md) · 9 束 · 3 组

| 分组                                       | 束数 | 说明                                                                     |
| ---------------------------------------- | -- | ---------------------------------------------------------------------- |
| [🎨 艺术疗愈（Liaoyu）](yishu/liaoyu/index.md) | 6  | 艺术疗愈总览与五分支——术语分层、双信源史实核对、WHO/Cochrane 循证锚定、中西对读（美术·音乐·舞动戏剧·表达性艺术·中国脉络） |
| [🎤 声乐教学（Vocal）](yishu/vocal/index.md)   | 2  | 美通唱法与咽音体系（林俊卿咽音练声八步骤、嗓音科学、常见毛病纠正与每日练声清单）+ 手势辅助声乐教学（柯尔文手势、课堂五类手势、指挥基础、体态律动） |
| [🚩 红歌教学（Hongge）](yishu/hongge/index.md)  | 1  | 红歌教学教程一束——曲谱库建设与版权合规、教学型赏析六步框架与三期曲目示范、歌谱正版获取、柯尔文手势与声乐合唱结合（完整教案·曲谱库指南·16 周路线） |

### ⚙️ [技术](jishu/index.md) · 599 束 · 19 组

| 分组                                               | 束数  | 说明                                                                                                         |
| ------------------------------------------------ | --- | ---------------------------------------------------------------------------------------------------------- |
| [🤖 人工智能与大模型（ai）](jishu/ai/index.md)             | 347 | 347 束按读者意图归为六大类——ecosystems 厂商社区生态（trae/anthropic/deepseek/tencent/datawhale/ath-maas 等）、frameworks 框架（ai-agent/langchain-ai 等）、practice 工程实践与行业洞察、products 产品工具、models 模型多模态、learning 学习教程（各类别实时计数以 jishu/ai/index.md 为准） |
| [📚 文档工程（document）](jishu/document/index.md)     | 111 | Sphinx · PyData Sphinx Theme · Sphinx Book Theme · MyST · Jupyter Book · Jupyter · KaTeX 文档工程与交互式计算生态                                                |
| [🔨 构建与包管理（build）](jishu/build/index.md)         | 18  | Conda 生态 · scikit-build · CMake · 通用开发工具（Ninja/Copier/PyInvoke/Nuitka/mise 等） · MLC AI 原生工具链 wheel 打包（LLVM/Z3/Doxygen 静态 SDK 与 nightly 流水线）                                   |
| [📡 通信与网络（comm）](jishu/comm/index.md)            | 18  | ZeroMQ 消息栈 · SSH 远程控制 · Protocol Buffers 序列化 · FFI/IDL/TVM FFI 与接口概念辨析 · Windows 移动热点共享出口机制                                                |
| [📦 容器生态（containers）](jishu/containers/index.md) | 17  | OCI 运行时 · 存储驱动 · Podman 工具链 · podman-py Python SDK · AI 容器配方 · 微沙箱与安全运行时（CubeSandbox / microsandbox / OpenShell）                                                                      |
| [🧠 机器学习（ml）](jishu/ml/index.md)                 | 12   | ONNX 标准/转换器/编译器/推理后端 · Apache TVM 深度学习编译器 · PyTorch 张量布局（view/reshape/contiguous） · TVM TIRx 编译基础层                                                                  |
| [📊 数据科学（data）](jishu/data/index.md)             | 18  | PyData 科学计算全栈——NumPy/pandas/matplotlib/NetworkX/Pillow/Plotly/Dash/PyTables/SymPy + Dolt 版本化数据库 + dh DoltHub CLI + Dolt MCP Server + DoltgreSQL + DoltHub SQL 引擎栈 + Dolt Go Driver + DumbodB + doltlite-python                   |
| [📐 可视化与创意编程（viz）](jishu/viz/index.md)           | 5   | 3Blue1Brown 生态——ManimGL 动画引擎 · 视频场景 · 字幕工具链 · React 官网 · Anime.js×Three.js 适配器                                                     |
| [🦀 Rust 语言核心（rust）](jishu/rust/index.md)        | 3   | rustc 编译器流水线 · Cargo 构建系统 · RFC 设计决策                                                                       |
| [🌐 Web 开发（web）](jishu/web/index.md)             | 3   | FastAPI · GraphQL · HTML 声明式局部更新                                                                                          |
| [🐍 Python 语言核心（python）](jishu/python/index.md)  | 3   | CPython 解释器核心架构 · Python 3.14 标准库新特性 · free-threading（no-GIL）系统教程                                                                                            |
| [💻 终端渲染（terminal）](jishu/terminal/index.md)     | 3   | Textualize 终端生态（rich/textual）、OpenTUI 终端 UI（TypeScript API + Zig native core）与 argcomplete CLI 补全源码中文教程                                                                       |
| [🔧 开发与协作（dev）](jishu/dev/index.md)            | 11  | Git 版本控制 · GitHub 平台（Gist/Actions/MCP Server/PyGithub）· 开源实践（参与/项目准备/README 模板）· public-apis 公共 API 清单 · Plane 开源项目管理平台自托管教程（三套版本/三层时间尺度/部署运维）· 钉钉工作区 CLI（命令契约/静态管线/Agent 集成）· SkylineVPN CLI 发行工程（双寻址拓扑/双哈希校验/泄漏扫描/发布门）· SkylineVPN 规则清单仓（gfwlist 编译/父后缀归约/日期 tag + latest 双通道） |
| [🚗 智能驾驶与无人驾驶（autonomous）](jishu/autonomous/index.md) | 4 | Autoware 安装与基础 · ROS2 概念 · DDS 与 QoS · 数据集/术语/资源生态                                            |
| [🖥️ GUI 桌面开发（gui）](jishu/gui/index.md) | 6 | Qt/PyQt 桌面开发（Qt for Python 官方机制 · PyQt5 实战）· tkinter 标准库生态（GUI 设计 · 手册 · tkinterx 扩展库） |
| [🏠 物联网（IoT）](jishu/iot/index.md) | 12 | Home Assistant 源码解读 · TuyaOpen IoT SDK · 向日葵远控产品矩阵 · 贝锐生态 · 厂商与工具横向对比 · 星辰300 端侧 AI 资讯核验 · 嵌入式周报·第三期资讯核验 · RISC-V 车规 MCU 博文核验 · openTPU 加速器源码精读 · HWE Bench LLM 硬件基准源码精读 · RTX Spark Windows本地AI PC概念教程 · McuBuddy MCU 调试 MCP 工具博文核验 |
| [🖥️ 系统与基础设施（systems）](jishu/systems/index.md) | 5 | WSL 子系统中文教程 · WSL 自定义发行版构建 · PowerShell 5 困境防御 · openKylin kylin-wlcom Wayland 合成器（wlroots 0.17）源码精读 |
| [☁️ 云厂商开放 API SDK（cloud）](jishu/cloud/index.md) | 1 | 腾讯云 Python SDK（tencentcloud-sdk-python）源码精读——TC3 签名 · 凭证提供链 · 重试熔断 · httpx 异步栈 · 代码生成产品层 |
| [🏗️ 基础设施即代码与云应用部署（iac）](jishu/iac/index.md) | 2 | SST v4.17.2 源码与官方文档教程——配置模型、Pulumi 执行路径、provider/组件、runtime、资源链接与 Live/Mosaic 开发边界；微信云托管官方文档教程——资源模型、发布单灰度、调用身份透传、生态集成、计费口径与安全迁移边界 |

```{toctree}
:hidden:
:maxdepth: 7

meta/index
guoxue/index
zhexue/index
kexue/index
wenxue/index
yixue/index
sheke/index
yishu/index
jishu/index
```
