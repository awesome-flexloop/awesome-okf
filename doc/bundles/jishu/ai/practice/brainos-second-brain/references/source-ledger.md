---
type: reference
title: "信源台账（S1–S4 · F-001–F-057 · T-001–T-012）"
description: "brainos-second-brain 束的信源清单与编号事实台账——S1 微信公众号「黄有璨」开源公告为唯一事实源，S2 GitHub 仓库文档用于交叉核验架构/门禁/上手链，S3 GitHub API 元数据用于核验公开性与许可证，S4 上一篇微信文章链接因返回投诉指引页记为 not-collected；F-001–F-012 为页面事实，F-013–F-057 为源文主张，T-001–T-012 为编者构造物"
tags: [brainos, second-brain, source-ledger, single-source, flagged, not-collected]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T15:00:00+08:00"
status: draft
stale_after: "2027-06-15"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg
    title: 我的“1号位第二大脑”系统，正式开源（微信公众号「黄有璨」，2026-12-16 13:54）
  - id: S2
    resource: https://github.com/youcan-huang/brainos
    title: youcan-huang/brainos · GitHub 开源仓库（README / docs / templates / prompts，取证 2026-12-16）
  - id: S3
    resource: https://api.github.com/repos/youcan-huang/brainos
    title: GitHub API 仓库元数据快照（取证 2026-12-16）
  - id: S4
    resource: https://mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ
    title: 上一篇《打算把我折腾了大半年的“第二大脑系统”，尝试开源》（链接返回「名誉保护投诉指引」，not-collected）
---

# 信源台账

## 1. 信源清单

| ID | 类型 | 标题 | 定位 | 可用范围 |
|---|---|---|---|---|
| `S1` | 个人开源公告（微信文章） | [我的“1号位第二大脑”系统，正式开源](https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg) | 微信公众号「黄有璨」，2026-12-16 13:54（原创标记） | **唯一事实源**：本束 F-001–F-057 的原文出处 |
| `S2` | 开源仓库文档 | [youcan-huang/brainos](https://github.com/youcan-huang/brainos) | GitHub，默认分支 `main`；抓取文件：README.md、docs/QUICKSTART.md、docs/architecture.md、docs/web-console-spec.md、docs/mcp-rest-contract.md、templates/card-schema-spec.md、templates/empty-vault/AGENTS.md、prompts/01、prompts/05（含 JSON 词表）、prompts/06、LICENSE/NOTICE | 交叉核验：四层架构与开源边界、七个空间与读写规则、归属四分法/隐私三级/G1–G8、三阶喂料与 A/B 六维、全局接入与看板规范 |
| `S3` | GitHub API 元数据快照 | `api.github.com/repos/youcan-huang/brainos` | 取证 2026-12-16：`created_at=2026-12-15T11:32:19Z`、`pushed_at=2026-12-15T23:56:52Z`、`license=Apache-2.0`、`stars=10`、`forks=8`、`open_issues=1`、`default_branch=main` | 交叉核验：仓库公开性、许可证、创建时间与规模快照（易变数值仅作当日快照） |
| `S4` | 上一篇微信文章（内链） | 打算把我折腾了大半年的“第二大脑系统”，尝试开源 | 内链 `mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ`；实际返回「名誉保护投诉指引」页（微信公众平台，`ct=1606465434` → 2020-11-27） | `not-collected`：正文不可达，不用于任何事实推导 |

> **信源独立性说明**：`S1` 是作者个人号，`S2`/`S3` 是**同一作者的开源仓库与平台元数据**——它们能印证「仓库里确实这样写/这样设计」，**不能**独立验证作者对成效与个人履历的主张（仍属单源）。本束未引入第三方评测或用户实测。

## 2. 页面事实（page_fact，F-001–F-012）

| 编号 | 事实 | 出处 / 定位 | 类型 |
|---|---|---|---|
| F-001 | 标题《我的“1号位第二大脑”系统，正式开源》（`og:title` 与 `msg_title` 一致） | `S1` 页面元数据 | page_fact |
| F-002 | 发布账号：微信公众号「黄有璨」（`nick_name`），带「原创」标记 | `S1` 页面元数据 | page_fact |
| F-003 | 发布时间戳 `ct=1797400448`，换算为 2026-12-16 13:54:08 UTC+8 | `S1` 页面脚本 | page_fact |
| F-004 | 原文链接 `https://mp.weixin.qq.com/s/60UvT8itPIjY69lVUJ2-qg` | `S1` URL | page_fact |
| F-005 | 正文体量：约 7,822 字符（含图片位置标记）/ 5,714 字符（剔除图片标记）/ 137 个非空段落 / 12 张图 | 抓取解析产物 `article_text.txt` | page_fact |
| F-006 | 结构：6 个编号段（01–06）+ 10 个标题行（`## 关于开源`、`## 接入“第二大脑”的体感`、`## 简单介绍下 BrainOS 1.0`、`### 1`–`### 4` 四机制、`## 怎么用？`、`## 一些其他新思考`、`## 写在最后`）+ 文末署名「黄有璨 / AI+ 超级 OPC / OPT 联盟」 | `S1` 段落标题与结尾 | page_fact |
| F-007 | 12 张图：10 张 PNG（含架构图、实跑截图、工作流截图、看板截图等）+ 1 张 GIF + 1 张 JPEG 企业微信二维码 | `S1` 图片链接 | page_fact |
| F-008 | 链接：正文唯一外部链接为 GitHub 仓库 `https://github.com/youcan-huang/brainos`；另有 1 条微信内链 `mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ` | `S1` 链接元数据 | page_fact |
| F-009 | 文末引导：扫码添加黄有璨企业微信，领 8 页图文《BrainOS 本地上手操作手册》PDF 与了解社群，并标注「放心，绝无过度营销和打扰」 | `S1` 文末段 | page_fact |
| F-010 | 全文无代码块，无费用/耗时/成功率/样本量等量化实测数据 | `S1` 全文 | page_fact |
| F-011 | 内链 `mp.weixin.qq.com/s/_2kC-fXw7UjneZSrsC9CVQ` 访问返回「名誉保护投诉指引」页（微信公众平台，`ct=1606465434` → 2020-11-27），正文不可达 | `S1` 内链实测 | page_fact |
| F-012 | 正文提及上一篇文章标题《打算把我折腾了大半年的“第二大脑系统”，尝试开源》 | `S1` 第 1 段 | page_fact |

## 3. 源文主张（author_claim，F-013–F-057）

### 3.1 章节 01：关于开源（F-013–F-019）

| 编号 | 事实 / 主张 | 类型 |
|---|---|---|
| F-013 | 开源项目名 **BrainOS**；过去一年作者以自家真实业务为试验田打磨这套个人上下文管理中心 | author_claim |
| F-014 | 系统本质是「个人上下文管理中心」或「个人知识、上下文引擎」 | author_claim |
| F-015 | 开源理由①：它是基座，决定应用能力与维护成本；但在当前国内 AI 环境，多数人不太能快速理解基座价值，收费沟通成本极高 | author_claim |
| F-016 | 开源理由②：一年踩过的坑有价值——防知识库变垃圾堆、让不同 AI 工具共享一套记忆、根治 AI 味、让一套基座支持多场景/项目/Agent；难快速变现不如开源 | author_claim |
| F-017 | 开源理由③：预感未来多数 OPC、IP、中小企业老板最应搭建自己的 AI OS；做好开源有助吸引同阶段的人 | author_claim |
| F-018 | 「生产力」关注度下降，「生产资料的积累、管理和应用」越来越重要 | author_claim |
| F-019 | 已重新梳理、解耦整套底层架构，去掉与个人强绑定部分，打包成通用基座并正式开源 | author_claim |

### 3.2 章节 02：接入“第二大脑”的体感（F-020–F-029）

| 编号 | 事实 / 主张 | 类型 |
|---|---|---|
| F-020 | 引言：上一篇已讲清「为什么需要上下文管理中心」与基础逻辑，本文不赘述 | author_claim |
| F-021 | 作者说明录了一条视频展示系统每天在电脑里真实跑起来的样子（正文以图片/GIF 呈现，未见可点击的视频外链） | author_claim |
| F-022 | 体验①：重要群聊、私聊、所有 AI agent 工作记录每天自动整理，早起只需几分钟「批个奏折」 | author_claim |
| F-023 | 体验②：可拥有「在这个世界上最懂你的 AI」（展示系统中记录的我与需要关注的事） | author_claim |
| F-024 | 体验③：拥有完整的「个人上下文中枢」，用来接入一切 AI Agent | author_claim |
| F-025 | 体验③痛点：产品调价、换排期后旧信息散落几十个文档，AI 读取常错乱、维护困难，还会翻出过期废弃内容 | author_claim |
| F-026 | 体验③方案：业务战略、产品信息、项目进度等全部收口到一份本地唯一源文档；改一处，所有 AI 工具统一认这一份、绝不自编；且可自动维护 | author_claim |
| F-027 | 体验④自动体检：每周定时跑体检，把超时未审的积压素材、核心认知空白、最近反复查不到的高频盲区推到面前，顺手花 3 分钟清理补齐 | author_claim |
| F-028 | 体验⑤应用可能：每月自动做两门课、维护专栏与学习研究话题、每周自动生成若干营销物料、内容自动生产工作流、AI 分身接入答疑 | author_claim |
| F-029 | 作者判断：这套系统玩明白了，可加速个人、业务与组织的 AI 化 | author_claim |

### 3.3 章节 03：简单介绍下 BrainOS 1.0（F-030–F-045）

| 编号 | 事实 / 主张 | 类型 |
|---|---|---|
| F-030 | 四层架构：最底下原始素材层 → 中间核心底座 → 往上协议中枢 → 最上层应用层 | author_claim |
| F-031 | BrainOS 1.0 完整覆盖下三层通用基座（原始素材层、核心底座、协议中枢）；上层业务工作流可在自己的技能库按需挂载扩展 | author_claim |
| F-032 | 观点：知识库「存下来」从来不是重点，能在应用场景上被用好才是重点 | author_claim |
| F-033 | 协议中枢最值钱的是 4 个底层机制：语料清洗和分类存储 / 语料+知识资产管理 / 个人认知+核心档案维护 / 调用机制 | author_claim |
| F-034 | 知识+语料资产分 3 类：①自我和判断（我是谁、经历过什么、当前核心认知和判断）；②编译知识层（方法、工具、思考模型、案例、故事、金句、问答；须区分自己的与他人的）；③可复用 Skill 层 | author_claim |
| F-035 | Skill 层参考 Hermes：使用 AI 时反复多次、且有操作步骤和方法的工作，系统会自动总结提炼为可复用 Skill，并帮维护迭代 | author_claim |
| F-036 | 清洗+存储参考卡帕西 LLM WIKI 思路：所有原始素材全部存储，在此基础上做知识卡片编译 | author_claim |
| F-037 | 知识卡片如何分类、卡片长什么样的规则磨了 1 年；称能省至少一半维护管理时间、放大 3–5 倍价值 | author_claim |
| F-038 | 归属四分法：每张知识卡强制标清「自己 / 引自他人 / 推自他人 / 他人」 | author_claim |
| F-039 | 逐字原话锁：只有核对过本人原文或逐字稿的句子才能打标记；没锁的内容 AI 只能当背景参考，严禁加引号冒充本人原话 | author_claim |
| F-040 | 核心中枢单留「自我档案与核心认知」：记录你是谁、当前认什么、何时更新过哪条判断、底线、表达指纹、战略与业务现状 | author_claim |
| F-041 | AI 每次输出、分析判断或对外答疑都会先读取自我档案与核心认知；项目/工作有成果会自动回写 | author_claim |
| F-042 | 三类资产与应用端之间设定了调用规则（也支持按需调整） | author_claim |
| F-043 | 配合自动采集、自动清洗切片、所有 AI 统一的前端调用协议，成为后端持续自动采集、自动进化回流的第二大脑 | author_claim |
| F-044 | 前端支持 WorkBuddy、Codex、Claude、豆包等任意 AI 工具共享一套上下文管理系统，几乎无需额外维护成本，无需反复上下文搬运 | author_claim |
| F-045 | 安全：100% 本地纯 Markdown 文件（Apache-2.0 协议），不绑定任何软件，数据永远留在自己硬盘 | author_claim |

### 3.4 章节 04：怎么用？（F-046–F-048）

| 编号 | 事实 / 主张 | 类型 |
|---|---|---|
| F-046 | 不逐步写安装教程；准备了《Brain OS 本地上手操作手册》，有需要可加企业微信领取 | author_claim |
| F-047 | 上手整体思路五步：①先建库、少量倒入资料；②建立个人内容创作指纹；③小范围跑内容创作/答疑/辅助决策测试用例，判断是否比原先好用；④跑一轮体检；⑤开始接入信源稳定清洗，之后可烧 token 喂历史语料 | author_claim |
| F-048 | 仓库分享了一套完整 UI 界面：一句指令发给编程 AI，5 分钟可搭出只跑在本机（127.0.0.1）的可视化看板 | author_claim |

### 3.5 章节 05–06：新思考与写在最后（F-049–F-057）

| 编号 | 事实 / 主张 | 类型 |
|---|---|---|
| F-049 | 提及「这两天 GPT-6.3 发布，全网又刷了一波屏」 | author_claim |
| F-050 | 「把原始素材往目录里一丢，两句话口喷，AI 就能帮你剪出一条流畅的 80 分视频」——「许愿式」工作门槛被拉低 | author_claim |
| F-051 | 分水岭①：从随手 80 分到真实业务稳定 90 分，中间隔着一套系统；靠人动嘴许愿/抽卡/返工微调仍把 AI 当工具属性，消耗自己的算力与注意力；跨到智能属性需把标准、语料、规则、流程提前架通，让 AI 自己消耗 Token 后台稳定运转 | author_claim |
| F-052 | 分水岭②：模型迭代速度下生产力越来越归大模型，孤立技巧只带来一个时间窗口；生产资料属于自己——真实业务与生活中持续沉淀的优质上下文与语料（审美标准、业务坑、客户真实问题、合规边界、成败样例）；换更强模型接上去只会跑更稳、不会被清零；工具和调度层注定更换，上下文和语料只能属于你 | author_claim |
| F-053 | BrainOS 1.0 是「非程序化的版本」，还需要用户自己完成一些操作 | author_claim |
| F-054 | 欢迎去 GitHub 提 Issue、提 PR、点 Star；预期后续迭代几个版本，逐步变成程序化版本（某天下载程序本地安装即可跑起来） | author_claim |
| F-055 | 开源的是下三层基座；前端还有内容创作、小红书图文、不出镜口播视频、私域用户运营等工作流，计划在自有社群持续开源分享 | author_claim |
| F-056 | 扫码领取 8 页图文《BrainOS 本地上手操作手册》PDF；加企业微信交流 | author_claim |
| F-057 | 结尾署名：黄有璨 · AI+ 超级 OPC / OPT 联盟，并祝愿「把省下来的时间和精力，留给更值得的人和事」 | author_claim |

## 4. 编者构造物（T-001–T-012）

> 构造物是编者从源文 + 仓库文档中提炼的判据、表格与清单，**不是新事实**。

| 编号 | 构造物 | 落点 |
|---|---|---|
| T-001 | 四层架构与开源边界表（原始素材层 / 核心底座 / 协议中枢 / 应用层；1.0 覆盖下三层） | [00-overview](../concepts/00-overview.md)、[01-architecture-and-spaces](../concepts/01-architecture-and-spaces.md) |
| T-002 | 七个一级空间与读写边界表 | [01-architecture-and-spaces](../concepts/01-architecture-and-spaces.md) |
| T-003 | 三类资产（自我与判断 / 编译知识层 / 可复用 Skill 层）与目录落点 | [02-four-mechanisms](../concepts/02-four-mechanisms.md) |
| T-004 | 归属四分法 × 可信度三档 × 隐私三级矩阵 | [02-four-mechanisms](../concepts/02-four-mechanisms.md)、[03-governance-and-provenance](../concepts/03-governance-and-provenance.md) |
| T-005 | 十类切片路由与六类同构卡片 Schema/字数底线速查 | [03-governance-and-provenance](../concepts/03-governance-and-provenance.md) |
| T-006 | G1–G8 确定性门禁清单 | [03-governance-and-provenance](../concepts/03-governance-and-provenance.md) |
| T-007 | 唯一知识链路七步与 2 分钟人审拍板 | [02-four-mechanisms](../concepts/02-four-mechanisms.md) |
| T-008 | 双面去 AI 味三级词表（白名单 / 黑名单 / 名从主人） | [03-governance-and-provenance](../concepts/03-governance-and-provenance.md) |
| T-009 | 三阶喂料路线 + A/B 六维验收表 | [04-adoption-and-validation](../concepts/04-adoption-and-validation.md) |
| T-010 | 跨宿主统一调用协议（AGENTS.md 启动顺序 + 3 行全局路由 + 引用回执） | [02-four-mechanisms](../concepts/02-four-mechanisms.md) |
| T-011 | 每周 3 分钟体检清单（积压 / 认知留白 / 未核原话 / 检索缺口） | [04-adoption-and-validation](../concepts/04-adoption-and-validation.md) |
| T-012 | 上手五步路线与本地看板可选路径 | [04-adoption-and-validation](../concepts/04-adoption-and-validation.md) |

## 5. 交叉核验来源补充事实（来自 `S2`/`S3`，不改写 F 编号归属）

| 补充事实 | 出处 |
|---|---|
| 仓库 README 自述定位「Personal Context OS · 本地优先的个人上下文操作系统与第二大脑基座」，并列「100% 本地纯 Markdown 真源 / HITL + G1–G8 / 表达风格指纹 + 双面去 AI 味三级词表」三条解法 | `S2` README |
| 仓库 README 明写当前公开的是「BrainOS 纯 Markdown 通用基座版」，配套自动化程序客户端（Go 单二进制内核 + 本地 Web 控制台 + 一键 MCP）「正在独立研发打磨中」 | `S2` README「版本形态说明」 |
| 仓库结构：`docs/` 5 份文档 + `prompts/` 7 份规则 + `templates/card-schema-spec.md` + `empty-vault/`（7 大空间）+ `demo-vault/`（脱敏样板）+ `assets/` 6 图 | `S2` 目录树（`S3` API） |
| `docs/BrainOS-本地上手操作手册.pdf` 存在于仓库 `docs/`（5,396,218 字节）；`docs/QUICKSTART.md` 23,864 字节同源 | `S2`/`S3` 目录树 |
| `templates/empty-vault/AGENTS.md`（7,332 字节）定义七大空间读写边界、跨 AI 启动读取顺序、六大实战场景、归属四分法、三级隐私与根目录纯洁 | `S2` |
| `prompts/06` §二定义 G1–G8 确定性门禁；§1.2 定义每周体检三项 + 认知留白 | `S2` |
| `prompts/05` 定义三级词表（白名单 / 黑名单 / 名从主人）与句式限制（不是…而是… 合计 ≤1 次/卡） | `S2` |
| GitHub API 快照：`created_at=2026-12-15T11:32:19Z`、`pushed_at=2026-12-15T23:56:52Z`、`stargazers_count=10`、`forks_count=8`、`open_issues_count=1`、`license=Apache-2.0` | `S3`（取证 2026-12-16） |
| **完整本地克隆复核**：`origin/main` 快照 `883f5064`（2026-12-15 20:16 +08），仓库共 **83 个文件**；与此前按需抓取文本行尾归一后逐字一致；核对覆盖全部 prompts、docs、templates、assets | `S2` 本地完整克隆（取证 2026-12-16） |
| `docs/BrainOS-本地上手操作手册.pdf`：**8 页**（pypdf 实测），结构为封面 + 七章——① 人机分工与自动建库；② 旧资料导出、老库体检与旧 Skill 嫁接；③ 冷启动建档与个人表达风格指纹；④ 3 阶渐进导入与 A/B 对照测试提示词；⑤ 6 维量化评估指标与日常 3 条核心指令；⑥ 全局接入电脑里所有 AI 工具；⑦ 可选进阶：图形化前端参考界面与自建看板 | `S2` PDF 解析（2026-12-16） |
| 提示词全集编号：`prompts/02` = P0–P6（P0 预分档路由 / P1–P4 分载体清洗 / P5 逐字稿原话核对并建议 `locateQuote` 确定性实现 / P6 查重归并与双向关联裁决）；`prompts/03` = P7–P12（个人历程与大事记 + 风格指纹 K-1 原句证据化与 150 字同题盲测 / K-2 五节指纹合成 / K-3 改稿增量进化）；`prompts/04` = P13–P16（双皮肤认知地图 / 深度对话创作 / 会前写前一页弹药简报 / 方案预审官与 A/B/C 答疑守卫）；`prompts/01` = 主库总纲与外部项目桥接协议原文 | `S2` prompts（2026-12-16） |
| `docs/mcp-rest-contract.md`（8,680 字节）定义第二大脑内核 **14 个标准接口**（MCP Tools + REST）：只读 5（`brain_search` / `brain_prepare_materials` / `brain_read` / `brain_pre_brief` / `brain_audit_against_core`）+ 对外答疑守卫 1（`brain_answer_guard`）+ HITL 受控写入/门禁/人审/回滚 4（`brain_propose` / `brain_gatekeeper_check` / `brain_commit_proposal` / `brain_rollback_commit`）+ 多源采集/联邦/遥测运维 4（`brain_harvest_run` / `brain_workspace_manage` / `brain_telemetry_log` / `brain_health_audit`）；声明隐私隔离由「内核代码层强制执行，绝不依赖调用方大模型自觉」 | `S2` mcp-rest-contract（2026-12-16） |
| `docs/web-console-spec.md`（7,518 字节）定义本地 Web 控制台（`127.0.0.1:8787`）双皮肤（暖纸书房 / 夜间黑金）与六大视图（01 系统总览 / 02 待确认收件箱 / 03 重点与项目 / 04 核心认知 / 05 知识库与备料 / 06 连接与技能），要求零外网 CDN、0 硬编码路径 | `S2` web-console-spec（2026-12-16） |
| `templates/demo-vault/` 含 **6 张示范卡**（frameworks 2、concepts 1、cases 1、questions 1、expressions 1）与 1 张坏卡夹具（`raw/_投放箱/demo-bad-card-for-gatekeeper-test.md`），用于门禁自测 | `S2` demo-vault（2026-12-16） |
| 关键词复核：全仓库 md/json 检索 **无 `Hermes` / `卡帕西` / `Karpathy` 命中** → 核验项 17 仍为源文单方说明 | `S2` 全文检索（2026-12-16） |
