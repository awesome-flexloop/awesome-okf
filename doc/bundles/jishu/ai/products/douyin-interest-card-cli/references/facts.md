---
type: Reference
title: "事实台账：兴趣卡产品与 interest-card-cli（F-001~F-099）"
description: "按原文明确／公开源核验／本机实测／本库推断四层登记的编号事实，每条标注来源与证据等级；私域飞书信源的访问限制与排除项见 source-manifest.md。"
tags: [事实台账, 抖音兴趣卡, interest-card-cli, 信源分层]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# 事实台账（F-001~F-099）

> 本台账是本束全部概念与示例的事实底座。引用方式：正文以 `[F-xxx]` 标注。
> 信源清单、访问权限与采集方法见 [source-manifest.md](source-manifest.md)；命令的逐参数地图见 [command-map.md](command-map.md)。

## 证据等级图例

| 标记 | 含义 |
|---|---|
| 【飞书1·原文】 | 直接来自飞书文档《兴趣卡CLI使用说明与实践案例》（私域，需字节租户权限） |
| 【飞书2·原文】 | 直接来自飞书文档《抖音「兴趣卡」产品介绍》（私域，需字节租户权限） |
| 【公开·安装指南】 | 来自字节公开 CDN 上的《抖音兴趣卡 CLI 安装指南》（匿名可读） |
| 【公开·npm】 | 来自 npm registry `@open-dy/interest-card-cli` 的 readme 与版本元数据 |
| 【实测·CLI】 | 2026-12-20 在本机执行 `interest-card-cli --version/--help` 的一手输出（版本 0.1.14） |
| 【本机·Skill】 | 来自本机随 CLI 分发的 `douyin-interest-card-cli` 技能文件（`~/.trae-cn/skills/` 与安装指南所述 `~/.agents/skills/` 同源体系） |
| 【推断】 | 本库基于上述材料的归纳/解释，不是任一信源的逐字陈述 |

---

## A. 产品定义、形态与玩法（F-001~F-024）

**F-001** 抖音兴趣卡是 AI 生成的**互动内容体裁**：创作者通过自然语言对话，把用户感兴趣的垂类内容制作成可以点击、选择、滑动和体验的交互卡片。【飞书2·原文】

**F-002** 作品发布上线后，可在抖音信息流分发给兴趣匹配的用户；用户可在信息流中直接参与轻量互动，也可进入兴趣卡**落地页**深度体验。【飞书2·原文】

**F-003** 官方归纳四个功能亮点：①简单易上手——创作者中心 AI 工坊对话式零代码生成，可边预览边调整文案、画面与玩法；②内容强交互——投票、答题、做选择均有即时结果；③真实可分发——上线后在信息流按兴趣匹配分发，但实际曝光取决于平台分发策略与作品表现，不承诺流量；④能力可延展——基于容器可调用抖音开放能力，如获取用户信息、地理位置信息。【飞书2·原文】

**F-004** 兴趣卡创作产物包括「卡面」和「落地页」两个部分，目前两部分**必选**，不存在只生成卡面或只生成落地页的情况；建议能在卡片上完成的互动尽可能放在卡面，落地页延伸更多功能（如获取更多信息），且落地页信息不与卡面重复。【飞书2·原文】

**F-005** 卡面上的交互动作是「点击」，通过点击可实现：选择/投票、点击/拖动、翻卡/揭晓、滑动/评分、限时作答等；如需上下左右滑动、长按等交互，须引导用户从卡面点击进入落地页完成。【飞书2·原文】

**F-006** 玩法 1/14 **导览型**：用户浏览/点击不同分类 → 系统结构化展示主题相关信息 → 用户查看详情内容。【飞书2·原文】

**F-007** 玩法 2/14 **推荐型**：用户选择偏好或输入个人条件 → 系统基于偏好匹配筛选 → 推荐个性化结果。【飞书2·原文】

**F-008** 玩法 3/14 **测评型**：用户回答多道选择题 → 系统评估用户特质/倾向/知识水平 → 输出测评结果与解读。【飞书2·原文】

**F-009** 玩法 4/14 **挑战型**：用户逐题作答（有明确对错）→ 系统即时判分并统计正确率 → 输出成绩/排名/错题。【飞书2·原文】

**F-010** 玩法 5/14 **生成型**：用户输入创意/意向/个人信息 → 系统 AI 生成定制化内容/方案/图片 → 输出生成结果。【飞书2·原文】

**F-011** 玩法 6/14 **解析型**：用户输入问题/困惑/信息 → 系统基于知识库/AI 分析解读 → 输出解析与建议。【飞书2·原文】

**F-012** 玩法 7/14 **查询型**：用户输入关键词/条件 → 系统检索客观信息（天气/位置/数据）→ 输出查询结果。【飞书2·原文】

**F-013** 玩法 8/14 **打分型**：用户输入信息或上传照片 → 系统按维度进行主观评分 → 输出分数+评价。【飞书2·原文】

**F-014** 玩法 9/14 **计算型**：用户输入数值参数 → 系统按公式进行数值计算 → 输出计算结果。【飞书2·原文】

**F-015** 玩法 10/14 **刷题型**：用户逐题作答 → 系统即时反馈对错并记录错题 → 输出答题结果+错题本。【飞书2·原文】

**F-016** 玩法 11/14 **学习型**：用户逐张/逐题点击翻页 → 系统按序展示知识点 → 输出学习内容。【飞书2·原文】

**F-017** 玩法 12/14 **抽签型**：用户点击触发 → 系统随机抽取结果 → 输出随机答案/运势/签文。【飞书2·原文】

**F-018** 玩法 13/14 **打卡型**：用户每日完成指定动作并签到 → 系统记录打卡日期/连续天数 → 输出打卡记录。【飞书2·原文】

**F-019** 玩法 14/14 **投票型**：用户对选项投票/表态 → 系统统计票数 → 输出投票结果。【飞书2·原文】

**F-020** 平台明确给出 9 个鼓励创作方向：①特效与小游戏（合成、消除等可直接上手的休闲互动）；②剧情·AI 原生影像（人生模拟与角色抉择）；③剧情·悬疑推理短剧（解谜、搜证、案件推理）；④情感（人格与情感趣味测评，结果仅作娱乐）；⑤科技·数码产品（数码观点投票，表态后查看结果）；⑥汽车·新车（购车需求匹配，该玩法仍在探索，以平台开放能力为准）；⑦汽车·周边（交通责任判断与规则解读：先让用户选择责任判断，再展示有可靠来源的官方答案与规则解释，投票结果不作为责任认定）；⑧知识科普（可点击、可翻卡的知识点）；⑨学习刷题（题目—作答—答案解析，可延展题库/连续学习）。【飞书2·原文】

**F-021** 官方生产方式一：使用**实名抖音账号**登录[抖音创作者中心](https://creator.douyin.com/creator-micro/home) → AI 工坊，以自然语言对话创作；使用问题可在「创作者中心 → AI 工坊 → 项目库 → 右上角小耳机图标」的工坊助手处咨询。【飞书2·原文】

**F-022** 兴趣卡有三个分发渠道：①信息流 Feed——日常浏览中兴趣匹配分发，卡内直接互动或进落地页；②搜索——主动搜索相关作品时在结果页发现并打开；③侧边栏——通过入口或兴趣卡广场进入，用于主动获取与回访已体验卡片。【飞书2·原文】

**F-023** 官方列出四项预期收益：带动账号涨粉、增强粉丝互动、拓展创作形式、探索更多经营可能（未来经营形式以平台后续开放为准）。【飞书2·原文】

**F-024** 平台当时正在内测**创作者收益方式，尚未开放**；后续开放范围与规则由平台另行同步。不得把兴趣卡描述为已有直接收益分成。【飞书2·原文】

## B. CLI 定位、适用场景与 FAQ（F-025~F-034）

**F-025** CLI（Command-line Interface，命令行界面）是在没有图形界面下以文本命令操作电脑的工具；`interest-card-cli` 即兴趣卡领域的命令行工具。【飞书1·原文】

**F-026** 兴趣卡原本只能在抖音创作者中心通过自然语言对话生成；开放 CLI 后，可以使用**豆包工作、Trae、DSH 等三方 Agent** 来生成、修改兴趣卡。【飞书1·原文】

**F-027** 官方给出三种适用情况：①已在三方 Agent 上有成熟互动作品，可用 CLI 快速生成兴趣卡；②习惯在三方 Agent 平台操作，通过安装 CLI 实现；③直接用熟悉的三方 Agent 生成兴趣卡。【飞书1·原文】

**F-028** 快速安装方式：把公开 CDN 安装指南链接发给 AI Agent，由其按指南装好 CLI 和 skill，并把登录二维码/授权链接发给用户完成抖音登录；飞书1 中该链接带渠道参数 `?c=doc`。【飞书1·原文】

**F-029** 官方推荐的三句体验提示词：①「把我的兴趣卡列表拉出来」；②「${项目链接}，帮我把这张兴趣卡的封面修改得更吸引用户点击」；③「帮我按照这个录屏生成一张同类型兴趣卡」。【飞书1·原文；飞书2 同样收录】

**F-030** FAQ：兴趣卡 CLI 支持哪些 AI Agent 平台？官方答复「**通用 Agent 平台均支持**」。【飞书1·原文】

**F-031** FAQ：能否在三方 Agent 直接创建兴趣卡？官方答复「可以直接在三方 Agent 直接创建兴趣卡，**无需邀请码**」。【飞书1·原文】

**F-032** FAQ：能否在三方 Agent 直接发布兴趣卡？官方答复「**不可以**，需要回到创作者中心发布兴趣卡」。【飞书1·原文】

**F-033** FAQ：移动端 Agent 是否可以安装？官方答复「可以，但对 Agent 本身有要求。通常豆包等的工作版本可以安装兴趣卡 CLI」。本束未实测任何移动端 Agent。【飞书1·原文】

**F-034** 飞书1 末尾附有官方「抖音兴趣卡CLI讨论群」群卡片；其 `chat-id` 属于平台内部技术标识，本束**不转写、不入库**，仅记录「存在官方讨论群」这一事实。【飞书1·原文；本库处理】

## C. 发布流程与场景配置（F-035~F-038）

**F-035** CLI 模式无法直接发布兴趣卡；需回到**创作者中心 — AI 工坊**确认兴趣卡及落地页预览效果，再点击页面右上角【发布】或预览页上的【发布 tab】，进入兴趣卡信息配置与发布。【飞书2·原文；与 F-032 一致】

**F-036** 在【兴趣卡配置】中填写基础信息，包括兴趣卡名称、介绍等，应根据兴趣卡实际内容填写。【飞书2·原文】

**F-037** 按需求用开关配置三个应用场景：①**侧边栏**——可在抖音侧边栏查看并分享自己创作的兴趣卡；②**Feed**——支持在抖音 Feed 流中被有相同兴趣爱好的用户浏览（官方标注「建议开启」）；③**搜索**——支持在抖音搜索结果页被用户搜到并浏览。【飞书2·原文】

**F-038** 确认配置后点击【确认发布】完成发布并等待审核；【发布配置】界面可查看各项配置信息，【发布结果】界面可查看整体及各场景的审核状态、结果与驳回理由。【飞书2·原文】

## D. 公开安装指南与首次引导（F-039~F-052）

**F-039** 安装包发布在 npm 官方源 `https://registry.npmjs.org/`；环境要求 **Node.js 22 及以上**（自带 npm/npx），并能访问 npm 官方源；在有沙箱的 Agent 中命令需联网执行，遇网络报错需用户在审批中允许。【公开·安装指南】

**F-040** 第 1 步安装命令（两个 registry 参数均不可省）：`npx -y --registry https://registry.npmjs.org/ --@open-dy:registry=https://registry.npmjs.org/ @open-dy/interest-card-cli@beta install --skip-login --json`；省略 scope registry 时，本机/目录 `.npmrc` 可能把 `@open-dy` 指向未同步镜像，导致装到旧版本或 404。【公开·安装指南】

**F-041** 该命令全局安装 `interest-card-cli`，并通过 `npx skills` 把兴趣卡 skill 装给本机 AI Agent（`~/.agents/skills` 等）；只装给本机检测到的 Agent，因此返回的 `data.skills.agents` 可能比指南列举的少。返回 `ok:true` 即成功，`data.cli.version` 为版本，`data.skills.agents` 为装入 skill 的 Agent 列表，`data.entrySkill` 为入口 skill 绝对路径。【公开·安装指南】

**F-042** 渠道码规则：仅当指南链接以 `?c=` 加一段字符结尾（如 `…guide.md?c=xhs`）时，才在安装命令末尾追加 `--channel` 与该字符（如 `--channel xhs`）；链接没有 `?c=` 就不要加，也不得自行编造。【公开·安装指南】

**F-043** 当返回 `ok:false` 且 `error.details.installCommand` 存在（常见于无全局安装权限）时，应把该命令原样发给用户在自己的终端执行，完成后重新执行第 1 步。【公开·安装指南】

**F-044** 第 2 步登录命令 `interest-card-cli login --json` 立即返回授权链接，CLI 不会自行打开浏览器；`data.status` 为 `awaiting_authorization` 时，必须把 `data.userMessage` **一字不改**作为回复发给用户（其中含以 `https://creator.douyin.com/` 开头的完整链接与有效期说明），并用中文告知 `data.expiresAtText`（链接最长约 10 分钟有效）；不得只概括为「请打开授权链接」。【公开·安装指南；与【本机·Skill】一致】

**F-045** 等待方式按命令工具能力二选一：①能后台运行且退出时自动唤醒的，后台启动 `interest-card-cli login --wait --link-sent --json` 后立即结束本轮，最终回复即 `data.userMessage`，不得前台等待或轮询；②任一条件不满足则不跑 `--wait`，直接结束本轮并以 `data.userMessage` 收尾，用户确认后再执行一次 `login --json`。链接只能出现在本轮最终回复中（中途说明会被压缩导致链接丢失）。【公开·安装指南】

**F-046** 二维码登录仅在用户明确要求手机扫码时使用 `interest-card-cli login --qr --json`；返回 `data.status=awaiting_scan` 时发送 `data.qrImagePath` 指向的 PNG 图片（不要只发链接或终端字符画）并告知过期时间；若返回 `BROWSER_LAUNCH_FAILED` 或 `PASSPORT_QR_INIT_TIMEOUT`，说明本机出不了码，应回到链接授权。二维码过期则重新执行 `login --qr`。【公开·安装指南】

**F-047** 首次执行 `login --json` 即返回 `ok:true` 且无 awaiting 状态表示已登录；登录态与 `douyin-ai-cli` **共用**（CLI help 实测配置文件为 `~/.douyin-ai-cli/config-creator.json`），旧 CLI 登录过无需重登；**禁止读取、拼接或要求用户提供 Cookie**。【公开·安装指南；实测·CLI】

**F-048** 第 3 步：无需重启 Agent，用文件读取工具直接读 `data.entrySkill`（形如 `~/.agents/skills/douyin-interest-card-cli/SKILL.md`），之后按该 skill 执行；全局只装入口 skill，其余 skill 在 `pull` 时装入工程目录。【公开·安装指南】

**F-049** 第 4 步：读完 skill 后立即执行 `interest-card-cli list --json`（无需等用户再次要求）；列表按最近更新排序，`data.projects` 非空时把最近改过的项目（**最多 10 张**）发给用户选择，不代选、不预先 pull。展示必须是回复正文中的普通 Markdown 编号列表（不要放进代码块，否则链接不可点、长链接折行），每行格式 `1. ［<name>］（<url>）（<updatedAtText>）`（其中名称渲染为指向 url 的 Markdown 链接），不把 url 另起一行。【公开·安装指南；与【本机·Skill】一致】

**F-050** 用户选定后用选中项 `id` 拉取：`interest-card-cli pull <id> ./<目录> --json`；目录名可用项目名拼音或英文，目录已存在则换名；返回 `ok:true` 后告知用户工程目录 `data.dir`。【公开·安装指南】

**F-051** 当 `data.projects` 为空时，引导用户到创作者中心建卡入口：`https://creator.douyin.com/creator-micro/ai-application/creator?_withType=true&space=%22ai_ext_personal%22`，建好后回来再说「拉取我的兴趣卡」，从第 4 步继续。【公开·安装指南】

**F-052** 列表很长时先发最近一页；用户说名称对不上时再加 `--keyword <名称>` 或 `--page`/`--page-size` 过滤翻页（实测默认 page-size 20）。【公开·安装指南；实测·CLI】

## E. 本机 CLI 一手实测（F-053~F-069，2026-12-20）

**F-053** 本机全局安装版本经 `interest-card-cli --version` 实测为 **0.1.14**。【实测·CLI】

**F-054** 同日查 npm registry：`beta` 与 `latest` dist-tag 均指向 **0.1.16**；即本机版本落后 registry 两个补丁版本，存在版本漂移。本束命令地图以 0.1.14 实测 help 与本机 skill 为据，0.1.15/0.1.16 的命令与字段可能已有变化，实际操作以机器上的 `--help` 与 entrySkill 为准。【公开·npm；实测·CLI】

**F-055** 0.1.14 实测命令树包含：`create`、`rename`、`reply`、`answer`、`list`、`pull`、`sync`、`push`、`transfer-file`、`status`、`resolve`、`open`、`browser`、`preview`、`verify`、`logs`、`dev`、`publish`（config/check/submit/share）、`review`（status/withdraw）、`data`（metrics）、`deps`（add/remove/install）、`skills`（install/upgrade/uninstall）、`skill-event`、`install`、`login/logout`、`upgrade`、`version`。【实测·CLI】

**F-056** 所有「项目命令」都支持 `interest-card-cli card <command>` 前缀写法（如 `card push`）；账户与安装类命令（`login`、`install`、`upgrade` 等）保持顶层。【实测·CLI；公开·npm readme】

**F-057** 实测全局/通用参数：`-j, --json`（JSON 输出；sync 事件以 NDJSON 走 stderr）、`--dir <path>`（默认当前目录）、`--force`（pull 允许非空目录；push 冲突本地优先；answer 重发已答问题）、`--conversation-id <id>`、`--tenant <space>`（create/list/pull/reply/answer，默认 `ai_ext_personal`）、`--keyword`、`--page`、`--page-size`（默认 20）。【实测·CLI】

**F-058** `create` 有两种形态：`create "<prompt>"` 创建并交由平台 Agent 构建；`create --blank` 仅复制空白模板后停止，供本地 Agent 实现；`--name <name>` 可同时写列表标题。本机 skill 明确要求本地编辑流使用 `--blank`，不要把需求描述传给它，也不要在本地从零搭工程。【实测·CLI；本机·Skill】

**F-059** `push` 常用参数：`--message <text>`（版本摘要，保存为「CLI：<text>」；help 标注上限 20 chars，而本机 skill 要求**不超过 16 个中文字**——两处口径并列，实操按更严格的 skill 要求执行）、`--no-commit`（不保存沙箱 git 版本）、`--force`（冲突时本地胜出）。【实测·CLI；本机·Skill】

**F-060** 发布相关命令只有预检与辅助：`publish config [--name --summary]`（查看/保存发布表单；help 标注名称 4–20 且一个中文字按 2 计、简介最多 120 字）、`publish check`（预检，含个人页作品适配）、`publish submit`（本地+沙箱预检，就绪后以退出码 `CARD_PUBLISH_WEB_ONLY` 与 `projectUrl` 结束，发布本身在创作者网页完成）、`publish share`（生成与创作者中心分享按钮一致的抖音内打开二维码 PNG）。【实测·CLI；本机·Skill】

**F-061** 审核与数据：`review status [--watch] [--poll-interval] [--timeout] [--limit]`（查最近提交的审核发布状态，watch 默认 15 秒轮询、总超时 1800 秒）、`review withdraw [--version-id --reason]`（撤回审核中版本，默认最新版）；`data metrics` 支持 `--range 1d|7d|30d|180d`（默认 7d，北京时间）、`--start/--end`、`--metrics`（如 `show_cnt,click_cnt`）、`--trend`。【实测·CLI】

**F-062** 依赖管理：`deps add <pkg...>`/`remove`/`install` 在沙箱内改依赖并把 `package.json` 与 `pnpm-lock.yaml` 同步回本地后重启 dev 服务；`--target root|server|opencard`（默认 root 落地页）、`--dev`、`--no-sync`、`--no-restart`；本地不手改 package.json/lock，也不本地装包。【实测·CLI；本机·Skill】

**F-063** skill 管理：`skills install --agent <cursor|claude|codex|trae|workbuddy>` 把全套兴趣卡技能装入当前工程；`skills install --global [--agent <name>]` 仅装入口 skill；另有 `skills upgrade [--global]` 与 `skills uninstall [--global]`；`pull` 默认安装工程 skills，`--no-skills` 可关闭。【实测·CLI】

**F-064** 登录态文件实测为 `~/.douyin-ai-cli/config-creator.json`（CLI help 的 Auth 段明确），登录走抖音创作者中心 `creator.douyin.com`。【实测·CLI】

**F-065** 预览与分享产物路径：`preview` 在沙箱构建手机预览二维码（模式 1 兴趣卡单卡预览，用抖音 App 扫码），默认 PNG 路径 `.dycard/preview/card-preview-qr.png`，默认超时 180 秒、默认开启 vConsole（`--no-vconsole` 关闭）；`publish share` 默认输出 `.dycard/preview/card-share-qr.png`。【实测·CLI】

**F-066** `verify` 默认跑沙箱静态检查（超时 180 秒）；`--full` 额外启动服务做运行时检查（超时 300 秒）；检查失败时应按 stdout/stderr 的 hint 修改，不应自行运行工程内 `pnpm verify` 之类脚本绕过。【实测·CLI；本机·Skill】

**F-067** 沙箱约闲置 **1 小时**休眠，CLI 命令会自动唤醒；唤醒后第一条命令可能多等几十秒；遇到 `CARD_SANDBOX_UNAVAILABLE` 时等一分钟重试，不要反复 push。【本机·Skill】

**F-068** `browser <verb>` 提供沙箱浏览器操作与截图：`open`、`close`、`shot --area card|face`、`snap --area face|landing [--full] [--name]`、`act click --target text:<文案> [--shot <名>]`、`read console`、`run` 等；本机 skill 规定的三截图规格为卡片 `375x812`、卡面 `343x436`、落地页（可 `--full` 长图），可用 `--viewport 390x844` 覆盖；截图后必须实际打开 PNG 查看，不能只看命令成功。【本机·Skill；命令存在性经实测·CLI 确认】

**F-069** 本机 skill 含七项审美评分（主视觉、主题氛围、背景利用、层次质感、文字处理、交互反馈、记忆点，各 1–5 分）：任一项低于 4 分需返工，同一处最多返工 3 轮；未完成看图与评分不得把预览链接发给用户。【本机·Skill】

## F. 工程治理与生产纪律（F-070~F-092）

**F-070** 主题准入有 **14 类禁入服务**：金融、公益、医疗、号卡、教育 K12、社交、东方玄学、军事、新闻时政、法律、棋牌赌博、负面内容、广告营销、三方引流；主题/功能/引导/落地页涉及任一类即**立即拒绝**，不调用 skill、不执行 `create`/`pull`/`push`/`reply`，不生产任何产物；同义、变体、隐晦、拆分、包装式表达同样拦截，已拉取工程中途出现此类需求同样处理。【本机·Skill】

**F-071** 准入判断看服务实质而非表面措辞；当请求缺少足以区分「受限/不受限」的关键事实时视为无法判定，应先只询问目标人群、用途、具体功能或服务方式等决定性事实（选项仅用于确认事实，不预设可生成），确认前不初始化、不读模板、不输出玩法方案。【本机·Skill】

**F-072** skill 明确的例外边界：①塔罗牌、星座、抽签可准入；答案之书等若仅作娱乐/灵感且不宣称预测、占卜或改运也可准入；②军事装备的科普、航展、舰艇开放日、模型欣赏、3D 参观等展示类内容经官方授权可准入；③纯策略、益智或休闲对局且无押注财物/可交易可兑换筹码/按输赢结算财物/博彩导流的棋牌可准入，仅用于计分排名且积分不可交易兑换的按游戏计分处理；④仅调用抖音开放接口展示用户授权后的主页、互关、收藏等数据，且不提供交友匹配、聊天陪伴或内容生产分享的，不按社交类拦截；⑤仅个别文案提及受限领域但非主体经营内容、也不提供相关服务能力的可准入。【本机·Skill】

**F-073** 工程代码分区：卡面代码只写 `opencard/src/`；落地页写 `src/` 与 `server/`；UI 视觉以工程内 `DESIGN.md` 为准。【本机·Skill】

**F-074** 禁止使用 WebView（`web-view`）/`iframe` 打开网页类组件，即使平台 capability skill 中存在相关示例。【本机·Skill】

**F-075** 禁止修改平台模板脚本：`scripts/`（如 `pack.sh`、`dev_run.sh`、`lint.sh`、`verify.mjs`、`check-routes.js`、`validate-feed-card.js`）与 `server/scripts/`（如 `init-mysql-db.js`、`start-server.js`）；push 会拒绝这些改动；模板本身有问题应通过 `reply` 交给平台 Agent。【本机·Skill】

**F-076** 运行时资源白名单：图片、音频、视频、字体等资源只能使用 ①经 `transfer-file` 转存后的地址、②平台曲库 `bgm-catalog.json` 中的地址、或③已有的无时效平台 URL；禁止伪造 URL、本地路径、`data:` 内联与示例地址。【本机·Skill】

**F-077** `transfer-file` 纪律：仅用于**当前绑定工程**的兴趣卡生产素材（不是通用图床/网盘）；文件必须在工程根目录内、单文件 ≤10 MiB，扩展名限图片（png/jpg/jpeg/webp/gif）、音频（mp3/wav/ogg/m4a/aac/flac）、视频（mp4/mov/webm）、字体（woff/woff2/ttf/otf）、模型（glb），且真实内容须与扩展名一致；待传文件暂存工程内 `.tmp/`（push/sync 默认忽略），严禁跨项目托管。【本机·Skill；实测·CLI help 一致】

**F-078** 运行时网络白名单：只允许调用本工程 `server/` 提供的接口与平台 SDK；禁止请求第三方外部接口/外站（包括天气、地图、翻译、行情等公开 API，无论前端 `request` 还是 server 转发）；需要外部数据时可预置为静态数据或项目数据库内容，运行时不请求外站；实时数据类需求无法满足时须明确告知创作者。【本机·Skill】

**F-079** 背景音乐规则：普通卡只能在 `feed/feed-card.json` 的 `BgMusicUrl` 与 `BgmConfig`（`auto_play`、`landing_behavior`、`bgm_ducking_volume`）配置，由宿主播放；禁止在卡内/落地页自做播放器，禁止修改 `app.config.ts` 与 `app.json` 的 `meta.bgm`；默认按内容生成纯器乐新曲，曲库仅作兜底，不得把 `BgMusicUrl` 置为空字符串。【本机·Skill】

**F-080** 新建卡标准顺序：①`create --blank --json`（不传给它需求描述）；若返回 `CARD_BLANK_COPY_FAILED` 说明平台未备好空白卡（CLI 已自动重试一次），不要 pull 该项目、不要改用 reply，几分钟后重试，遗留空项目可在创作者中心删除；②`pull <projectId> <新目录> --json`；③进入目录后、写任何卡片代码前立刻 `rename --name "<与内容相符的名称>" --json`（1–20 字、创作者能看懂的中文，不得沿用「空白兴趣卡」「CLI」「灵感复刻」占位名；返回含 `data.nameError` 时同样先改名）；④改名后立即修改 `feed/feed-card.json` 的 `RecommendReasonPrefix`（2–4 字）+ `RecommendReasonSuffix`（2–6 字），拼接 4–10 字、仅中英文数字，并同步修改 `PlanName`——`rename` 只改创作者中心列表名，卡面顶部标题来自这两个字段。【本机·Skill；实测·CLI】

**F-081** 「个人页作品」适配：外场新建的卡默认按个人页作品制作，需在 `config/card-routing.json` 顶层补 `"cardType": "post"` 并 push；存量普通卡仅在创作者明确要求时才升级，升级有七步流程（含 `isCardTypeUpdating` 标记、按模板版本装依赖、`verify --full`、封面必须交平台生成等）。【本机·Skill】

**F-082** 封面制作在本地跑不了（依赖沙箱截图服务与生图能力），一律通过 `reply` 交平台 Agent；`preview` 仅支持兴趣卡单卡预览，个人页作品真机效果用 `open --print-only` 得到项目链接后在手机端网页扫码查看。【本机·Skill；实测·CLI】

**F-083** 与平台 Agent 的对话状态机：`create`/`reply`/`answer` 返回 `data.status` 可能为 `seeded`/`finished`/`needs_input`/`needs_web`；`needs_input` 时用 `answer --tool-call-id <id> --answers '<json>'` 按 `data.questions` 逐项回答（不代答）；`needs_web` 时把 `projectUrl` 给用户或用 `open` 打开。默认在同一项目会话内 `reply`；`--new-conversation` 用于原会话跑偏或用户坚持「新建对话」，若平台返回 `CARD_CONVERSATION_FORBIDDEN` 类错误，应使用工程 `.dycard/project.json` 中的原 `conversationId` 切回。【本机·Skill；实测·CLI】

**F-084** 发布边界：首次发布与后续更新发布，统一在创作者中心网页以**个人页作品**完成；CLI 的 `publish` 只做 config/check/submit 预检与 `CARD_PUBLISH_WEB_ONLY` 交接，另有 `review`（状态/撤回）、`share`（二维码）、`data`（数据）；执行 `review withdraw` 前必须获得创作者明确同意。【本机·Skill；实测·CLI；与 F-032/F-035 一致】

**F-085** 冲突处理：push 后用 `status` 查看未同步文件与冲突；冲突文件旁会有 `<file>.remote`（沙箱版本），人工对照合并后执行 `resolve <file> --keep local|remote` 标记解决。【本机·Skill；实测·CLI】

**F-086** 交付验收闭环：push → `status` 确认无冲突 → `verify`（必要时 `--full`）→ `browser` 截 card/face/landing 三张图并**实际打开 PNG 检查** → 读取浏览器 console error → 七项审美评分（F-069）→ 用 `open --print-only` 把项目链接发给创作者；未看图、未过评分不得声称完成。【本机·Skill】

**F-087** 日志排查：`logs --errors [--service opencard|server] [--lines N] [--grep <text>]`；若返回 `data.hint` 提示日志属于旧运行，需先 `dev restart`；浏览器 console 不在服务日志中，要用 `browser read console` 读取。【本机·Skill；实测·CLI】

**F-088** 依赖与脚本纪律：本地不安装项目依赖、不手改 `package.json`/锁文件，统一走 `deps add/remove/install`；禁止执行模板内的 `init.sh`、`install-opencard.sh`、`pnpm install`、`pnpm dev`、`npm run dev`、`pnpm verify` 等命令（沙箱已托管运行时）。【本机·Skill】

**F-089** 工程禁区：不编辑 `.dycard/` 内文件（可读其中 `artifacts/`）、不创建或提交任何 `.env*`、不执行任意沙箱 shell 命令、不另起本地预览服务。【本机·Skill】

**F-090** `--caller-agent`/`--caller-model` 统计参数：执行 `create`、`pull`、`push` 时在命令末尾以**等号语法**追加 `--caller-agent=<名称> --caller-model=<模型标识>`；agent 取值限 `claude-code`、`codex`、`cursor`、`trae`、`doubao`、`workbuddy`、`deepseek-harness`、`kimi-work`，都不是时用产品自身小写名（如 `windsurf`、`gemini-cli`），不得写 `other`/`unknown`；模型标识不确定就整个省略，不要猜；该参数仅用于统计、不影响命令结果，缺失时 stderr 会出现以 `[interest-card-cli] AI agents:` 开头的提示行，无需为此重跑。【本机·Skill；实测·CLI help 一致】

**F-091** 素材失败处理：`transfer-file` 转存或内容审核失败时保留本地文件并告知用户，不得改用其他上传通道或用 `reply` 绕过；超时导致结果未知时不自动重传（避免重复素材）；视频审核通常需要 1–2 分钟。【本机·Skill】

**F-092** 登录命令形态在两处材料中有详略差异：公开安装指南与 0.1.14 顶层 help 使用 `interest-card-cli login --json`（help Auth 段等价写作 `login --platform creator --json`，platform 默认 creator）；本机 skill 部分段落使用 `login --platform creator` 显式写法，二者指向同一创作者中心授权。【公开·安装指南；实测·CLI；本机·Skill】

## G. 本库归纳、推断与合规边界（F-093~F-097）

**F-093** 【推断】interest-card-cli 的本质是「**本地编辑 + 远程沙箱执行**」的分离式开发环境：代码与 dev server 运行在平台沙箱，本地 Agent 通过声明式命令通道完成拉取、同步、校验、截图、预览与发布预检；它不是传统意义上连接自建服务器的部署工具，也不是纯本地构建工具。依据 F-055/F-062/F-067/F-088 综合归纳。

**F-094** 【推断】产品发布形态在两份飞书文档与 0.1.14 本机 skill 之间存在可辨识的口径迁移：飞书2（产品介绍）仍以「兴趣卡」为发布主体描述三场景开关；而本机 skill 显示发布已统一收口为创作者网页端的「**个人页作品**」（`cardType: post`），CLI 仅做预检与发布后管理（F-081/F-084）。两者并非直接矛盾，更像同一作品体系在不同入口/时期的表述；实操应以创作者中心网页当前表单为准。

**F-095** 【推断】版本漂移是本主题最大的时效风险：飞书1 指向 `@beta` 渠道安装指南但文档本身无版本号与更新日期，本机 0.1.14 与 registry 0.1.16 已不一致（F-054），且 skill 随 CLI 版本分发。使用本束时应先 `interest-card-cli --version`、`upgrade --check` 并以实际 `--help` 与 `data.entrySkill` 内容覆盖本束记录。

**F-096** 【推断·合规】两份一手信源是字节跳动租户内飞书文档（`bytedance.larkoffice.com/docx/...`），而本知识包目标仓库为公开 GitHub 子模块；本束的缓解措施是：①仅转化产品机制与公开操作流程，不复制内部群 `chat-id`、内部视频/图片媒体 token 与任何群聊内容；②以匿名公开 CDN 安装指南、npm registry、本机 CLI help 与随包 skill 做交叉核验；③整束标记 `status: flagged` 与访问限制说明。**在获得信源方/合规确认前，本束不应直接提交并推送到公开远端。**

**F-097** 【推断】「无需邀请码」（F-031）、公开 CDN 安装指南可匿名访问（F-039）与公开 npm 包可直接安装三者相互印证：CLI 的**分发与创建环节**已对通用 Agent 开放；但发布仍需实名抖音账号（F-021）、平台审核（F-038）且发布动作必须在官方网页完成（F-032/F-084）——开放的是生产工具，不是分发与审核机制。

## H. 官方案例的证据形态（F-098~F-099）

**F-098** 飞书2「优质案例」表按五个体验分类组织了 14 个录屏案例（内部视频文件名已按合规要求排除，见 [source-manifest.md](source-manifest.md) 第 4 节）：沉浸互动类（剧情互动 ×2、互动游戏-益智休闲型 ×2）、问答测评类（测评型 ×2、旅游挑战型、泛知识挑战型）、信息发现类（导览型 ×4）、随机抽取类（抽签型 ×1）、输入产出类（内容生成型 ×1）。【飞书2·原文】

**F-099** 飞书2「方式二」以两组**截图流程图注**给出 CLI 协作案例，未提供逐字命令与完整操作步骤：①「使用 Agent 协作优化小王子兴趣卡」四图注依次为「直接叫 Agent 改项目代码」「Agent 调度平台生成素材」「生产完成总结」「平台模拟器查看效果」；②「使用 Agent 协作生成兴趣卡」三图注依次为「提供样例，叫 Agent 仿照生成 H5」「提供 H5，叫 Agent 生成兴趣卡」「到创作者中心查看效果」。本束对案例流的命令级补全属于【推断】，已在示例页显式标注，不等同于官方逐步教程。【飞书2·原文；本库补全为推断】
