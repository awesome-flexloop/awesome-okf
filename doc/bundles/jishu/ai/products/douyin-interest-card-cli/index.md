---
okf_version: "0.2"
type: bundle
title: 抖音兴趣卡 CLI——三方 Agent 本地编辑与沙箱交付教程
description: 基于两份飞书官方文档（私域，flagged）+ 公开 CDN 安装指南 + npm + 本机 0.1.14 实测与随包 skill 交叉核验的兴趣卡产品模型、CLI 架构、生产生命周期、14 类准入治理与 Agent 实操教程。
tags: [抖音, 兴趣卡, interest-card-cli, 个人页作品, AI-Agent, 创作者中心, 沙箱, CLI, 飞书转化, flagged]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
sources:
  - id: feishu-cli-guide
    resource: https://bytedance.larkoffice.com/docx/LWphdTGVDo5O8GxAXHQcgClsnTe
    title: 兴趣卡CLI使用说明与实践案例（字节租户私域，需授权）
    access: private-tenant
    access_time: "2026-12-20"
  - id: feishu-product-intro
    resource: https://bytedance.larkoffice.com/docx/SfRJdFpr0oPE6nxAUoicuFfKnBe
    title: 抖音「兴趣卡」产品介绍（字节租户私域，需授权）
    access: private-tenant
    access_time: "2026-12-20"
  - id: public-install-guide
    resource: https://lf3-static.bytednsdoc.com/obj/eden-cn/nuptubqnuhbo/interest-card-cli-installation-guide.md
    title: 抖音兴趣卡 CLI 安装指南（公开 CDN）
    access_time: "2026-12-20"
  - id: npm-package
    resource: https://www.npmjs.com/package/@open-dy/interest-card-cli
    title: "@open-dy/interest-card-cli（npm beta/latest 0.1.16，采集日）"
    access_time: "2026-12-20"
  - id: local-cli-help
    resource: local://interest-card-cli@0.1.14/--help
    title: 本机 CLI 0.1.14 --version/--help 一手输出
    access_time: "2026-12-20"
  - id: local-skill
    resource: local://~/.trae-cn/skills/douyin-interest-card-cli/SKILL.md
    title: 本机随 CLI 分发的 douyin-interest-card-cli 技能副本
    access_time: "2026-12-20"
---

# 抖音兴趣卡 CLI——三方 Agent 本地编辑与沙箱交付教程

> **类型**：厂商产品 + 开发者 CLI 教程包（两份私域飞书文档转化，经公开源与本机实测交叉核验，**flagged**）
> **信源**：飞书《兴趣卡CLI使用说明与实践案例》《抖音「兴趣卡」产品介绍》（均为字节租户内文档）+ 公开 CDN 安装指南 + npm registry + 本机 `interest-card-cli` 0.1.14 实测 + 随包 skill（采集日 2026-12-20）。完整登记与排除项见 [信源清单](references/source-manifest.md)。
> **证据规模**：99 条编号事实（F-001~F-099），按「飞书原文／公开源核验／本机实测／本机 Skill／本库推断」五层标注。

## 本文概要

抖音兴趣卡是官方的 **AI 生成互动内容体裁**：作品由强制双件「卡面 + 落地页」构成，可在 Feed、搜索、侧边栏三渠道分发；创作者既可以在创作者中心 AI 工坊用对话生产，也可以通过 npm 包 `@open-dy/interest-card-cli` 把工程 `pull` 到本地，用 Trae、豆包工作、DSH、Cursor、Claude Code 等通用 Agent 改代码，再 `push` 回平台沙箱完成校验、截图与真机预览。**CLI 是生产与预检通道，不是发布通道**：最终发布统一在创作者网页完成 [F-001][F-004][F-032][F-084]。

本束回答四个问题：①兴趣卡的产品模型与 14 种玩法是什么；②CLI 如何以「本地编辑 + 远程沙箱」架构工作；③从安装到发布运营的完整生命周期如何走；④平台在主题准入、素材、网络、发布上的治理边界在哪里。

> ⚠️ **合规提示（提交公开仓库前必读）**：两份一手信源是租户内私域飞书文档，目标子模块远端为公开 GitHub。本束已排除内部群 `chat-id`、内部媒体 token 与群聊内容，并以公开源交叉核验，但整束仍为 `status: flagged`；**在信源方/治理方确认前不应提交推送**。详见 [信源清单第 5 节](references/source-manifest.md#5-合规提示提交公开仓库前必读)。

> ⚠️ **时效提示**：采集日本机 CLI 为 **0.1.14**，npm `beta`/`latest` 已为 **0.1.16**；飞书文档无版本日期。实操先 `interest-card-cli upgrade --check`，一切命令以实际 `--help` 与 `data.entrySkill` 为准 [F-053][F-054][F-095]。

## 文档结构

### concepts/ — 核心概念

| 文档 | 主题 |
|------|------|
| [01 产品模型](concepts/01-product-model.md) | 兴趣卡定义、卡面+落地页双件结构、交互边界、14 玩法五簇记忆法、9 鼓励方向、三渠道、收益口径 |
| [02 CLI 与沙箱架构](concepts/02-cli-sandbox-architecture.md) | npm 分发与版本漂移、本地编辑/远程沙箱分离模型、七组命令、skill 体系、登录态 |
| [03 生产生命周期](concepts/03-production-lifecycle.md) | 安装→登录→发现/新建→开发→同步→验收→预览→网页发布→审核数据的全链路 |
| [04 治理边界](concepts/04-governance-boundaries.md) | 14 类禁入与澄清流程、例外、工程禁区、素材/网络/BGM 白名单、发布撤回授权、遥测参数 |

### examples/ — 实操示例

| 文档 | 主题 |
|------|------|
| [01 Agent 快速上手](examples/01-install-and-first-list.md) | 环境、双 registry 安装、授权话术协议、list 编号列表、pull、首次体检、官方三提示词 |
| [02 官方案例流](examples/02-official-case-flows.md) | 小王子优化流与样例/H5 仿照流的图注还原 + 命令级补全（明确标注推断边界） |

### references/ — 参考与台账

| 文档 | 说明 |
|------|------|
| [事实台账 F-001~F-099](references/facts.md) | 五层证据分级的全部编号事实 |
| [信源清单与合规边界](references/source-manifest.md) | 六个信源登记、可复现采集方法、冲突处理、排除清单、公开化建议 |
| [CLI 命令地图](references/command-map.md) | 0.1.14 实测全命令/参数/状态码/最小序列 |

## 三条核心心智模型

1. **双件与手势分层**：卡面（`opencard/`）只做点击类轻互动，落地页（`src/`+`server/`）承接复杂交互与深度信息，二者必选且信息不重复 [F-004][F-005][F-073]。
2. **本地编辑 + 沙箱运行 + 网页发布**：代码在本地改，运行/依赖/浏览器/预览在沙箱，发布动作与审核在创作者网页；CLI 各命令分别对应这三个平面，不能互相替代 [F-093][F-084]。
3. **开放生产工具，保留平台闸门**：无需邀请码即可创建，但主题准入、运行时网络出口、素材托管、模板脚本与发布审核由平台收口；绕过尝试（伪造 URL、第三方 API、WebView 套壳、CLI 强发）都会被规则或 push/审核拦截 [F-097][F-070][F-078]。

## 已知边界与未实测项

- **未执行写操作**：本束制作中未 login、未 list/pull/create/push、未生成或修改任何兴趣卡工程，也未发布；命令行为来自 `--help` 与随包 skill 文本，未做端到端实机验证。
- **版本漂移**：命令地图基于 0.1.14，registry 已为 0.1.16；`publish`/`review`/`data` 等子命令在新版的参数与返回可能变化。
- **私域信源**：14 玩法表、9 方向、发布三开关与两组案例截图来自私域飞书文档；虽与公开安装指南/本机 skill 部分互证，但产品运营口径（尤其「个人页作品」迁移，F-094）仍应以创作者中心当前页面为准。
- **媒体案例未抓取**：优质案例的 14 个内部录屏仅登记分类，未下载、未转写、未入库。
- **移动端未验证**：官方称豆包等工作版移动端 Agent 可安装 CLI，本束无移动端实测 [F-033]。

## 主题关联

- 同目录 AI 产品与终端工具组索引：[`../index.md`](../index.md)
- 同属「平台官方 CLI + Agent skill」形态的相邻产品包，可在同组索引中对照学习其安装/授权/发布边界设计。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
examples/index
references/index
log
```
