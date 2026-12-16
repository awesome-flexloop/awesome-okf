---
type: reference
title: 信源台账（S1–S7 · F-001–F-044 · T-001–T-012）
description: miaowu-digital-art-guide 束的信源清单与编号事实台账——S1 单篇厂商公众号文章为唯一事实源，S2–S3 官方文档用于交叉核验入口、上传附件与模型名，S4–S5 核验 p5.js 与 @types/p5 存在性，S6–S7 同库束作分工对照；F-001–F-014 为可机械复核的页面事实，F-015–F-044 为源文主张；T-001–T-012 为本束推断构造物
tags: [meoo, miaowu, generative-art, p5js, prompt, source-ledger]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T11:50:00+08:00"
status: draft
stale_after: "2027-06-03"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/Vl52qpP0asa1Sec6a5g6Mg
    title: 小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）（微信公众号「秒悟Meoo」，2026-12-03）
  - id: S2
    resource: https://docs.meoo.com/features/web-apps
    title: 网页应用搭建 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S4
    resource: https://p5js.org/
    title: p5.js 官网
  - id: S5
    resource: https://www.npmjs.com/package/@types/p5
    title: "@types/p5 - npm"
  - id: S6
    resource: ../../miaowu-vibe-video-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 知识短片（Vibe 视频）制作指南
  - id: S7
    resource: ../../miaowu-product-guide/index.md
    title: 同库知识包 · 秒悟 Meoo 产品功能全景指南
---

# 信源台账

## 1. 信源清单

| ID | 类型 | 标题 | 定位 | 可用范围 |
|---|---|---|---|---|
| `S1` | 厂商公众号文章（微信） | [小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）](https://mp.weixin.qq.com/s/Vl52qpP0asa1Sec6a5g6Mg) | 微信公众号「秒悟Meoo」，2026-12-03 15:28 | **唯一事实源**：本束全部 F 编号均出自此篇 |
| `S2` | 官方文档 | [网页应用搭建](https://docs.meoo.com/features/web-apps) | `docs.meoo.com/features/web-apps` | 交叉核验：网页应用入口四步（描述需求→AI 编程开发→预览与测试→应用发布）、上传附件（图片/视频/文件）、调整需求/版本回滚/版本对比 |
| `S3` | 官方文档 | [支持模型介绍](https://docs.meoo.com/features/models) | `docs.meoo.com/features/models` | 交叉核验：Kimi K3.1 Pro、Qwen4-Max、Qwen3.8-Max 等模型清单；Qwen4-Max 支持文本/图片/视频输入 |
| `S4` | 官方站点 | [p5.js 官网](https://p5js.org/) | `p5js.org` | 交叉核验：p5.js 为创意编程库（站点标题 `p5.js`） |
| `S5` | 包注册表 | [@types/p5 - npm](https://www.npmjs.com/package/@types/p5) | `registry.npmjs.org/@types/p5/latest` | 交叉核验：`@types/p5` 存在（最新 1.7.7） |
| `S6` | 同库知识包 | [miaowu-vibe-video-guide](../../miaowu-vibe-video-guide/index.md) | 本分组 | 分工对照：同样依托 Meoo 做代码动画，但产出是录制成短片的知识视频 |
| `S7` | 同库知识包 | [miaowu-product-guide](../../miaowu-product-guide/index.md) | 本分组 | 上游平台功能事实源，术语对照 |

> **独立性与同源声明**：`S2`、`S3` 均为 Meoo 平台方官方口径，与 `S1` 同源（同属平台方一手材料），**不构成对 `S1` 提示词效果与活动条款的独立核验**；`S4`、`S5` 为第三方站点/包注册表，仅用于核验技术名词存在性。全部来源均无第三方独立评测、无外部媒体报道。

## 2. 页面事实（F-001–F-014，可机械复核）

| 编号 | 事实 | 类型 | 信源 | 定位 |
|---|---|---|---|---|
| F-001 | 文章标题为「小红书刷屏的数字艺术，用 Meoo 就能做！（附提示词）」 | page_fact | S1 | `og:title` |
| F-002 | 发布账号为「秒悟Meoo」（`gh_56db2b150d94`） | page_fact | S1 | 页面顶部 `js_name` |
| F-003 | 发布时间为 2026 年 12 月 3 日 15:28:52（`ct=1796282932`，UTC+8） | page_fact | S1 | 页面时间行 |
| F-004 | 永久链接为 `https://mp.weixin.qq.com/s/Vl52qpP0asa1Sec6a5g6Mg` | page_fact | S1 | 地址栏 |
| F-005 | 正文文本层约 **14,613 字符、224 个非空段落**（`#js_content` 去标签后按行切分，2026-12-16 抓取快照） | page_fact | S1 | 正文节点 |
| F-006 | 正文结构：导语 →「方式一｜只给提示词」→「方式二｜提示词 + 参考图」（01/02/03 三个例子）→「方式三｜只给参考视频」→ 文末抽奖活动 | page_fact | S1 | 小标题层 |
| F-007 | 页面无作者署名（`meta author` 为空）、无参考文献列表、无「广告／赞助／推广」标注；发布账号为平台方官方公众号 | page_fact | S1 | 页面头部与正文 |
| F-008 | 正文含 **4 个「提示词（框内上下滑动查看）」折叠块**，对应 4 段完整提示词：**《捕梦网》约 5,747 字符、01《垂钓》约 1,578 字符、02《月光花园》约 1,869 字符、03《钢琴线帘星月坠》约 2,613 字符**（四段合计约 11,807 字符，占正文约八成） | page_fact | S1 | 提示词块 |
| F-009 | 4 段提示词前均有一行相同的模型与模式建议：「模型任选 Kimi K3.1 Pro、Qwen4-Max 或 Qwen3.8-Max，模式建议选『极致』」 | page_fact | S1 | 提示词块上方 |
| F-010 | 正文配图 **8 张**（含参考图与生成效果图）、内嵌视频 **1 个**（`wxv_4809814142008393737`） | page_fact | S1 | 正文 `<img>` 与 `<iframe>` |
| F-011 | 全文**没有**成本、积分消耗、开发耗时、生成成功率或失败率数据 | page_fact | S1 | 全文检索 |
| F-012 | 文末活动：晒作品抽 1 位送「Meoo 包包」；参与两步——用 Meoo 制作并发布一件数字艺术作品；把作品链接私信公众号后台并在评论区留下作品灵感；**12 月 10 日**从符合要求的评论投稿中抽出 1 位；未见参与地区与评审细则 | page_fact | S1 | 文末活动段 |
| F-013 | 全文**没有**作品线上链接、源码仓库或可访问 demo；所给只有提示词文本、参考图与效果图/视频 | page_fact | S1 | 全文检索 |
| F-014 | 方式三**未给出完整提示词**，只有两句短指令：一句复刻指令与一句改稿指令 | page_fact | S1 | 方式三段 |

## 3. 源文主张（F-015–F-044，平台方自述口径）

### 3.1 导语（F-015–F-018）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-015 | 文章开头说最近刷小红书「感觉快被『数字艺术动画』刷屏了」 | author_claim | S1 | 导语第 1 段 | single-source |
| F-016 | 源文把「数字艺术动画」简单定义为：用电脑、平板等数字工具创作的 p5.js 动画 | author_claim | S1 | 导语第 1 段 | single-source（窄化定义，核验项 9 ⚠️） |
| F-017 | 源文主张：当数字艺术遇上 AI，哪怕没学过设计或编程，也可以用 Meoo 帮你实现 | author_claim | S1 | 导语第 2 段 | single-source |
| F-018 | 源文用「三个方式」带读者上手做数字艺术动画 | author_claim | S1 | 导语第 2 段 | single-source |

### 3.2 方式一：只给提示词（F-019–F-028）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-019 | 方式一标题：只给提示词，把脑海里的画面做出来 | author_claim | S1 | 方式一小标题 | single-source |
| F-020 | 第一次写，先交代三件事：画面里有什么、它怎么动、碰一下会发生什么 | author_claim | S1 | 方式一第 1 段 | single-source |
| F-021 | 示例《捕梦网》作品目标：近白纸面上的平面方格收进左侧倾斜细椭圆框，格线变柔软布网；粉花、金花与绿叶逐渐长出；风把网右上吹起、花叶离网飘散；几只朱红小鸟自左向右穿场，个别在网口拉扯并叼走花叶；风停后布网顺重力垂落，留下稀疏花叶与大块留白 | author_claim | S1 | 《捕梦网》一、作品目标与运行方式 | single-source |
| F-022 | 《捕梦网》运行约束：自动播放；画布上的点击、触摸和拖动对播放和网体都没有影响；刷新或有效视口尺寸变化时清空场景从方格重新开始；一轮结束后保持带残花的垂网；页面无需操作说明、评分、弹窗、播放按钮、音效、滚动或自动循环；**优先使用原生 P5JS** | author_claim | S1 | 同上 | single-source |
| F-023 | 《捕梦网》构图与图层：白底 `#fff`；backing store = W/H × devicePixelRatio，`setTransform(dpr,0,0,dpr,0,0)`；标题 (0.05W,0.04H) 28px；三行短诗 22px/40px 行距，优先 Ma Shan Zheng 或楷体/serif；绘制顺序「白底→文字→存活网线→椭圆框和短柄→附着花叶→空中花叶→飞鸟」；主要色彩限于花叶与小鸟，避免渐变背景、阴影、发光和纹理叠层；390px 竖屏适配；提供可读作品标题与画面说明 | author_claim | S1 | 《捕梦网》二、构图、视觉风格与图层 | single-source |
| F-024 | 《捕梦网》网格与相变：45 行 × 30 列 = 1,350 质点；仅右/下邻边共 2,625 条约束、无对角支撑；静止长度 = 初始格边长 × 0.95；椭圆中心 (0.15W, 0.50H)、rx=0.045W、ry=0.30H、顺时针旋转 0.15 rad；第 100 帧只保留 146 个周边点固定、释放 1,204 个内点；100–180 帧用 easeOutQuad 插值；第 180 帧起锁定边界；椭圆框第 35 帧起笔、第 100 帧闭合，短柄约第 71 帧出现、第 100 帧画全 | author_claim | S1 | 《捕梦网》三、网格、椭圆与相变 | single-source |
| F-025 | 《捕梦网》时序与物理：逻辑帧 f、统一 60 步/秒标尺；建议固定步长推进、限制追赶步数并处理后台长间隔；Verlet 惯性 0.988×(pos−prev)、重力 (0,0.15)、每步松弛 3 轮、correction=(rest−distance)/distance·0.18·0.5；风量 envelope 分段（f<120 为 0；120–220 为 ((f−120)/100)²；220–500 为 1；500–620 为 (1−(f−500)/120)²；≥620 为 0）；每点系数 I 与随机微扰；关键帧换算 100≈1.67s、180≈3s、220≈3.67s、500≈8.33s、620≈10.33s、800≈13.33s | author_claim | S1 | 《捕梦网》四、帧时序、物理和风 | single-source |
| F-026 | 《捕梦网》花叶、粒子与鸟：花叶类型 40% 粉花/38% 黄花/22% 叶子；出生帧 120+160·(0.55D+0.45rand)、出生后约 18 帧 easeOutQuad 长大；风量>0.1 时每步尝试 floor(14·envelope) 次撒粒子、概率约 0.5·envelope、约 70% 同时清掉点的花叶标记、粒子上限 500；鸟状态 flying→pulling→escaped；f∈[120,800] 且为 5 的倍数、活动鸟<40 时约 85% 概率生成；pulling 持续 35–69 步、拉力 P=2+4·pullAge/pullDuration；到期清花叶并在鸟喙加小叶片、约 20% 概率把邻接约束标为 dead；不承诺每轮都能看到特定位置断线 | author_claim | S1 | 《捕梦网》五、花叶与离网粒子；六、小鸟 | single-source |
| F-027 | 《捕梦网》验收条款：开场验收（约 0.6s 起描边、约 1.7s 收网、无瞬间替换跳切）；盛风验收（约第 220–499 帧网钉左椭圆边缘向右展开、确认至少一次 pulling→escaped、可用受控随机值覆盖断线分支）；收尾验收（约第 620 帧后风归零、第 800 帧后无新鸟、残花与垂网保留）；输入与视口验收（点击拖动不触发新场景、改窗口尺寸回第 1 帧、至少检查 1440×900 与 390×844、同视口 DPR 1 与 2 几何一致、窄屏无横向滚动、字体加载失败仍能播放）；交付源代码、启动方式及验证说明，并写明实际完成的验证与为适配环境改变的行为 | author_claim | S1 | 《捕梦网》七、工程组织与验收 | single-source |
| F-028 | 《捕梦网》要求使用已授权的短诗（缺省可用原创文案）、不硬编码托管平台水印和署名，并提供无障碍可读作品标题与画面说明 | author_claim | S1 | 《捕梦网》二 | single-source |

### 3.3 方式二：提示词 + 参考图（F-029–F-038）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-029 | 方式二标题：提示词 + 参考图，把难描述的动作给 Meoo 看 | author_claim | S1 | 方式二小标题 | single-source |
| F-030 | 方法句：参考图用来说明画面长什么样，提示词用来交代你想让哪里动起来 | author_claim | S1 | 方式二第 1 段 | single-source |
| F-031 | 例 01《MoonFishing》（提示词称《垂钓》）：用上传参考图 + p5.js 创作持续播放、支持鼠标和触屏交互的动态艺术作品；4:5 竖幅、逻辑尺寸 448×560 居中缩放；蜘蛛放线 → 月亮下落 → 蛛丝拉紧回弹 → 蝴蝶循光聚拢成 53 只；鼠标牵动月亮与蛛丝、吸引蝶群、点击散微光；60fps 目标；确定性场景时间 + 固定随机种子；离线可打开 | author_claim | S1 | 方式二 · 01《MoonFishing》 | single-source |
| F-032 | 《MoonFishing》无 UI 约束：不添加可见标题、副标题、英文标语、编号、荣誉文字、说明文案、水印、标志、导航、按钮、进度条、控制面板或悬浮提示；作品名称仅用于页面元信息；月亮只在开场落下一次、不自动收回或循环重播 | author_claim | S1 | 同上 | single-source |
| F-033 | 《Moonlight Garden》底图做法：把上传参考图直接作为视觉底图，保留原始像素、构图、材质、颜色和光影；不要用程序化几何图形重新绘制喷泉、花丛、池面或其他主体；不要生成另一张近似图片替换参考图；所有动态效果叠加在参考图之上并与原图坐标精确对齐 | author_claim | S1 | 方式二 · 02《Moonlight Garden》 | single-source |
| F-034 | 《Moonlight Garden》动效与约束：开场静置约 2.6 秒 → 顶部喷流先启动 → 上/中/下三层水幕依次展开 → 约 10 秒后稳定；水流在空中喷出 Meoo 四个字母；「**最高优先级：零文字、零 UI**」并逐项枚举禁止（标题/按钮/悬浮球/快捷键说明/页眉页脚/Toast/默认隐藏按钮等），「不要以『方便操作』『完善功能』为理由主动添加界面」；技术栈 React + TypeScript + 原生 Canvas 2D、单 Canvas 承载全部视觉；指针靠近植物弯曲、离开回弹；禁止极光/竖向光丝/激光束、荧光绿/满屏星芒/全局灰白雾、人物/仙子/建筑等 | author_claim | S1 | 同上 | single-source |
| F-035 | 例 03《琴上星河》（提示词标题《钢琴线帘星月坠》）：React + Vite + p5.js 实例模式（依赖 `p5` 与 `@types/p5`）；竖屏 9:16、逻辑坐标 1080×1920、统一 `viewScale` 缩放；总时长 18 秒；`mulberry32` 固定种子；**固定步长累加器 `dt=1/60`、每帧最多补 6 步**；支持 `?t=秒数` 定位定格用于截图验收；`setup` 末尾同步渲染一帧；键盘 Space/R/H；工程三层 `config.ts` / `simulation.ts` / `render.ts` | author_claim | S1 | 方式二 · 03《琴上星河》 | single-source |
| F-036 | 《琴上星河》给出 5 组关键参数：`keyboard`（x0=96 x1=984 top=196 height=112 …）、`curtain`（anchorY=300 lenMin=0.34 lenMax=0.62 segTarget=26 releaseStart=1.1 releaseSpan=0.5 bounceRest=0.34 …）、`ornament`（streamStart=4.0 streamSpan=9.2 perThreadMax=28 hangRatio=0.14 moonRatio=0.1 moonSize=[14,38] … groundY=1730 pileBins=24 pileDeposit=0.55 pileMax=150）、`physics`（gravity=1500 damping=0.9905 iterations=7）、`colors`（gold=(242,181,60) 等） | author_claim | S1 | 同上「关键参数」节 | single-source |
| F-037 | 《琴上星河》「避坑清单（本次返工教训，必读）」6 条：× 线帘从左到右顺序释放；× 预设梯形堆基+暗色剪影（只靠沉积高度场与 `restY` 埋层）；× 每帧重定位到当前堆顶；× 靠微风力做回弹摇摆（须释放瞬间给横向初速度）；× 用 `toDataURL` 长度判断画布有无内容（用 `getImageData` 采样）；× 变步长物理（必须固定步长累加器） | author_claim | S1 | 同上「避坑清单」节 | single-source |
| F-038 | 《琴上星河》验收检查点（`?t` 定位截图）：`t=2` 键盘自弹、线帘未落；`t=3` 瀑布下坠+回弹摇摆；`t=8` 星月流非匀速下滑+朦胧星芒；`t=17.9` 终态底部 1–2 层密实发光堆、顶缘起伏两端收边、无空心无预设轮廓、顶部仅黑白键键盘 | author_claim | S1 | 同上「验收检查点」节 | single-source |

### 3.4 方式三与文末（F-039–F-044）

| 编号 | 事实 | 类型 | 信源 | 定位 | 状态 |
|---|---|---|---|---|---|
| F-039 | 方式三标题：只给参考视频，从一段喜欢的画面开始 | author_claim | S1 | 方式三小标题 | single-source |
| F-040 | 方式三做法：刷到喜欢的数字艺术作品，可以直接把视频发给 Meoo，说一句「帮我复刻这个数字艺术作品。」 | author_claim | S1 | 方式三第 1 段 | single-source |
| F-041 | 方式三迭代：第一版出来后想换什么，就在原来的对话框里接着说；示例《月流》「把白色满月换成淡金色的新月，月光沿着山壁流下来的效果保留」；从换一个元素开始，边看预览边改 | author_claim | S1 | 方式三第 2 段 | single-source |
| F-042 | 文末再次建议：选择 Kimi K3.1 Pro、Qwen4-Max 或 Qwen3.8-Max，模式建议选「极致」，任选一个模型开始创作 | author_claim | S1 | 文末活动前段 | single-source |
| F-043 | 活动参与方式两步：用 Meoo 制作并发布一件数字艺术作品；把作品链接私信给公众号后台并在本文评论区留下作品灵感 | author_claim | S1 | 文末活动段 | single-source |
| F-044 | 12 月 10 日将从符合参与要求的评论投稿中抽 1 位创作者，送一个 Meoo 包包（源文 12-03 发布，以 2026-12-16 复核已过期） | author_claim | S1 | 文末活动段 | single-source + expired |

> 计数：F-001–F-044 共 44 条（页面事实 14 + 源文主张 30），连续无跳号。

## 4. 编者构造物（T-001–T-012）

| 编号 | 构造物 | 性质 | 用途 |
|---|---|---|---|
| T-001 | 三档输入选择表（手头材料 → 方式） | 流程判据 | [01 §1](../concepts/01-three-ways.md)；[05 §1](../concepts/05-adoption-checklist.md) |
| T-002 | 「开篇三件事」提问模板（有什么 / 怎么动 / 碰一下） | 提问模板 | [01 §2](../concepts/01-three-ways.md) |
| T-003 | 七段式提示词骨架（目标运行 / 视觉图层 / 系统相变 / 时序物理 / 元素事件 / 交互例外 / 工程验收） | 提示词骨架 | [02 §3](../concepts/02-prompt-anatomy.md) |
| T-004 | 可复现三件套（固定步长 + 固定种子 + `?t=` 定位定格） | 工程要求 | [02 §4](../concepts/02-prompt-anatomy.md) |
| T-005 | 参数化写法模板（5 组命名常量） | 提示词模板 | [03 §3](../concepts/03-reference-driven.md) |
| T-006 | 验收检查点写法（按时刻 / 按阶段） | 验收模板 | [03 §5](../concepts/03-reference-driven.md) |
| T-007 | 参考图两种用法对照（氛围参考 / 底图约束） | 判据表 | [01 §3](../concepts/01-three-ways.md)；[03 §1](../concepts/03-reference-driven.md) |
| T-008 | 参考视频复刻 + 单变量迭代法 | 迭代纪律 | [01 §4](../concepts/01-three-ways.md) |
| T-009 | 术语门槛表（p5.js / Canvas 2D / DPR / Verlet / 固定步长 / mulberry32…） | 术语表 | [04 §3](../concepts/04-boundaries-and-trust.md) |
| T-010 | 四层可信度分层表（官方已印证 / 源文口径 / 已过期 / 无法核验） | 引用规范 | [04 §1](../concepts/04-boundaries-and-trust.md) |
| T-011 | 24 项自查清单（A 输入 / B 规格 / C 物理与时序 / D 禁令与交互 / E 验收与边界） | 清单 | [05 §3](../concepts/05-adoption-checklist.md) |
| T-012 | 版权与安全红线（不复制源图、自备授权、不转贴凭证链接、不编造效果） | 红线 | [04 §5](../concepts/04-boundaries-and-trust.md) |
