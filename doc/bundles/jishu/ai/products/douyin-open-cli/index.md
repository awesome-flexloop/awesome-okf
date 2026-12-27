---
okf_version: "0.2"
type: bundle
title: "抖音开放 CLI 与抖音百宝箱：能力窗口期实测、补位架构与边界"
description: "两篇微信公开文章（元盛达AI 图片消息 + 花叔实测文）经官方安装指南与开源仓库 huashu-douyin-kit 交叉核验的 OKF 教程：六项窗口期能力、12-05 能力回收时间线、三层补位栈、写操作三闸与 92 条事实"
tags: [抖音, douyin-open-cli, huashu-douyin-kit, 豆包, 剪映, CLI, Agent-Skill, 能力窗口期, 博文转化]
generated:
  by: seven-concepts-cmd+wechat-public-okf
  at: "2026-12-27T12:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-27T12:10:00+08:00"
status: draft
stale_after: 2027-01-31
sources:
  - id: src-001
    resource: https://mp.weixin.qq.com/s/eByWcStSfl7nBtIsETAAKA
    title: "元盛达AI：抖音官方开放CLI！豆包+剪映全打通了（2026-12-05 10:55）"
  - id: src-002
    resource: https://mp.weixin.qq.com/s/SYyGSRwaLS8NaNKRSljEyQ
    title: "花叔：抖音Cli发布！疯狂实测后，我给你做了个开源skill！（2026-12-04 14:45）"
  - id: src-003
    resource: https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md
    title: "抖音开放 CLI 安装指南（官方 CDN，采集于 2026-12-27）"
  - id: src-004
    resource: https://github.com/alchaincyf/huashu-douyin-kit
    title: "alchaincyf/huashu-douyin-kit（抖音百宝箱，MIT，采集于 2026-12-27）"
---

# 抖音开放 CLI 与抖音百宝箱：能力窗口期实测、补位架构与边界

> **类型**：工具教程 / 平台 CLI + 开源 Agent Skill 产品解析（含可照做步骤与边界，**draft**）
> **信源**：微信公众号「元盛达AI」图片消息（2026-12-05）+ 公众号「花叔」实测文（2026-12-04）+ 官方 CDN 安装指南 + 开源仓库 `huashu-douyin-kit`（README / SKILL / 经验文件）。采集日 2026-12-27；一条指向同作者长文的链接被环境验证拦截，记为 `not-collected`。
> **证据规模**：**92 条**编号事实（F-001~F-092）；18 项 P0 核验（11✅ / 5⚠️ / 2❌）；4 条勘误（E-1~E-4）；4 条四元组洞察；3 个 L1 模式。
> **时效**：`stale_after: 2027-01-31`——CLI 能力在 24 小时内发生过大范围回收，动态数字与命令请以本机 `--help` 与官方指南最新版为准。

## 本文概要

抖音开放平台在 2026-12-04 前后开放了官方命令行工具 `douyin-open-cli`，扫码登录后 AI 助手可以读观看历史、搜视频、读文稿、翻评论、预演投稿、管理 AI 分身。花叔在同一天发布实测文并开源上层 Skill「抖音百宝箱」（`huashu-douyin-kit`）；元盛达AI 在 12-05 上午发图片帖介绍「豆包 + 剪映 + 抖音 CLI」的短视频流水线。

**但窗口期极短**：花叔仓库的经验文件记录，**2026-12-05 凌晨**起抖音收回大部分能力——1.0.10 删除写操作与搜索，1.0.11 删除历史/点赞/关注/评论列表/`video get`，`video text` 只查自己的视频，分身接口返回 `28001056 该能力API已下线`。当前 CLI 只剩「自己的作品列表与四项互动、自己作品的文稿、收藏夹」，其余玩法靠网页补位与视频理解补位，或已暂停。

本束回答四个问题：①CLI 是什么、怎么装/登录/更新；②两篇文章描述的六项能力与当前现状差多少；③开源 Skill 如何用三层能力栈补位；④哪些边界、合规与隐私问题不能越过。

## 文档结构

### concepts/ — 核心概念与实操

| 文档 | 主题 |
|---|---|
| [00 它是什么](concepts/00-what-is-douyin-open-cli.md) | 定位、术语速查、三平台安装位置、登录/权限/有效期、更新机制（Windows 差异）、渠道参数 |
| [01 能力地图与窗口期](concepts/01-capability-map-and-window.md) | 六项能力、12-04→12-05 时间线、当前三态能力矩阵、报错码速查 |
| [02 抖音百宝箱](concepts/02-huashu-douyin-kit-skill.md) | 三层能力栈、9 个模式、8 个玩法示例、仓库结构、硬规矩、经验回流机制 |
| [03 边界、合规与隐私](concepts/03-boundaries-and-compliance.md) | 问答式能力边界、写操作三闸、授权与撤销、平台条款、隐私与第三方计费 |
| [04 实操与自检](concepts/04-practice-and-self-check.md) | 最短路径、安装/登录命令、能力探针、只读首次调用、故障排查、上线前自检表 |
| [05 可迁移模式](concepts/05-transferable-patterns.md) | 能力窗口期三态核验法、通道-补位-理解三层栈、写操作三闸（L1） |

### references/ — 台账与核验

| 文档 | 说明 |
|---|---|
| [事实索引 F-001~F-092](references/facts.md) | 92 条编号事实（页面事实 / 作者观点 / 官方指南 / 仓库实测） |
| [信源清单与采集边界](references/source-manifest.md) | 四个来源登记、公开性预检、未采集项与停止规则、冲突处理 |
| [核验、勘误与对抗审查](references/verification.md) | P0 核验表、E-1~E-4 勘误、四视角 9 条攻击、G1–G4/V 质量门 |

### 其他

| 文档 | 说明 |
|---|---|
| [知识地图](knowledge-map.md) | 事实层/机制层/迁移层、四条四元组洞察、可复现性两问 |
| [可视化学习站（单文件离线）](visual-wiki.html) | 无外部请求的交互式 HTML：能力筛选矩阵、时间线、工作流、自检清单（localStorage 本地保存） |
| [变更日志](log.md) | 建包与门禁记录 |

## ⚠️ 阅读前必知的三条勘误

1. **E-1 能力已回收**：两篇文章描述的是 **12-04 晚前**的窗口期能力；12-05 凌晨起搜索/评论/观看历史/投稿/AI 分身被收回，元盛达AI 12-05 10:55 的图片帖已滞后于现状 [F-001][F-060][F-070~F-072]。
2. **E-2 「3.8 万字」口径有误**：47 分钟视频实测为 38,586 **字符**（含 15,600 字符截图链接，正文约 2.3 万字符），不是 3.8 万字 [F-005][F-077]。
3. **E-3 豆包 × 剪映插件仅单源**：仅元盛达AI 图片帖提及，指向的同作者长文被环境验证拦截未采集，标 `single-source/flagged` [F-004][F-015]。

（另见 [E-4 「8 个玩法」vs 现行 9 模式](references/verification.md#e-4-8-个玩法vs-现行-9-行玩法表)）

## 三条核心心智模型

1. **能力窗口期**：官方 CLI 的能力集是可回收授权，不是稳定契约；从全量可用到大幅收缩不到 24 小时 [F-016][F-070]。
2. **三层能力栈**：CLI 只读底座（自己的作品/文稿/收藏夹）→ 已登录网页补位（详情/评论/搜索/主页/下载）→ 视频理解（Seed 2.1 lite 读画面与口播）；缺层就明说缺什么 [F-061][F-066]。
3. **写操作三闸**：预演（`--dry-run`）→ 人工确认（`--yes` 不是确认）→ 执行后读回状态（超时不自动重试）[F-054][F-068][F-080]。

## 已知边界与未实测项

- **未实机执行**：本包制作中未安装 CLI、未扫码登录、未执行任何读写命令；命令行为来自官方指南与仓库维护者实测记录。
- **未采集**：元盛达AI 的 6 张图片未 OCR；其指向的同作者长文被微信环境验证拦截（`not-collected`）；花叔文章 20 张图片未逐张解析。
- **同一实测者**：CLI 能力、报错码、脚本行为全部来自花叔本机记录，不构成独立双源；作者个人账号数据不可复现。
- **动态数字**：180 stars、版本 0.0.39/1.0.10/1.0.11、报错码均为采集时点快照；`stale_after` 设为 2027-01-31，到期前复核官方指南与 `experience/经验.md`。
- **非官方关系**：`huashu-douyin-kit` 与抖音无合作关系；本包为知识整理，不构成法律或平台合规意见。

## 主题关联

- 同目录 AI 产品与终端工具组索引：[`../index.md`](../index.md)
- 同属「抖音平台 CLI / Agent 工具」的相邻知识包：[抖音兴趣卡 CLI](../douyin-interest-card-cli/index.md)（另一条抖音官方 CLI：兴趣卡生产与沙箱交付）
- 同属「花叔开源 Skill」的相邻知识包：[huashu-art-motion](../huashu-art-motion/index.md)（纯代码艺术动画 Skill）
- 同属「微信博文核验转化」的相邻知识包：[AI 行业与商业趋势（行业组）](../../../../sheke/industry/index.md)

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
knowledge-map
references/index
log
```
