---
type: reference
title: "事实索引：抖音开放 CLI 与抖音百宝箱（F-001~F-092）"
description: "按连续 F 编号区分页面事实、作者观点与仓库实测记录——共 92 条，四个可访问来源"
tags: [facts, provenance, douyin-open-cli, huashu-douyin-kit, wechat, single-source]
status: draft
stale_after: 2027-01-31
generated:
  by: seven-concepts-cmd+wechat-public-okf
  at: "2026-12-27T12:00:00+08:00"
sources:
  - id: src-001
    resource: https://mp.weixin.qq.com/s/eByWcStSfl7nBtIsETAAKA
    title: "元盛达AI：抖音官方开放CLI！豆包+剪映全打通了（图片消息）"
  - id: src-002
    resource: https://mp.weixin.qq.com/s/SYyGSRwaLS8NaNKRSljEyQ
    title: "花叔：抖音Cli发布！疯狂实测后，我给你做了个开源skill！"
  - id: src-003
    resource: https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md
    title: "抖音开放 CLI 安装指南（官方 CDN 文档）"
  - id: src-004
    resource: https://github.com/alchaincyf/huashu-douyin-kit
    title: "alchaincyf/huashu-douyin-kit（抖音百宝箱，MIT）"
---

# 事实索引：抖音开放 CLI 与抖音百宝箱

以下条目只记录来源页面可见信息或作者表达，编写者解读另见 [知识地图](../knowledge-map.md)；每条的 `source_id` 均指向[信源清单](source-manifest.md)。类型：`page_fact` 页面/仓库可见信息；`author_claim` 作者观点或自述实测（单源，未经独立复现）。

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 文章标题《抖音官方开放CLI！豆包+剪映全打通了》，账号「元盛达AI」，发布 2026-12-05 10:55；页面为图片消息（item_show_type 8），含 6 张图与 2516 字符文字描述，标签 #抖音CLI #豆包 #剪映 #AI工具 #自媒体运营 | page_fact | src-001 | 页面元数据 / og:description | observed |
| F-002 | 文字描述称抖音开放平台刚上线官方 CLI，同步放出 AI 分身 CLI 和兴趣卡 CLI | author_claim | src-001 | 正文第1段 | single-source |
| F-003 | CLI 被定位为「抖音给 AI 开的合规入口」，以后在豆包、WorkBuddy 里说句话，AI 就能直接帮你操作抖音 | author_claim | src-001 | 正文第2段 | single-source |
| F-004 | 豆包电脑端已接通剪映官方插件，豆包+剪映+抖音三件套打通 | author_claim | src-001 | 正文第2段 | single-source/flagged（companion 长文未采集） |
| F-005 | 能力1「拆爆款文稿」：丢视频 ID，可取出（原文「扒出来」）口播逐字稿、画面描述、关键帧截图；称有博主测 47 分钟视频直出 3.8 万字 | author_claim | src-001 | 能力清单第1项 | single-source（与 F-018/F-077 对照见 E-2） |
| F-006 | 能力2「搜近 7 天热榜」：按关键词搜近 7 天高赞视频，按赞从高到低排，很多结果直接带文稿 | author_claim | src-001 | 能力清单第2项 | single-source |
| F-007 | 能力3「翻几千条评论」：公开视频评论原文和点赞数可一页页拉下，看观众最关心什么，还能辅助回评 | author_claim | src-001 | 能力清单第3项 | single-source |
| F-008 | 能力4「读近 30 天记录」：自己看过、赞过、收藏过的视频记录可拉出复盘 | author_claim | src-001 | 能力清单第4项 | single-source |
| F-009 | 能力5「先预演再投稿」：上传视频、填标题话题、选封面可交给 AI，先本地预演核对，确认后才真发 | author_claim | src-001 | 能力清单第5项 | single-source |
| F-010 | 能力6「AI 分身托管」：配好分身人设，帮着盯评论区和私信里的常见提问 | author_claim | src-001 | 能力清单第6项 | single-source |
| F-011 | 提出豆包+剪映+抖音 CLI 四步配合流程：①CLI 搜近 7 天高赞、扒文稿与评论区高频问题 → ②豆包改写成原创口播稿和分镜 → ③豆包电脑端调剪映插件去气口/加字幕配乐出初稿，人进剪映微调导出 → ④成片丢回 CLI 预演核对标题封面，确认后发布 | author_claim | src-001 | 配合流程段 | single-source |
| F-012 | 建议中间剪片仍由人进剪映过一眼节奏；前后找选题、扒文案、填发布信息省掉大半功夫 | author_claim | src-001 | 配合流程段 | single-source |
| F-013 | 实测边界1：目前只支持个人号，企业号暂不支持 | author_claim | src-001 | 3 条实测边界 | single-source |
| F-014 | 实测边界2：抖音扫码授权一次管 1 天，过期重扫；边界3：没有自动点赞、刷粉接口，称其为合规提效工具 | author_claim | src-001 | 3 条实测边界 | single-source（与 F-074 一致） |
| F-015 | 文中以超链接指向同作者长文《豆包+剪映+抖音CLI全打通！一个人怎么用AI跑通短视频全流程》（mp.weixin.qq.com，带 __biz/mid/idx/sn 参数） | page_fact | src-001 | 正文末尾链接 | observed；该长文访问被环境验证拦截（见 source-manifest） |
| F-016 | 文章标题《抖音Cli发布！疯狂实测后，我给你做了个开源skill！》，账号/作者「花叔」，发布 2026-12-04 14:45，页面含 20 张图片 | page_fact | src-002 | 页面元数据 | observed |
| F-017 | 抖音开放官方 CLI，装上后 AI 助手（Claude Code、Codex、workbuddy 等）能直接操作抖音账号 | author_claim | src-002 | 正文第2段 | single-source |
| F-018 | 给一个视频 ID 可拉回整条视频文稿（称约八成视频有文稿）；实测 47 分钟 Claude Code 教程，拿回的不只是字幕，还有画面描述与 27 张画面截图链接 | author_claim | src-002 | 能力1 | single-source（作者自述实测） |
| F-019 | 可翻任何公开视频的评论；影视飓风「飓风相机2.0」4576 条评论可逐页翻，每条有原文和点赞数 | author_claim | src-002 | 能力2 | single-source |
| F-020 | 按关键词搜视频，可限最近 1/7/180 天，按点赞排序，大部分结果直接带文稿 | author_claim | src-002 | 能力3 | single-source |
| F-021 | 可读自己最近约 30 天观看历史，含几点几分几秒看、点赞、收藏；作者拉到 237 条 | author_claim | src-002 | 能力4 | single-source（与 F-075 一致） |
| F-022 | 上传视频、封面、标题话题、可见范围都有对应命令；作者让 AI 做到投稿前最后一步并用预演模式跑，没有真发 | author_claim | src-002 | 能力5 | single-source |
| F-023 | AI 分身可用本人设和声音在评论、私信里跟粉丝聊天；CLI 有建分身、改人设、录音色、开关场景命令；作者试了建分身、改人设、开场景 | author_claim | src-002 | 能力6 | single-source |
| F-024 | 文章给出安装提示词模板，含公开安装指南地址 lf-aihub.douyinpic.com/.../douyin-open-cli-installation-guide.md，称装好后 AI 给二维码扫码登录 | page_fact | src-002 | 安装段 | observed（与 F-049 一致） |
| F-025 | CLI 没有推荐流，读不到此刻推荐；没有点赞、关注、收藏命令；但能读看过什么、能搜、能读文稿 | author_claim | src-002 | 问答「能不能帮你刷抖音」 | single-source |
| F-026 | 搜「擦边」返回平台审核后的普通搜索结果（吐槽/普法/辟谣/跳舞），CLI 无绕过审核能力 | author_claim | src-002 | 问答「能不能帮你找擦边视频」 | single-source（与 F-083 一致） |
| F-027 | 让 AI 回最近 20 条评论时发现 3 条本人早已回过；因此 skill 加规矩：代回前先查是否回过，涉版权、钱、合作、隐私不代回 | author_claim | src-002 | 问答「能不能替你跟粉丝互动」 | single-source（与 F-081 一致） |
| F-028 | 当时 CLI 没有读/发私信命令；作者在创作者中心网页看最近 5 条私信：1 条群消息、2 条网页显示不了的新类型、2 条抖音社群运营（1 条聊合作），无一适合交 AI 回 | author_claim | src-002 | 问答「私信」 | single-source |
| F-029 | 分身有评论、私信、群聊、Format 聊天四个场景；开通后该场景新消息由分身自动回直到关闭；开评论场景 10 分钟后，之前 20 条评论一条未补回 | author_claim | src-002 | 问答「让分身一直在线」 | single-source（与 F-081 一致） |
| F-030 | 作者自 10 月初起用 huashu-chrome 操作创作者中心网页发视频；网页流程折腾（封面上传框多个、话题须逐个下拉点选变蓝） | author_claim | src-002 | 问答「能不能替你发抖音」 | single-source |
| F-031 | 分身不会主动出去，只在开通场景被动回应；《抖音CLI开放接口使用说明》不允许批量营销与骚扰、刷量刷评并有频率限制；其 skill 写死不做批量评论 | author_claim | src-002 | 问答「能不能自动刷别人视频/评论」 | single-source（与 F-065/F-068 一致） |
| F-032 | 2026 年 10 月 B 站评论区出现「大肥鱼」：有人用开源 DeepSeek Harness + 读 B 站插件养 AI 鱼每天刷视频并留言，据报道 B 站对这批账号限流 | author_claim | src-002 | 同段 | single-source/flagged（未独立核验） |
| F-033 | 作者开源 skill 名为「抖音百宝箱」（huashu-douyin-kit），称共 8 个玩法，开源地址 https://github.com/alchaincyf/huashu-douyin-kit | page_fact | src-002 | 第三部分 / 开源地址 | observed（与 F-059 一致） |
| F-034 | 照妖镜：读近 30 天观看记录 + 点赞/收藏/关注列表，算几点刷最多、看了从不点赞、关注却从没刷到，出分享卡；作者结果收藏夹 43 条里 41 条 AI 相关，近 30 天 237 条里 84 条，关注 83 人里 57 人 30 天没刷到；凌晨标签因同一晚连刷而夸张 | author_claim | src-002 | 玩法1 | single-source（作者个人数据） |
| F-035 | 拆爆款：拉数据、文稿（有的话）、高赞评论，按卖什么/观众怎么互动/开头结构/评论区说什么/能借鉴什么拆；47 分钟教程收藏=点赞 81%；抽 100 条评论高赞前 30 中 13 条聊封号、13 条比模型 | author_claim | src-002 | 玩法2 | single-source |
| F-036 | 对标账号：丢主页分享口令分析起量；作者拉宏最近 91 条作品，徒步系列 20 条点赞中位数 31.6 万，其他 71 条 11.7 万，差 2.7 倍；点赞前 10 有 3 条「挑战+目标+能成功吗」；CLI 拿不到别人作品列表，需能操作登录浏览器的 AI 才有更完整数据 | author_claim | src-002 | 玩法3 | single-source |
| F-037 | 关键词热点：搜 Claude、AI编程、skill、AI智能体，28 秒拉回 63 条视频 | author_claim | src-002 | 玩法4 | single-source |
| F-038 | 今日抖音：从观看记录挑兴趣词，搜最近一天点赞最高视频，10 条原本要刷 35.9 分钟，有文稿的读完给速览；当天新发多无文稿，只能按标题判断 | author_claim | src-002 | 玩法5 | single-source |
| F-039 | 作品复盘：算收藏/评论/分享占点赞比例，分资料型/讨论型/转发型/情绪型，表格可丢 Excel；GitHub 星标破 10 万那条收藏=点赞 69%，言出法随那条收藏 6% 但评论最多 | author_claim | src-002 | 玩法6 | single-source |
| F-040 | 发布助手做到投稿前一步停下，看过标题/封面/可见范围说「发」才真发 | author_claim | src-002 | 玩法7/8 | single-source |
| F-041 | WorkBuddy 实测：电脑已装 CLI 并扫码、仓库克隆进技能目录，新任务发「拆解一下这条抖音」+链接，2 分 36 秒出结果并画结构图 | author_claim | src-002 | 第四部分 | single-source |
| F-042 | 问「看看AI编程最近一周抖音上什么火」，分两轮搜 11 个词、151 条视频，给结论并指出「资讯号扎堆搬运，观众根本不关心」的伪热点 | author_claim | src-002 | 第四部分 | single-source |
| F-043 | agent 发现热点脚本把文稿截到 1500 字，自己把这条记进 skill 经验文件；作者称 skill 设计为踩到新坑就写回去 | author_claim | src-002 | 第四部分末 | single-source（与 F-083/F-069 一致） |
| F-044 | 文末三点：CLI 拿不到播放量和完播率；上传有 120 秒超时，网慢先压小视频；扫一次码给全部权限，不用了在抖音「设置—授权管理」撤销 | author_claim | src-002 | 文末 | single-source（与 F-053/F-064/F-079 一致） |
| F-045 | 作者判断：抖音开放平台以前的接口主要给企业和开发者（申请、审核），个人只能做小程序/小游戏；这次普通用户扫码即可用 | author_claim | src-002 | 第五部分 | single-source（作者判断） |
| F-046 | 作者判断：抖音开放了观看历史/点赞/收藏给用户，把拆视频/看评论/发作品交给 AI；但推荐流、点赞、关注、私信直接命令未开，并有频率限制；边界是欢迎 AI 帮你创作，但别拿 AI 作弊或纯自动化 | author_claim | src-002 | 第五部分 | single-source（作者判断） |
| F-047 | 作者观察：CLI 请求地址里观看历史、评论等接口路径带「doubao」；猜测这些能力最早为字节豆包准备，现在开放给所有 AI 助手 | author_claim | src-002 | 第五部分 | single-source（与 F-087 一致，同一作者） |
| F-048 | 作者感慨「今天是抖音，接下来应该会有更多App这么做。那个微什么的，说你呢」 | author_claim | src-002 | 文末 | single-source（作者观点） |
| F-049 | 官方安装指南位于 lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md；支持 macOS、Linux、Windows 的 Intel/AMD 及 ARM64；自动选择版本并安装配套 Skill | page_fact | src-003 | 开篇 | observed |
| F-050 | macOS/Linux 默认安装 CLI 到 ~/.local/bin/douyin-open-cli、Skill 到 ~/.agents/skills/douyin-open-cli/；可用 --bin-dir 与 --skills-dir 自定义 | page_fact | src-003 | macOS/Linux 安装 | observed |
| F-051 | Windows 默认安装 CLI 到 %LOCALAPPDATA%\douyin-open-cli\bin\douyin-open-cli.exe、Skill 到 %USERPROFILE%\.agents\skills\douyin-open-cli/；无需管理员权限或 Node.js；-AddToPath 仅追加用户级 PATH | page_fact | src-003 | Windows 安装 | observed |
| F-052 | 渠道安装参数支持 aihsx（小红书创作者）、kaka（兴趣卡官号）、zhendi（兴趣卡小程序）、kpznx（开放平台站内信）、syhcb（商业化传播）；可用 DOUYIN_OPEN_CLI_CONFIG_DIR 指定绝对配置目录 | page_fact | src-003 | 投放渠道安装入口 | observed |
| F-053 | 登录命令 douyin-open-cli auth login；支持非阻塞流程 auth login --begin 展示 qr_image_path、用户确认后 --complete，返回 pending 时按 retry_after_seconds 等待；登录会申请本版本的全部默认权限 | page_fact | src-003 | 扫码登录 | observed |
| F-054 | 写入操作需要用户确认并传入 --yes；可先用 --dry-run 预览 | page_fact | src-003 | 查看命令 | observed |
| F-055 | 普通命令每 24 小时通过 open.douyin.com 版本接口检测一次更新；macOS/Linux 发现新版后从发行 CDN 下载校验并更新二进制与 Skill，再用新版执行原命令；Windows 暂不支持自升级；help、版本查询、self update --check 不触发自动安装；DOUYIN_OPEN_CLI_NO_UPDATE_CHECK 不再关闭检测 | page_fact | src-003 | 更新 | observed |
| F-056 | 指南的 Windows 手动 ZIP 安装流程在请求版本接口 open.douyin.com/api/douyin/v1/cli/version/ 时携带 x-tt-env: ppe_20261123212427 与 x-use-ppe: 1 两个请求头，并下载版本化 zip 与 SHA256SUMS 校验 | page_fact | src-003 | Windows ZIP 手动安装 | observed |
| F-057 | 渠道值说明：PC 设备 SDK 使用 channel；OpenAPI 和 Passport 账号请求每次读取安装渠道并同时填入 app_channel 和 channel，缺失或非法时两项均为 cli；MCS 埋点使用 app_channel | page_fact | src-003 | 投放渠道说明 | observed |
| F-058 | 指南提示 PowerShell 复杂 JSON 优先放无 BOM 的 UTF-8 文件再用 --data '@C:\path\request.json' 传入，不要照搬 Bash 的 \ 换行语法 | page_fact | src-003 | 文末 | observed |
| F-059 | GitHub 仓库 alchaincyf/huashu-douyin-kit 存在，MIT 许可，default branch main；2026-12-27 API 时点 180 stars，pushed_at 2026-12-08；描述为「抖音百宝箱：基于抖音开放CLI的Agent Skill。照妖镜、拆爆款、对标账号、热点、复盘、发布、AI分身。」 | page_fact | src-004 | GitHub API / README | observed（动态数字带时点） |
| F-060 | README v1.1.0（2026-12-05 更新）称抖音一夜之间收回 CLI 大部分能力：搜索、评论、观看历史、发视频、AI分身都没了，video text 只能查自己的视频；现在 CLI 只剩「自己的作品、自己作品的文稿、收藏夹」 | author_claim | src-004 | README 顶部更新块 | 作者实测结论（与 F-070~F-072 互证） |
| F-061 | README 称 v1.1.0 加了两层补位：网页补位（在已登录抖音网页里取作品数据、高赞评论、搜索结果、主页作品和下载地址，需要 AI 助手有浏览器能力）；视频理解（下载视频后交豆包 Seed 2.1 lite，需自备火山方舟 key） | author_claim | src-004 | README 更新块 | 作者说明 |
| F-062 | README 玩法现状表：拆爆款/下载/关键词热点/对标账号/今日抖音为「网页补位+视频理解」；作品复盘为 CLI；照妖镜 ⏸ 观看历史读不到；发布助手 ⚠️ 只剩网页；分身 ⏸ 接口下线 | page_fact | src-004 | README 玩法表 | observed |
| F-063 | README 安装 5 步：让 AI 装 CLI 并扫码；仓库放进 skill 目录；网页补位需能操作已登录抖音的浏览器；视频理解需火山方舟 API Key、Seed 2.1 lite 与 ffmpeg；照妖镜出卡需 playwright 与 chromium | page_fact | src-004 | README 安装 | observed |
| F-064 | README 隐私与授权说明：扫码一次性授予当前版本全部默认权限，可在抖音设置—授权管理撤销；视频理解会把视频发给火山方舟按量计费；照妖镜原始数据只存本机，但 AI 解读时数据会经过模型服务；所有写操作先给用户看具体内容再执行，发布默认停在最后一步 | page_fact | src-004 | README 你需要知道的 | observed |
| F-065 | README 合规声明：遵守《抖音CLI开放接口使用说明》，不批量营销、不刷量刷评、不冒充他人；AI 生成内容发到抖音要标识；本项目与抖音没有合作关系 | page_fact | src-004 | README 你需要知道的 | observed |
| F-066 | SKILL.md 定义三层能力：CLI douyin-open-cli（自己的作品列表和四项互动、自己作品文稿、收藏夹；需扫码登录）；网页补位 scripts/web/douyin_web.js（任意作品详情和下载地址、高赞评论、关键词搜索、别人主页作品；需已登录 www.douyin.com 页面可执行 JS 的浏览器工具）；视频理解 understand.py（别人视频逐字口播稿、前3秒画面、剪辑节奏、配乐；需火山方舟 key + Seed 2.1 lite） | page_fact | src-004 | SKILL.md 三层能力 | observed |
| F-067 | SKILL.md 列 9 个模式：拆解、下载、热点、对标账号、作品复盘、今日抖音为可用；照妖镜暂停；发布助手只剩网页；分身接口下线 | page_fact | src-004 | SKILL.md 模式表 | observed |
| F-068 | SKILL.md 硬规矩：写操作一律先给用户看具体内容再执行，--yes 是执行开关不是用户确认；发布默认停在投稿前一步；写请求超时或返回 WRITE_OUTCOME_UNKNOWN 先查实际状态不自动重试；照妖镜/收藏夹隐私数据只放本机不上传；下载只为分析不批量；网页补位请求间隔 1.3 秒、一次会话搜 3–5 个词、撞验证码或限流就停；只给事实层算数；AI 生成内容要标识；不做批量或自动评论别人作品；代回评论前先看是否已回过，涉版权/钱/合作/个人隐私不代回 | page_fact | src-004 | SKILL.md 硬规矩 | observed |
| F-069 | SKILL.md 收尾要求经验回流：每次跑完问三件事并写入 experience/经验.md（接口是否与经验文件不一致则改旧结论；新坑能改脚本就改脚本；用户明确偏好单独记）；同一现象两次以上或用户说「以后都这样」才升级进 SKILL.md | page_fact | src-004 | SKILL.md 收尾 | observed |
| F-070 | experience/经验.md 记录 2026-12-05 能力回收时间线：12-04 晚 0.0.39 全部能用 → 12-05 凌晨 0.0.39 回评论报 28001056 该能力API已下线 → 升 1.0.10 删 comment create/reply、video upload/publish、search → 约 02:30 自动升 1.0.11 又删 history、user likes/following/profile、comment list、video get | page_fact | src-004 | experience/经验.md 2026-12-05 节 | observed（作者本机实测） |
| F-071 | experience 记录 1.0.11 还能用 video list（自己的作品，带四项互动）、video text/parse（只能查自己的视频，别人的报 28001007 只能查自己的视频）、user favorites | page_fact | src-004 | experience/经验.md 2026-12-05 节 | observed（作者本机实测） |
| F-072 | experience 记录「命令在≠能用」：avatar profile get、avatar biz list、avatar voice query、high-code-avatar get 命令都在但全部返回 28001056；判断能力要实际调一次 | page_fact | src-004 | experience/经验.md 2026-12-05 节 | observed（作者本机实测） |
| F-073 | experience 记录 auth status 显示 credential_status expired / logged_in false 时 video list 照样成功（业务命令自动续期）；不要只凭 status 让用户重扫 | page_fact | src-004 | experience/经验.md 2026-12-05 节 | observed（单次观察） |
| F-074 | experience 记录登录两层：access token 约 6 小时到期，到期后业务命令自动续期；但抖音开放平台 12-03 文章写明一次扫码登录有效期 1 天，满一天要重新扫码 | page_fact | src-004 | experience/经验.md 登录条 | observed（与 F-014 一致） |
| F-075 | experience 记录 0.0.39 扫一次码拿 23 个 scope；观看历史约 30 天（实测 237 条，11-04 到 12-04）；Total 恒为 0 靠 HasMore 翻页；观看时间在 ItemDateMap（毫秒）；点赞时间毫秒、收藏微秒、关注秒 | page_fact | src-004 | experience/经验.md 接口事实 | observed（作者本机实测） |
| F-076 | experience 记录作品列表接口只给 53 个 ID/44 条详情，而主页显示 126 个作品；但 44 条赞占主页获赞总数 96%；作品互动只有点赞/评论/分享/收藏，没有播放、完播、涨粉 | page_fact | src-004 | experience/经验.md 接口事实 | observed（单次观察） |
| F-077 | experience 记录 video text 返回 high_quality_text = 字幕+画面描述；47 分钟视频拿到 38,586 字符，其中 27 条画面截图链接占 15,600，正文约 2.3 万字符；对外说字数应先去掉链接 | page_fact | src-004 | experience/经验.md 接口事实 | observed（作者本机实测） |
| F-078 | experience 记录文稿并非每条都有：抽 73 条搜索结果 57 条有（约八成），自己最近 7 条视频 4 条有；没有时 video text 报 err_no=28001007 item_id not available | page_fact | src-004 | experience/经验.md 坑 | observed（作者本机实测） |
| F-079 | experience 记录上传超时写死 120 秒且无参数可改；上行约 180KB/s 时 40MB 视频失败、2MB 成功 | page_fact | src-004 | experience/经验.md 坑 | observed（与 F-044 一致） |
| F-080 | experience 记录分身：首次 avatar create 返回 40005 要求先同意《AI分身生成服务协议》；同意后 create 两步 err_no=0 但 CLI 报 WRITE_OUTCOME_UNKNOWN，用 high-code-avatar get 的 Exists=true 确认已建；自动人设约 3 分钟后可读；avatar profile update 返回 WRITE_OUTCOME_UNKNOWN，立刻读回仍是旧人设，约十几分钟后新人设上线（应是审核延迟），不要立刻重发 | page_fact | src-004 | experience/经验.md 接口事实 | observed（作者本机实测） |
| F-081 | experience 记录分身「评论」场景开通 10 分钟后，开通前 20 条旧评论一条未被回复（场景只管新消息）；代回评论前必查已有回复，最近 20 条里 3 条本人早已回过（comment reply-list 可见） | page_fact | src-004 | experience/经验.md 坑 | observed（与 F-027/F-029 一致） |
| F-082 | experience 记录搜索偶发 REQUEST_TIMEOUT（只读请求重试一次即可）；search video 偶发「PC device identity unavailable: DID and IID are required」（单独重试恢复，不是登录失效）；v.douyin.com 短链 HEAD 不跟跳转，读 Location 里的 /video/<id> 即可 | page_fact | src-004 | experience/经验.md 接口事实 | observed |
| F-083 | experience 记录最近一天发布的视频多数还没有文稿（10 条里 2 条有）；搜敏感词「擦边」返回平台审核后的普通结果；按赞排序只在第一页成立；hot.py 输出的 transcript 固定截断 1500 字符（脚本行为，不是接口上限） | page_fact | src-004 | experience/经验.md 坑 | observed |
| F-084 | experience 记录网页补位（scripts/web/douyin_web.js）在已登录 www.douyin.com 页面里同源 XHR 自动被签名，detail/comments/search/posts 四个函数都跑通；detail 的 play_url 选不含 media-video- 的合流档，带 Referer https://www.douyin.com/ 用 curl 下载得到带音轨 mp4；搜索的 publish_time 参数不生效需本地过滤；约 6 次搜索后限流 search_nil_type: service_empty，一次会话搜 3–5 个词 | page_fact | src-004 | experience/经验.md 补位实测 | observed（作者本机实测） |
| F-085 | experience 记录视频理解用 doubao-seed-2-1-lite-260915 走方舟 chat/completions，video_url 传 base64 mp4（fps 1）一次看画面和听声音；input_audio 传 mp3 做逐字转写；25 秒视频转写 7 秒、拆解 43 秒约 1.3 万 token | page_fact | src-004 | experience/经验.md 补位实测 | observed（作者本机实测） |
| F-086 | experience 记录 CLI 删除评论命令后，在 creator.douyin.com 页面用同源 XHR POST /aweme/janus/creator/comment/aweme/v1/web/comment/multi_publish/ 可回自己作品评论，返回 comments[0].comment.cid 即成功；一晚代回几十条未遇验证码；创作者中心评论列表比真实评论晚（12-05 凌晨停在 01:18，但按评论 id 直接回复照样成功） | page_fact | src-004 | experience/经验.md 补位实测 | observed（作者本机实测） |
| F-087 | experience 记录接口请求路径里带 doubao（如 /dy_open_api/v1/doubao/video/view_list/、/v1/doubao/comment/comment_list/） | page_fact | src-004 | experience/经验.md 坑 | observed（与 F-047 一致） |
| F-088 | experience 记录统计口径坑：照妖镜时间要按观看时所在地时区算，不能用电脑当前时区；凌晨观看常集中一两个晚上（11 条里 8 条同一晚）；收藏夹/点赞/关注接口拉的是全部，不是近 30 天 | page_fact | src-004 | experience/经验.md 坑 | observed |
| F-089 | experience 记录 CLI 0.0.39 命令清单没有推荐流、点赞/关注/收藏、读/发私信、下载视频、按 sec_uid 或主页链接查人、列别人作品；search users --keyword <sec_uid> 报 28001007 invalid keyword；search users 的 uid 与作品上的 OpenUserId 是两套 ID，按昵称找人会撞同名（「花叔」搜出 3 个账号） | page_fact | src-004 | experience/经验.md 坑 | observed（与 F-025/F-028/F-036 一致） |
| F-090 | experience 记录分身没有「回某一条评论」的命令，分身回复只走场景运行时，comment reply 是以本人账号回；avatar biz activate --biz-id comment --yes 第一次返回 HTTP 502（upstream failed），biz list 回读为空说明没开成，再发一次成功（Active: true，BizIdList=["comment"]） | page_fact | src-004 | experience/经验.md 坑 | observed（作者本机实测） |
| F-091 | 仓库文件树（2026-12-27 API）：含 SKILL.md、experience/经验.md、references/ 13 份（能做与不能做、安装与登录、拆解、热点、对标账号、复盘、今日抖音、照妖镜、发布、分身、网页补位、视频理解、about-author）、scripts/ 13 个（account/breakdown/collect/digest/download/hot/mirror_stats/publish_prep/render_card/understand/works.py 与 web/douyin_web.js） | page_fact | src-004 | GitHub API tree | observed |
| F-092 | README 说明：照妖镜出卡需 pip install playwright && playwright install chromium，其他脚本只用 Python 标准库；download.py/understand.py 需 curl 和 ffmpeg；CLI 会自动升级，能力随时可能再变，以 experience/经验.md 的最新实测为准 | page_fact | src-004 | README 你需要知道的 / SKILL.md | observed |
