---
type: reference
title: 信源台账、编号事实（F-001–F-048）与自测清单构造物（T-001–T-024）
description: 本束 S1–S6 信源台账、F-001–F-048 编号事实（页面事实 / 作者主张两类，逐条给定位与状态）、T-001–T-024 上线前自测清单构造物（逐条注明推导依据的 F 编号与「编者推断」性质）、单源声明、放弃核验清单与口径提醒
tags: [meoo, miaowu, cloud-services, launch-readiness, source-ledger, single-source, inference]
generated:
  by: seven-concepts-cmd
  at: "2026-12-15T00:00:00+08:00"
status: draft
stale_after: "2027-05-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/k6qreqXSJeun0S-ChR4JFg
    title: 应用能放心给别人用吗？上线前自测这 3 条！（微信公众号「秒悟Meoo」，2026-11-16）
  - id: S2
    resource: ../../miaowu-product-guide/concepts/06-cloud-services.md
    title: 同库产品束 · 秒悟 Meoo 产品功能全景指南（云服务篇）
  - id: S3
    resource: https://meoo.com/
    title: 秒悟 Meoo 官方平台入口
  - id: S4
    resource: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
    title: OWASP Authorization Cheat Sheet
  - id: S5
    resource: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
    title: OWASP Secrets Management Cheat Sheet
  - id: S6
    resource: https://cheatsheetseries.owasp.org/cheatsheets/Security_Terminology_Cheat_Sheet.html
    title: OWASP Security Terminology Cheat Sheet
---

# 信源台账、编号事实与自测清单构造物

本文件回答三个问题：**这条内容从哪来？它是页面事实、作者主张，还是编者推断？**

- `type` 只有两种合法取值：`page_fact`（标题、账号、时间、页面结构等可直接核对的事实）与 `author_claim`（作者的建议、因果表述、价值判断或解释）。**编者的解释一律不写入事实表**，另立 `T-xxx` 构造物。
- `T-xxx` 一律为 `editorial_inference`（编者推断），`status: inferred`，逐条给 `derived_from` 指向 `F` 编号，便于读者自行判断可靠性。

## 1. 信源台账（Source Manifest）

| source_id | 资源 | 标题 | 归属 | 日期 | 用途 | 独立性 |
|---|---|---|---|---|---|---|
| `S1` | `https://mp.weixin.qq.com/s/k6qreqXSJeun0S-ChR4JFg` | 应用能放心给别人用吗？上线前自测这 3 条！ | 微信公众号「秒悟Meoo」（`user_name: gh_56db2b150d94`） | 2026-11-16 17:11:19 +08:00 | 唯一事实源（三问 / 六能力 / 三坑 / 三段拓扑 / 共享与双环境） | 单一信源；发布方即平台方，存在利益相关性 |
| `S2` | `../../miaowu-product-guide/concepts/06-cloud-services.md` | 产品功能全景指南 · 云服务篇（F-065–F-072） | 本库同组既有束（转述 `docs.meoo.com` 官方文档） | 2026-10-18 整理 | 平台能力背景与口径对齐（「不开云服务=展示页」F-066） | 非独立第三方（同库，且同源于平台自述） |
| `S3` | `https://meoo.com/` | 秒悟 Meoo 官方入口 | 秒悟 Meoo 平台 | 2026-12-15 抓取 | 平台存在性背景 | 官方自述 |
| `S4` | `https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html` | OWASP Authorization Cheat Sheet | OWASP 基金会 | 持续维护 | 核验「认证 ≠ 授权」这条通用判据 | **独立第三方** |
| `S5` | `https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html` | OWASP Secrets Management Cheat Sheet | OWASP 基金会 | 持续维护 | 核验「密钥不进客户端」这条通用判据 | **独立第三方** |
| `S6` | `https://cheatsheetseries.owasp.org/cheatsheets/Security_Terminology_Cheat_Sheet.html` | OWASP Security Terminology Cheat Sheet | OWASP 基金会 | 持续维护 | 核验 AuthN / AuthZ 术语定义 | **独立第三方** |

> **公开性预检**：`S1` 为 `mp.weixin.qq.com` 公开文章，URL 不含 `share?code=`、`token=`、`key=`、`invite=`、`pwd=` 等访问控制参数；本次以公开 UA 直接请求取得完整正文（HTTP 200，无登录墙、无验证码、无付费墙），未保存全文镜像，未做逐字转录。抓取时点：2026-12-15。
>
> **独立性说明**：`S2`–`S3` 与本束同源（都出自平台方口径），**不构成对 `S1` 的独立核验**。`S4`–`S6` 只对文章里**通用工程判据**（认证/授权分离、密钥管理）提供独立背书，对平台功能主张无核验力。

## 2. 编号事实（F-001–F-048）

### 2.1 页面事实（F-001–F-007）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 页面标题为「应用能放心给别人用吗？上线前自测这 3 条！」 | page_fact | S1 | `<meta property="og:title">`、`var msg_title` | verified |
| F-002 | 发布账号昵称为「秒悟Meoo」，`user_name` 为 `gh_56db2b150d94` | page_fact | S1 | 页面 `js_name` 节点、`var user_name` | verified |
| F-003 | 页面时间戳 `ct` 为 1794820279，换算 Asia/Shanghai 为 2026-11-16 17:11:19 | page_fact | S1 | `var ct` | verified |
| F-004 | 文章规范 URL 为 `https://mp.weixin.qq.com/s/k6qreqXSJeun0S-ChR4JFg` | page_fact | S1 | 请求地址 | verified |
| F-005 | 正文文字层约 2082 字符，含 9 处配图占位（`[图片]`） | page_fact | S1 | `#js_content` 文本层 | verified |
| F-006 | 正文章节顺序为：开场三问 →「页面之外，还有看不见的后一半」→「我的应用，需要云服务吗？」→「六类云能力，各管什么？」→ 三个坑 →「关掉工作台，应用为什么还能运行？」→「应用越做越大，怎么继续改？」→「写在最后」 | page_fact | S1 | 全文标题层 | verified |
| F-007 | 文末引导两项行动：在评论区说明应用需要哪几类云能力、卡在哪一步；或直接打开秒悟，把需求与三个问题一起告诉 Agent | page_fact | S1 | 「写在最后」段 | verified |

### 2.2 作者主张：判断前提与三问（F-008–F-018）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-008 | 作者称「用 AI 做的记账本、客户工具或写作助手，页面能打开、按钮能点」不足以判定已经做好 | author_claim | S1 | 第 1 段 | single-source |
| F-009 | 作者给出三项追问：换台电脑记录还在吗；换个人登录会不会看到别人的数据；关掉页面自动汇总还会跑吗 | author_claim | S1 | 第 2 段 | single-source |
| F-010 | 作者称页面背后还需要一套「后台」，负责存数据、管权限、跑任务 | author_claim | S1 | 第 3 段 | single-source |
| F-011 | 作者给出「云服务」的界定：后台能力由平台放在远程服务器上、供应用通过网络使用 | author_claim | S1 | 第 3 段 | single-source |
| F-012 | 作者称秒悟内置这些服务，使用者不用从零搭服务器 | author_claim | S1 | 第 3 段 | single-source/flagged |
| F-013 | 作者自述本文帮读者弄清三件事：需不需要云服务、六类云能力各管什么、上线后怎么放心继续改 | author_claim | S1 | 「页面之外」节 | single-source |
| F-014 | 自查问题①「数据要留下来吗？」——判据是换设备、过几天再打开，记录与图片都还在；举例账单、客户名单、上传的作品 | author_claim | S1 | 三问小节 | single-source |
| F-015 | 自查问题②「不同的人，看到的内容一样吗？」——判据是每人只看自己的账单、管理员看全部；作者称只要有「谁能看什么」的区别就需要登录和权限 | author_claim | S1 | 三问小节 | single-source |
| F-016 | 自查问题③「没人打开页面时，也要自动做事吗？」——举例每天早上生成汇总、定时清理过期记录；作者称不能指望有人一直开着页面 | author_claim | S1 | 三问小节 | single-source |
| F-017 | 作者称具备上述三类需求时，就需要页面背后的服务来支撑 | author_claim | S1 | 三问小节末 | single-source |
| F-018 | 作者称秒悟让 Agent 在写页面的同时，把所需的云服务也接好 | author_claim | S1 | 三问小节末 | single-source/flagged |

### 2.3 作者主张：六类云能力（F-019–F-024）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-019 | 能力一「云数据库」：负责保存、查询业务数据；举例订单、客户信息、账单 | author_claim | S1 | 能力表第 1 行 | single-source |
| F-020 | 能力二「用户认证」：负责注册登录、识别用户身份；举例区分普通用户和管理员 | author_claim | S1 | 能力表第 2 行 | single-source |
| F-021 | 能力三「文件存储」：负责保存文件、设置谁能打开；举例头像、附件、图片 | author_claim | S1 | 能力表第 3 行 | single-source |
| F-022 | 能力四「云函数」：负责在服务端执行业务逻辑；举例调用 AI、处理需要密钥的操作 | author_claim | S1 | 能力表第 4 行 | single-source |
| F-023 | 能力五「定时任务」：负责按计划自动执行；举例每日统计、清理过期记录 | author_claim | S1 | 能力表第 5 行 | single-source |
| F-024 | 能力六「实时订阅」：负责数据变化时更新界面；举例聊天消息、实时人数 | author_claim | S1 | 能力表第 6 行 | single-source |

### 2.4 作者主张：三个坑（F-025–F-030）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-025 | 作者称新手最容易踩坑的地方有三处 | author_claim | S1 | 能力表后 | single-source |
| F-026 | 坑一：加了登录页，数据不一定就安全；作者称认证只确认「你是谁」，数据库的权限策略才决定「你能看什么」 | author_claim | S1 | 坑一段 | single-source（通用判据经 S4/S6 独立核验） |
| F-027 | 作者称秒悟要求 Agent 加登录时，一起检查已有数据和文件的访问权限 | author_claim | S1 | 坑一段 | single-source/flagged |
| F-028 | 坑二：密钥不能写进页面代码；调用 AI 或第三方服务这类需要保密的操作，要交给云函数在服务端处理 | author_claim | S1 | 坑二段 | single-source（通用判据经 S5 独立核验） |
| F-029 | 坑三：数据保存成功，不代表所有页面会自动刷新；要实时更新需接入实时订阅 | author_claim | S1 | 坑三段 | single-source |
| F-030 | 作者称这些事不用使用者一项项手动配；秒悟通过 Skill 告诉 Agent 开发约定，再通过 CLI 让它动手——建数据表、配权限、部署云函数，然后检查结果 | author_claim | S1 | 坑后段 | single-source/flagged |

### 2.5 作者主张：运行时三段分离（F-031–F-035）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-031 | 作者称秒悟里三样东西分开运行：开发沙箱（Agent 写代码、预览的地方）、已发布应用（别人实际使用的入口）、云服务（存数据、跑后台逻辑） | author_claim | S1 | 「关掉工作台」节 | single-source/flagged |
| F-032 | 作者称应用发布后，访问者请求经「数据访问代理」到达数据库，不经过开发沙箱 | author_claim | S1 | 同节，配图说明 | single-source/flagged |
| F-033 | 作者称关掉工作台、结束对话，应用照样能用 | author_claim | S1 | 同节 | single-source/flagged |
| F-034 | 作者称定时任务由云端调度执行，不依赖使用者浏览器开着；举例「每天早上 8 点发汇总」 | author_claim | S1 | 同节 | single-source/flagged |
| F-035 | 作者称「任务创建成功，不等于已经执行成功」，秒悟要求 Agent 创建任务后先试运行一次，看结果对不对 | author_claim | S1 | 同节末 | single-source/flagged |

### 2.6 作者主张：共享与双环境（F-036–F-048）

| F | 事实 | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-036 | 作者称第一版上线后需求还会长：用户端之外要管理后台，网页之外再做小程序 | author_claim | S1 | 「应用越做越大」节 | single-source |
| F-037 | 作者给出典型形态：用户在小程序提交、运营在后台处理、现场人员用另一个页面更新状态；界面不同但用同一批数据 | author_claim | S1 | 同节 | single-source |
| F-038 | 作者称秒悟支持多个项目关联同一个云服务实例；新应用可直接复用已有的数据、云函数和文件，不用各存一份、来回同步 | author_claim | S1 | 同节 | single-source/flagged |
| F-039 | 作者称「数据共用，不代表权限相同」；每类使用者仍要按自己的角色限制访问 | author_claim | S1 | 同节 | single-source |
| F-040 | 作者称共享会放大修改的影响：删掉一个字段，所有用到它的应用都可能出错 | author_claim | S1 | 同节 | single-source |
| F-041 | 作者称秒悟会告诉 Agent「这是共享资源」，遇到可能影响其他项目的改动，先说明影响，等使用者确认后再执行 | author_claim | S1 | 同节 | single-source/flagged |
| F-042 | 作者称秒悟**正在测试**开发、线上双环境：开发环境用于开发和测试，线上环境支撑正式业务 | author_claim | S1 | 同节 | single-source/flagged（时态项） |
| F-043 | 作者称新功能可先在开发环境验证，不必直接动正在使用的数据 | author_claim | S1 | 同节 | single-source/flagged |
| F-044 | 作者称「环境隔离，不等于修改自动安全」：加一个备注字段，与删掉旧版本还在用的字段，影响完全不同 | author_claim | S1 | 同节 | single-source |
| F-045 | 作者称发布前仍要检查表结构、权限和应用版本是否匹配 | author_claim | S1 | 同节 | single-source |
| F-046 | 作者在收尾处复述：三问决定应用需要哪些云能力 | author_claim | S1 | 「写在最后」 | single-source |
| F-047 | 作者称「开发与运行分开、数据共享、环境隔离」决定应用上线后能否稳定用、放心改 | author_claim | S1 | 「写在最后」 | single-source |
| F-048 | 作者称读者不必先学会后端开发，看懂这几件事就能和 Agent 一起把应用的后一半补上 | author_claim | S1 | 「写在最后」 | single-source |

> **状态取值约定**：`verified` = 本次抓取可直接核对；`single-source` = 只有平台方一处表述，无独立信源；`single-source/flagged` = 单源且属平台能力/机制自述，不得当事实外推。全部 48 条中，页面事实 7 条、作者主张 41 条（其中 15 条带 `flagged`）。

## 3. 自测清单构造物（T-001–T-024）

`type` 一律为 `editorial_inference`，`status` 一律为 `inferred`。清单本身源自本束对源文六段内容的**改写与排序**，源文没有给出任何清单形态。

| T | 构造物 | derived_from | 说明 |
|---|---|---|---|
| T-001 | 把「页面能跑≠做完」转成一条上线前判据：能否跨设备复现同一份数据 | F-008、F-009、F-014 | 源文是反问句，本束改为可打勾项 |
| T-002 | 把「换个人登录会不会看到别人数据」转成权限隔离判据 | F-009、F-015、F-026 | 判据形态为本束补 |
| T-003 | 把「关掉页面自动汇总还会跑吗」转成无人值守判据 | F-009、F-016、F-034 | 同上 |
| T-004 | 三问的判定规则：任一为「是」即需要云能力 | F-014–F-018 | 源文只写「如果有这些需求」，未给判定规则 |
| T-005 | 六能力反查表：按「我的需求句」映射到能力类别 | F-019–F-024 | 反向索引为本束补，源文只给正查表 |
| T-006 | 「最小可用组合」建议：数据库 + 用户认证 为最常见的起手两件 | F-015、F-019、F-020 | 组合建议为推断，源文无排序 |
| T-007 | 「先别急着加」清单：无共享状态、无第二角色、无定时需求时不加 | F-014–F-016 | 反向清单为推断 |
| T-008 | 登录页 ≠ 数据安全的自查顺序：先查已有数据与文件的访问规则，再查登录 | F-026、F-027 | 顺序为本束补 |
| T-009 | 密钥自查两条：前端产物里搜不到密钥；需要密钥的调用有服务端落点 | F-022、F-028 | 可操作化为推断 |
| T-010 | 实时性自查：把「保存后是否立刻刷新」写成逐页面清单 | F-024、F-029 | 清单化为推断 |
| T-011 | 三段分离心智图：写代码的地方 / 别人访问的入口 / 存数据跑逻辑的地方 | F-031 | 图示化为推断 |
| T-012 | 请求链路自查：能否说出「访问者 → ? → 数据库」中间的每一跳 | F-032 | 提问式自查为推断 |
| T-013 | 「关掉本地再看一眼」验收动作：关闭工作台后复测应用与定时任务 | F-033、F-034 | 验收动作由源文结论反推 |
| T-014 | 定时任务「创建后试运行」硬规则 | F-035 | 源文有该要求，提炼为规则为推断 |
| T-015 | 多入口前的共享决策三问：是否同一批数据、角色是否相同、改动影响面是否已列出 | F-036–F-040 | 三问为推断 |
| T-016 | 共享资源的「改前说明」纪律：先列影响面，再等确认 | F-041 | 纪律化为推断 |
| T-017 | 共享下的角色矩阵模板（用户端 / 后台 / 现场） | F-037、F-039 | 模板为推断 |
| T-018 | 双环境的「先验证后动线上」路径 | F-042、F-043 | 路径为推断；须叠加 F-042 的时态限制 |
| T-019 | 发布前三查：表结构 / 权限 / 应用版本 | F-044、F-045 | 源文有该提醒，三查命名为推断 |
| T-020 | 变更分级：加字段 vs 删字段 vs 改权限，风险不同档 | F-040、F-044 | 分级为推断 |
| T-021 | 上线前自测清单 24 条的分组（数据 / 权限 / 密钥 / 实时 / 运行 / 变更） | F-014–F-045 | 分组与条数为推断 |
| T-022 | 「不必先学后端」的前置知识边界：只需能说清三问与三段拓扑 | F-048、F-013 | 边界划定为推断 |
| T-023 | 交付话术：向非技术使用者解释「为什么关掉电脑还能用」的三句话 | F-031–F-034 | 话术为推断 |
| T-024 | 与同库产品束的引用纪律：平台能力一律回指 S2，不二次断言 | S2、F-012、F-018 | 引用纪律为本库治理要求 |

## 4. 单源声明

- 本束全部**平台相关事实**来自 `S1` 单一信源；`S2`（同库产品束）与 `S3`（官方入口）均与 `S1` 同源，**不构成独立核验**。
- `S1` 的发布账号即 Meoo 官方公众号，文章结论服务于产品引导（F-007），存在**利益相关性**。
- 因此本束的结论限定为**框架性**：它说明「平台方建议按这四层来自测」，以及「这四层与通用工程判据一致」，**不说明**「按此自测即可通过任何安全或合规审查」。
- 文章中的三条**通用工程判据**（认证≠授权、密钥不进客户端、实时需订阅）已由 `S4`–`S6` 独立背书，属可脱离平台成立的部分，也是本束能迁移到其他 AI 应用平台的基础。

## 5. 放弃核验清单（未做的核验及原因）

| # | 本可核验项 | 未核验原因 | 对本束的影响 |
|:--:|---|---|---|
| 1 | 六类云能力在平台上的实际开关、配额与计费 | 无价格页与配额页；`S1` 未给数值 | 只讲「要哪类」，不讲「多少钱、多大」 |
| 2 | 「多个项目关联同一个云服务实例」的真实约束 | 官方文档（`S2` 所据 14 页）未涵盖该条 | 记 `single-source/flagged`，禁止当既定能力 |
| 3 | 「数据访问代理」的具体形态（服务名、鉴权方式） | `S1` 只有一句配图说明；`S2` 无对应条目 | 只作拓扑心智模型，不作实现依据 |
| 4 | 开发/线上双环境是否已 GA、是否全员可用 | 原文明确写「正在测试」 | 全束按「测试态」标注，不写操作步骤 |
| 5 | 「先试运行一次」是否有平台强制机制 | 原文只写「要求 Agent」 | 当作 Agent 行为约定，不当作平台门禁 |
| 6 | 共享资源「先说明影响再执行」是否可配置开关 | 原文只描述行为 | 同上，当约定不当机制 |
| 7 | 文章配图 9 张的具体内容 | 图床直链不作内容级解读（只登记数量，F-005） | 拓扑与链路描述只取文字层 |
| 8 | 与其他 AI 应用平台（千问Go! 等）的能力对等性 | 未做横向实测 | 不写跨平台对比结论 |

## 6. 口径提醒

- **「正在测试」不可改写为「已支持」**：F-042 的原文时态是本束最容易被误读的一处。任何引用双环境的段落都必须带上「测试中」限定。
- **「六类」是分类不是全集**：源文说「六类云能力，各管什么」，不等于平台只有六类，也不等于每个应用都要六类。反向清单（T-007）比正查表更重要。
- **「不用学后端」有前提**：F-048 的前提是「看懂这几件事」，而看懂的对象是三问 + 三段拓扑（T-022），不是「不需要理解权限与密钥」。把 F-048 读成「后端知识可以跳过」是对源文的误读。
- **数字回避**：源文通篇无一处量化指标。本束任何看似量化的表述（如「24 条清单」）都是本束自己的计数，不来自源文。
