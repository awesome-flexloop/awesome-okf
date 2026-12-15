---
type: reference
title: 信源台账、编号事实（F-001–F-076）与编者推断（T-001–T-008）
description: 本束 S1–S14 信源台账、F-001–F-076 编号事实（页面事实 / 作者主张 / 外部核验事实三类，逐条给定位与状态）、T-001–T-008 编者推断（逐条注明推导依据的 F 编号）、公开性预检、单源声明与放弃核验清单
tags: [meoo, miaowu, wechat-miniprogram, launch, filing, case-study, source-ledger, single-source, inference]
generated:
  by: seven-concepts-cmd
  at: "2026-12-15T00:00:00+08:00"
status: stable
stale_after: "2027-05-23"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/B64siCZ4bRlxveX-bEVe7A
    title: 零基础用 Meoo 做小程序：一位民警的踩坑实录（微信公众号「秒悟Meoo」，2026-11-23）
  - id: S2
    resource: https://docs.meoo.com/features/wechat-miniprogram
    title: 秒悟 Meoo 官方文档 · 小程序搭建与部署
  - id: S3
    resource: https://docs.meoo.com/features/cloud-services
    title: 秒悟 Meoo 官方文档 · 云服务能力
  - id: S4
    resource: https://docs.meoo.com/faq
    title: 秒悟 Meoo 官方文档 · 常见问题 FAQ
  - id: S5
    resource: https://www.aliyun.com/product/meoo
    title: 阿里云产品页 · 秒悟 Meoo
  - id: S6
    resource: https://m.toutiao.com/group/7663700573287383602/
    title: 上观新闻《阿里发布秒悟团队版，打造企业级 AI 应用创作平台》（头条转载）
  - id: S7
    resource: https://m.toutiao.com/group/7629163161866551843/
    title: 极目新闻《最快 1 分钟自动生成网站，阿里 ATH 发布 AI 开发工具 Meoo》（头条转载）
  - id: S8
    resource: https://developers.weixin.qq.com/miniprogram/product/record/record_guidelines.html
    title: 微信开放文档 · 小程序备案操作指引
  - id: S9
    resource: https://developers.weixin.qq.com/miniprogram/product/record/company_representative.html
    title: 微信开放文档 · 小程序备案常见问答
  - id: S10
    resource: https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/share.html
    title: 微信开放文档 · 转发（分享）指南
  - id: S11
    resource: https://developers.weixin.qq.com/miniprogram/dev/reference/api/Page.html
    title: 微信开放文档 · Page 参考（onShareAppMessage / onShareTimeline）
  - id: S12
    resource: https://developers.weixin.qq.com/miniprogram/dev/platform-capabilities/extended/translator.html
    title: 微信开放文档 · 微信同声传译插件（textToSpeech）
  - id: S13
    resource: https://www.miit.gov.cn/jgsj/xgj/wjfb/art/2023/art_dd783a581c9644a4aee10afa582811db.html
    title: 工业和信息化部关于开展移动互联网应用程序备案工作的通知
  - id: S14
    resource: https://news.qq.com/rain/a/20230809A097Z000
    title: 腾讯新闻转述《微信公众平台：9 月 1 日起，微信小程序须完成备案后才可上架》
---

# 信源台账、编号事实与编者推断

本文件回答三个问题：**这条内容从哪来？它是页面事实、作者主张，还是外部核验事实？** 编者的解释一律不进事实表，另立 `T-xxx`。

- `page_fact`：打开 `S1` 页面即可核对的文本与结构事实（标题、账号、时间、段落顺序）。
- `author_claim`：`S1` 作者（发布方即平台方）的判断、因果表述、操作叙述与价值判断。
- `external_fact`：`S2`–`S14` 中可独立核对的事实（官方文档、部委文件、媒体转述）。
- `T-xxx`：`editorial_inference`（编者推断），逐条给 `derived_from`，读者可自行判断可靠性。

## 1. 信源台账（Source Manifest）

| source_id | 资源 | 标题 | 归属 | 日期 | 用途 | 独立性 |
|---|---|---|---|---|---|---|
| `S1` | `https://mp.weixin.qq.com/s/B64siCZ4bRlxveX-bEVe7A` | 零基础用 Meoo 做小程序：一位民警的踩坑实录 | 微信公众号「秒悟Meoo」（`user_name: gh_56db2b150d94`） | 2026-11-23 16:25:29 +08:00 | 案例事实主源（三阶段 / 六个编号小节 / 上线后三类故障） | 单一信源；发布方即平台方，存在利益相关性 |
| `S2` | `https://docs.meoo.com/features/wechat-miniprogram` | 小程序搭建与部署 | 秒悟 Meoo 官方文档 | 页面未标日期，2026-12-15 抓取 | 平台侧流程、三方权责、预览类型、备案检查、审核不可保证 | 厂商官方口径（非独立第三方） |
| `S3` | `https://docs.meoo.com/features/cloud-services` | 云服务能力 | 秒悟 Meoo 官方文档 | 2026-12-15 抓取 | 文件存储等云能力的官方表述 | 厂商官方口径 |
| `S4` | `https://docs.meoo.com/faq` | 常见问题 FAQ | 秒悟 Meoo 官方文档 | 2026-12-15 抓取 | 上传文件类型与单文件大小上限 | 厂商官方口径 |
| `S5` | `https://www.aliyun.com/product/meoo` | 秒悟 Meoo | 阿里云产品页 | 2026-12-15 抓取 | 平台归属与定位（阿里旗下 AI 应用创作平台） | 厂商官方口径 |
| `S6` | `https://m.toutiao.com/group/7663700573287383602/` | 阿里发布秒悟团队版，打造企业级 AI 应用创作平台 | 上观新闻（头条转载） | 报道未标日期 | 归属与用户结构的媒体侧佐证 | 第三方媒体（转述厂商信息） |
| `S7` | `https://m.toutiao.com/group/7629163161866551843/` | 最快 1 分钟自动生成网站，阿里 ATH 发布 AI 开发工具 Meoo | 极目新闻（头条转载） | 报道未标日期 | 内置云产品清单的媒体侧佐证 | 第三方媒体（转述厂商信息） |
| `S8` | `https://developers.weixin.qq.com/miniprogram/product/record/record_guidelines.html` | 小程序备案操作指引 | 微信开放文档 | 页面标注「最后一次编辑于 2026-12-10」 | 备案五环节、材料清单、短信核验时限 | **平台方官方规则** |
| `S9` | `https://developers.weixin.qq.com/miniprogram/product/record/company_representative.html` | 小程序备案常见问答 | 微信开放文档 | 2026-12-15 抓取 | 备案入口开放时点、平台初审时长 | 平台方官方规则 |
| `S10` | `https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/share.html` | 转发（分享）指南 | 微信开放文档 | 2026-12-15 抓取 | 页面内分享按钮的启用条件 | **平台方官方规则** |
| `S11` | `https://developers.weixin.qq.com/miniprogram/dev/reference/api/Page.html` | Page 参考 | 微信开放文档 | 2026-12-15 抓取 | `onShareAppMessage` / `onShareTimeline` 与菜单项显示的关系 | **平台方官方规则** |
| `S12` | `https://developers.weixin.qq.com/miniprogram/dev/platform-capabilities/extended/translator.html` | 微信同声传译插件 | 微信开放文档 | 2026-12-15 抓取 | 官方 TTS 能力与单次文本上限 | **平台方官方规则** |
| `S13` | `https://www.miit.gov.cn/jgsj/xgj/wjfb/art/2023/art_dd783a581c9644a4aee10afa582811db.html` | 关于开展移动互联网应用程序备案工作的通知 | 工业和信息化部 | 2023 年发布 | 备案制度依据与存量备案阶段安排 | **主管部委文件** |
| `S14` | `https://news.qq.com/rain/a/20230809A097Z000` | 微信公众平台：9 月 1 日起，微信小程序须完成备案后才可上架 | 腾讯新闻（转述微信公众平台通知） | 2023-08-09 | 上线前备案要求与存量清退时点 | 第三方转述（原始通知未直接取得） |

> **公开性预检**：`S1` 为 `mp.weixin.qq.com` 公开文章，URL 不含 `share?code=`、`token=`、`code=`、`invite=`、`pwd=` 等访问控制参数；本次以公开 UA 直接请求取得页面（HTTP 200，无登录墙、无验证码），**未保存全文镜像、未逐字转录**，只保留定位信息与短引文。抓取时点：2026-12-15。
>
> **独立性说明**：`S2`–`S7` 与 `S1` 同源于平台方口径，**不构成对 `S1` 的独立核验**；它们只把「平台存在、归属、官方流程」这类背景从「一篇文章这么说」抬到「官方文档也这么写」。`S8`–`S14` 才是对**微信侧规则**的独立核验面。

## 2. 编号事实（F-001–F-076）

### 2.1 页面与信源事实（F-001–F-012）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 页面标题为「零基础用 Meoo 做小程序：一位民警的踩坑实录」 | page_fact | S1 | `<meta property="og:title">`、`var msg_title` | verified |
| F-002 | 发布账号昵称为「秒悟Meoo」，`user_name` 为 `gh_56db2b150d94` | page_fact | S1 | 页面 `js_name` 节点、`var user_name` | verified |
| F-003 | 页面时间戳 `ct` 为 1795422329，换算 Asia/Shanghai 为 2026-11-23 16:25:29 | page_fact | S1 | `var ct` | verified |
| F-004 | 页面摘要为「从整理需求、生成页面，到处理手机音频、修改分享功能，还原一位不会写代码的民警的小程序制作过程」 | page_fact | S1 | `<meta property="og:description">` | verified |
| F-005 | 正文含 11 张图片占位，无视频、无 iframe 嵌入 | page_fact | S1 | `#js_content` 内 `<img data-src>` 计数 | verified |
| F-006 | 正文按「构思 / 搭建 / 测试上线」三阶段组织，含 6 个编号小节（1 整理功能清单、2 生成页面、3 收集意见、4 处理手机音频、5 办理审核备案、6 正式版复测） | page_fact | S1 | 全文标题层 | verified |
| F-007 | 主人公为南京的彭警官，平时负责写材料，自述不会写代码 | page_fact | S1 | 开篇段 | verified |
| F-008 | 小程序目标是为单位同事提供「日常倾诉、放松和交流的空间」 | page_fact | S1 | 开篇段 | verified |
| F-009 | 小程序于 10 月底正式上线，首日获得 361 人次点击 | page_fact | S1 | 开篇段 | verified |
| F-010 | 所在单位民警、辅警合计不到 300 人 | page_fact | S1 | 开篇段 | verified |
| F-011 | 时间线为：6 月下旬开始 → 9 月初基本定稿 → 10 月底上线 | page_fact | S1 | 开篇段、第 5 小节 | verified |
| F-012 | 作者声明「期间花了将近两个月处理审核备案」是本次项目的经历，不代表所有小程序的审核时长 | page_fact | S1 | 第 5 小节 | verified |

### 2.2 构思阶段：从想法到功能清单（F-013–F-022）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-013 | 彭警官先与常用的 AI 助手讨论民警、辅警有哪些心理支持需求，再追问这些需求可以怎样设计成小程序 | author_claim | S1 | 第 1 小节 | single-source |
| F-014 | 初选方向包括三项：倾诉（夜里找不到人说话时先和 AI 聊天）、自查（通过小测试了解自己的状态）、交流（让有类似困惑的同事分享经历和经验） | author_claim | S1 | 第 1 小节 | single-source |
| F-015 | 作者注明这些是早期设想，并非全部原样上线 | author_claim | S1 | 第 1 小节 | single-source |
| F-016 | 需要对接专业机构的心理咨询预约没有加入 | author_claim | S1 | 第 1 小节 | single-source |
| F-017 | AI 生成的测试内容需要检查和修改，不能作为专业诊断依据 | author_claim | S1 | 第 1 小节 | single-source |
| F-018 | 做法是把筛选后的模块及用途发给 Meoo，由平台生成页面和代码，再通过预览查看效果 | author_claim | S1 | 第 1 小节 | single-source |
| F-019 | 作者把构思阶段归纳为三步：用 AI 梳理需求 → 自己筛选功能 → 交给 Meoo 搭建 | author_claim | S1 | 第 1 小节末 | single-source |

### 2.3 搭建阶段：生成、预览与迭代（F-020–F-032）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-020 | Meoo 根据需求生成页面并提供预览 | author_claim | S1 | 第 2 小节 | single-source |
| F-021 | 选风格时比较了咖啡色、深蓝色、绿色、紫粉色等方案 | author_claim | S1 | 第 2 小节 | single-source |
| F-022 | 把风格截图发给同事投票，最终选定绿色 | author_claim | S1 | 第 2 小节 | single-source |
| F-023 | 设计中出现的呼吸引导圆球随吸气、呼气节奏膨胀和缩小，作者称该效果「来自 Meoo 的页面设计」 | author_claim | S1 | 第 2 小节 | single-source |
| F-024 | 完成微信小程序 AppID 配置后，可用手机微信扫码预览，检查页面内容和交互 | author_claim | S1 | 第 2 小节 | single-source |
| F-025 | 作者明确提示「扫码预览还不等于正式上线」 | author_claim | S1 | 第 2 小节 | single-source |
| F-026 | 雏形出来后收集到同事三十多条想法和需求，筛选出能实现的部分再交给 Meoo 修改 | author_claim | S1 | 第 3 小节 | single-source |
| F-027 | 小程序从三个模块扩展到六个模块 | author_claim | S1 | 第 3 小节 | single-source |
| F-028 | 交流板块增加夸夸墙和树洞，另新增心理小知识、团体辅导方案 | author_claim | S1 | 第 3 小节 | single-source |
| F-029 | 小程序名字由同事投票选定 | author_claim | S1 | 第 3 小节 | single-source |
| F-030 | 团体辅导方案包含新同事见面破冰活动，写明活动流程、组织者话术和注意事项 | author_claim | S1 | 第 3 小节 | single-source |
| F-031 | 呼吸练习围绕工作后放松、睡前引导等场景组织 | author_claim | S1 | 第 3 小节 | single-source |
| F-032 | 测试题在彭警官试做后调整过；上线后同事仍反馈部分题目与实际生活不贴切，题库继续修改 | author_claim | S1 | 第 3 小节 | single-source |

### 2.4 音频：TTS 路线与时间轴（F-033–F-042）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-033 | 呼吸练习最初只有文字，需要盯着屏幕才能跟上步骤 | author_claim | S1 | 第 4 小节 | single-source |
| F-034 | 增加语音时遇到「电脑测试正常、手机上却没有声音」 | author_claim | S1 | 第 4 小节 | single-source |
| F-035 | 彭警官曾查找微信小程序的文字转语音方案 | author_claim | S1 | 第 4 小节 | single-source |
| F-036 | 后来改用「提前生成音频」的方式 | author_claim | S1 | 第 4 小节 | single-source |
| F-037 | 生成方式：把练习的引导文字交给剪映 AI 配音，选择音色并导出音频 | author_claim | S1 | 第 4 小节 | single-source |
| F-038 | 关联方式：通过 Meoo 的云服务上传音频，再让 Meoo 将各段音频与对应练习关联 | author_claim | S1 | 第 4 小节 | single-source |
| F-039 | 接入后在手机端检查播放效果 | author_claim | S1 | 第 4 小节 | single-source |
| F-040 | 接入音频后发现语音与页面文字不同步：语音还在播放前一句，页面文字已跳到后面 | author_claim | S1 | 第 4 小节 | single-source |
| F-041 | 处理方式：逐条听音频、记录每句话对应的起止时间，再交给 Meoo 调整 | author_claim | S1 | 第 4 小节 | single-source |
| F-042 | 时间点由人标记，Meoo 按时间点同步文字与语音 | author_claim | S1 | 第 4 小节 | single-source |

### 2.5 备案、审核与发布（F-043–F-048）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-043 | 正式上线还需办理微信小程序审核备案 | author_claim | S1 | 第 5 小节 | single-source |
| F-044 | 该小程序以单位身份注册 | author_claim | S1 | 第 5 小节 | single-source |
| F-045 | 小程序包含 AI 互动等功能，需按微信平台要求提交相应材料 | author_claim | S1 | 第 5 小节 | single-source |
| F-046 | 作品 9 月初基本定稿、10 月底上线，期间花了将近两个月处理审核备案 | author_claim | S1 | 第 5 小节 | single-source |
| F-047 | 小程序通过 Meoo 作为第三方发布 | author_claim | S1 | 第 5 小节 | single-source |
| F-048 | 制作、备案审核和发布期间，Meoo 工作人员提供了支持与建议 | author_claim | S1 | 第 5 小节 | single-source |

### 2.6 上线后复测（F-049–F-056）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-049 | 正式上线后，同事在小范围试用中发现了几处在预览时没有发现的异常 | author_claim | S1 | 第 6 小节 | single-source |
| F-050 | 异常一：分享给朋友、分享到朋友圈的按钮是灰色的 | author_claim | S1 | 第 6 小节 | single-source |
| F-051 | 异常二：部分测试完成后没有显示结果 | author_claim | S1 | 第 6 小节 | single-source |
| F-052 | 异常三：匿名发布异常 | author_claim | S1 | 第 6 小节 | single-source |
| F-053 | 彭警官把具体现象反馈给 Meoo，继续修改 | author_claim | S1 | 第 6 小节 | single-source |
| F-054 | 分享功能第一次修改后仍未恢复，需要再次沟通、修改和发布 | author_claim | S1 | 第 6 小节 | single-source |
| F-055 | 作者主张：是否修改以「修改发布后的实际测试结果」为准 | author_claim | S1 | 第 6 小节 | single-source |
| F-056 | 结语把分工写成：Meoo 负责生成、修改和发布，人负责筛选需求、检查内容和实际试用 | author_claim | S1 | 结语段 | single-source |

### 2.7 外部核验事实（F-057–F-074）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-057 | 秒悟（Meoo）被阿里云产品页描述为「阿里旗下 AI 应用创作平台」，主打自然语言交互与全栈应用搭建、一键部署上云 | external_fact | S5 | 产品页首屏 | verified |
| F-058 | 媒体报道称 Meoo 由阿里 ATH 事业群推出，用户无需编程基础，用自然语言描述即可生成应用、网站、H5 页面或微信小程序，并一键部署发布 | external_fact | S6 | 正文 | verified |
| F-059 | 媒体报道称 Meoo 内置阿里云数据库、存储服务、域名服务、FC 沙盒服务、NAS 文件系统等产品，无需用户配置即可完成前端、后端与数据库搭建 | external_fact | S7 | 正文 | verified |
| F-060 | 官方文档：在首页选择「小程序」类型、输入项目名称与初始需求即可创建项目，平台准备代码生成、预览与发布所需环境 | external_fact | S2 | 「（一）完整创建流程」第 1 步 | verified |
| F-061 | 官方文档：AI 生成对应的小程序代码，并支持继续追问与修改 | external_fact | S2 | 流程第 2 步 | verified |
| F-062 | 官方文档：真机预览或发布前需绑定自己在微信公众平台注册的小程序账号并完成授权 | external_fact | S2 | 流程第 3 步 | verified |
| F-063 | 官方文档：发布阶段平台以「微信第三方服务商」身份完成代码上传、体验版生成、提交审核和版本发布 | external_fact | S2 | 开篇说明 | verified |
| F-064 | 官方文档：小程序账号仍属于用户，微信审核与平台规则仍由微信小程序平台执行 | external_fact | S2 | 开篇说明 | verified |
| F-065 | 官方文档：平台提供两类预览——H5 快速预览（PC 端）与微信真机预览（体验版二维码），并建议提交审核前以真机预览作为最终确认依据 | external_fact | S2 | 流程第 4 步 | verified |
| F-066 | 官方文档：正式发布前通常需完成小程序备案，平台会在发布前检查备案状态，不满足时提示去微信侧处理 | external_fact | S2 | 流程第 5 步 | verified |
| F-067 | 官方文档：平台不能保证审核通过，审核结论由微信小程序平台作出 | external_fact | S2 | 常见问题第 3 问 | verified |
| F-068 | 官方文档：云服务集成用户注册登录、权限管理、数据存储、文件存储、实时消息，并支持原生文件上传 | external_fact | S3 | 章节首段 | verified |
| F-069 | 官方 FAQ：支持上传图片、视频和文档（`.pdf/.docx/.doc/.xlsx/.csv/.pptx/.ppt/.txt/.md`），项目内单文件上限个人版 50MB、Lite 版 100MB、Pro/Max 版 500MB、团队版 500MB | external_fact | S4 | FAQ 正文 | verified |
| F-070 | 微信开放文档：页面内给 `button` 设置 `open-type="share"` 可在点击后触发 `Page.onShareAppMessage` | external_fact | S10 | 「页面内发起转发」 | verified |
| F-071 | 微信开放文档：只有定义了 `onShareAppMessage`，右上角菜单才显示「转发」；只有定义了 `onShareTimeline`，才显示「分享到朋友圈」 | external_fact | S11 | Page 参考（onShareTimeline 条目） | verified |
| F-072 | 微信开放文档：新增（未上架）小程序于 2023-09-04 开放备案入口；备案整体流程五个环节（备案信息填写 → 平台初审 → 工信部短信核验 → 通管局审核 → 备案成功）；平台初审 1-2 个工作日；工信部核验短信由 12381 发出，需 24 小时内完成核验 | external_fact | S8、S9 | 备案指引「三、备案整体流程」与备案问答 | verified |
| F-073 | 微信开放文档：备案材料含主办单位证件、主体负责人证件、小程序负责人证件、前置审批/专项审批、补充材料与现场拍摄照片电子件等 | external_fact | S8 | 「2.3 备案材料准备」 | verified |
| F-074 | 媒体转述微信公众平台通知：2023-09-01 起未上架小程序须完成备案后才可上架；已上架小程序须于 2024-03-31 前完成备案，逾期自 2024-04-01 起按相关规定清退 | external_fact | S14 | 正文 | verified（转述口径，原始通知未直接取得） |
| F-075 | 工信部通知：存量 APP 备案阶段为 2023 年 9 月至 2024 年 3 月；2024 年 4 月至 6 月对仍未履行备案手续的 APP 依法处置 | external_fact | S13 | 「三、工作安排」 | verified |

### 2.8 补充事实（F-076）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-076 | 微信同声传译插件提供语音合成接口 `textToSpeech`，支持 `zh_CN`（中国大陆）与 `en_US`（英文），单次合成文本长度限制在 50 个字符内 | external_fact | S12 | 「四、语音合成」 | verified |

## 3. 编者推断（T-001–T-008）

> 以下全部为 `editorial_inference`，`status: inferred`。它们不是原文事实，而是本束为「可迁移」而做的抽象；每条给 `derived_from`，便于读者自行降级或否定。

| T | 推断 | derived_from | 用途 |
|---|---|---|---|
| T-001 | 「H5 预览 → 扫码/体验版 → 正式版」构成三套环境，能力暴露程度递增：分享、登录、数据写回等对外能力只在后两级可见 | F-025、F-049、F-050–F-052、F-065 | 支撑「真机基线」与「正式版复测」两道闸 |
| T-002 | 项目总时长的瓶颈在平台外部的合规链路（备案、审核），而非代码生成；页面搭建与合规应并行启动 | F-011、F-012、F-046、F-072、F-074、F-075 | 支撑「合规长尾前置排期」 |
| T-003 | 非开发者在 AI 搭建流程中的不可替代工作是三类判断：需求取舍、内容审校、验收判据 | F-016、F-017、F-019、F-026–F-029、F-032、F-041、F-056 | 支撑「人机分工」小节与 Skill 的验收清单 |
| T-004 | 媒体资产（配音、音画同步）是对话式搭建平台的边界外工作，需要「外部生成 + 人工时间轴 + 平台集成」三段接力 | F-033–F-042、F-068、F-071 | 支撑「素材与内容」闸 |
| T-005 | 小范围高密度反馈（三十多条意见、投票）在内部工具场景里比大范围行为指标更早、更可执行 | F-009、F-010、F-026–F-029 | 支撑「反馈来源选择」 |
| T-006 | 分享类故障的成因在平台侧可能不可见，但可判定的是「是否定义了分享回调」这一配置态，可作复测的机械检查项 | F-050、F-054、F-070、F-071 | 支撑复测清单第 1 项 |
| T-007 | 首次修复未生效即「宣告修复」是交付纪律问题而非技术问题；把「发布后实测」写成判据可避免 | F-053–F-055 | 支撑反模式 4 |
| T-008 | 「AI 生成内容需人工试做」在题库、话术这类主观材料上不是一次性动作，而是上线后持续修改 | F-017、F-030、F-032 | 支撑「内容审校」持续项 |

## 4. 放弃核验与降级清单

| 项 | 状态 | 原因 | 后续可否核验 |
|---|---|---|---|
| 首日 361 人次点击 | `single-source` | 无后台截图、无第三方数据，仅作者叙述（F-009） | 不可（私域内部数据） |
| 单位民警辅警不足 300 人 | `single-source` | 同人规模背景，隐私面（F-010） | 不建议（涉及单位信息） |
| 审核备案近两个月 | `single-source`（作者已自行限定） | 单案例时长，不可外推（F-012、F-046） | 可改为平台侧公开规则（F-072、F-074），但无官方总时长承诺 |
| 「手机无声音」的具体成因 | `unverified` | 原文只给现象，未给原因；成因可能与系统静音、音频格式、播放策略等有关，本束不猜 | 可复现，但需实际设备与同一构建 |
| 分享按钮灰色的具体成因 | `unverified` | 原文只给现象；官方文档给出的是「需定义回调」的配置条件（F-070、F-071），不等于本次根因 | 需看该小程序代码与后台配置 |
| 剪映 AI 配音的音质/合规细节 | `out-of-scope` | 属第三方工具与版权事项，原文未展开 | 另束处理 |
| 小程序审核类目与 AI 功能的资质要求 | `partial` | 原文只说「按平台要求提交材料」（F-045）；微信侧类目与资质规则需按具体业务核对 | 可按 `S8` 类目表与微信类目文档逐项核 |
