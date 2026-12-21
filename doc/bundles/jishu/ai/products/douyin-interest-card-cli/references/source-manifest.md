---
type: Reference
title: "信源清单、采集方法与合规边界"
description: "两份私域飞书文档、公开 CDN 安装指南、npm registry、本机 CLI 实测与随包 skill 的来源登记、采集时间、可信度分层与排除项。"
tags: [信源台账,  provenance, 合规, 飞书, npm]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# 信源清单、采集方法与合规边界

本束遵循 OKF v0.2 的 `sources` 溯源要求。事实级逐条归因见 [facts.md](facts.md)。

## 1. 信源登记表

| ID | 信源 | 定位 | 访问性质 | 采集日期 | 在本束中的角色 |
|---|---|---|---|---|---|
| S1 | [《兴趣卡CLI使用说明与实践案例》](https://bytedance.larkoffice.com/docx/LWphdTGVDo5O8GxAXHQcgClsnTe) | 飞书 docx `LWphdTGVDo5O8GxAXHQcgClsnTe` | **字节租户私域**，需飞书授权 | 2026-12-20 | CLI 定位、适用场景、FAQ、官方提示词、案例结构 |
| S2 | [《抖音「兴趣卡」产品介绍》](https://bytedance.larkoffice.com/docx/SfRJdFpr0oPE6nxAUoicuFfKnBe) | 飞书 docx `SfRJdFpr0oPE6nxAUoicuFfKnBe` | **字节租户私域**，需飞书授权 | 2026-12-20 | 产品定义、卡面/落地页、14 玩法、9 方向、渠道、收益、发布流程 |
| S3 | [《抖音兴趣卡 CLI 安装指南》](https://lf3-static.bytednsdoc.com/obj/eden-cn/nuptubqnuhbo/interest-card-cli-installation-guide.md) | 字节公开 CDN（`lf3-static.bytednsdoc.com`），S1 中以 `?c=doc` 渠道参数引用 | 匿名公开可读 | 2026-12-20 | 环境要求、安装/登录/首次 list/pull 标准引导 |
| S4 | [npm 包 `@open-dy/interest-card-cli`](https://www.npmjs.com/package/@open-dy/interest-card-cli) | npm registry 元数据与 readme | 公开 | 2026-12-20 | 包名、beta 安装命令、常用命令、版本核对（beta/latest = 0.1.16） |
| S5 | 本机 `interest-card-cli` 0.1.14 实测 | `--version`、`--help` 全量输出 | 本机一手运行证据 | 2026-12-20 | 命令树、参数、默认值、退出码/错误码文本 |
| S6 | 本机随 CLI 分发的 `douyin-interest-card-cli` 技能 | 用户级 skill 目录 `~/.trae-cn/skills/douyin-interest-card-cli/SKILL.md`（与 S3 所述 `~/.agents/skills/` 为同一技能体系在不同宿主的安装位置） | 本机安装副本（CLI 分发物） | 2026-12-20 | 工程结构、准入 14 类、验收闭环、发布边界、素材与网络白名单 |

## 2. 采集方法（可复现）

1. S1/S2 通过飞书命令行以用户身份导出：`lark-cli docs +fetch --doc <飞书 URL> --doc-format markdown --as user`，正文位于返回 JSON 的 `data.document.content`；导出内容含飞书专有的 `<callout>`、`<cite>`、`<chat_card>`、`[图: ...]`、`[视频: ...]` 标签，本束在转化时将其清洗为 Markdown 并**保留语义但不复制媒体标识**。
2. S3 直接 HTTP GET 公开 CDN 的 Markdown 原文。
3. S4 通过 `npm view @open-dy/interest-card-cli` 与 `npm view @open-dy/interest-card-cli readme` 取得版本标签与 readme。
4. S5 在 Windows + PowerShell 环境执行 `interest-card-cli --version` 与 `interest-card-cli --help`，原样记录命令树；未执行任何需要登录或产生写操作的命令（未 login、未 list、未 pull、未 create、未 push、未 publish）。
5. S6 由文件读取工具直接读取本机 skill 全文；该文件会随 `skills upgrade` 变化，本束记录的是 2026-12-20 本机副本状态。

## 3. 证据分层与冲突处理

- 产品机制与官方口径以 S1/S2 为一手来源；操作步骤以 S3/S5/S6 为一手来源；公开可核验性以 S3/S4 为准。
- 当 S1/S2（私域、无版本日期）与 S5/S6（本机、版本明确）口径不一致时（典型：发布主体「兴趣卡三场景」vs「个人页作品 `cardType: post`」，见 F-094），本束**并列登记而非强行统一**，并提示以创作者中心网页当前表单与实际安装版本为准。
- 凡本库自己的归纳均显式标【推断】（F-093~F-097），不冒充任一信源原文。

## 4. 明确排除的内容（防泄露清单）

以下内容出现在采集过程中，但**不进入本知识包任何文件**：

1. S1 末尾官方讨论群的 `chat-id`（内部技术标识）与群卡片可点击链接；仅保留「存在官方讨论群」的事实（F-034）。
2. S2 优质案例表中的全部内部录屏文件名（形如 `20261109161714_rec_.mp4`）与飞书媒体 token；仅保留案例分类与玩法名称。
3. S2 中飞书文档互引的内部 docx token 之外的评论、批注、协作者信息（采集范围仅正文）。
4. 任何登录 Cookie、授权 token、`~/.douyin-ai-cli/config-creator.json` 内容、二维码图片与 `data.qrImagePath` 本机路径。
5. 采集中间产物（原始 JSON、清洗脚本）保留在本地临时工作区，按 SpecWeave 临时依赖规则不入库，也不作为本束长期引用目标。

## 5. 合规提示（提交公开仓库前必读）

- S1/S2 为字节跳动租户内受控文档，访问权限不等于再发布权限；本束虽仅做机制与流程的转述并叠加公开源交叉核验，但整束仍标记 `status: flagged`。
- 目标位置 `projects/awesome-okf-xs` 是公开 GitHub 仓库（`git@github.com:awesome-flexloop/awesome-okf.git`）的子模块工作区。**在信源方或仓库治理方确认私域内容可转化公开前，本束应保留在工作树，不提交、不推送。**
- 若需彻底公开化，建议的替代路径是：以 S3（公开安装指南）、S4（公开 npm）、S5/S6（用户本机合法安装的 CLI 与其分发 skill）为唯一信源重写产品概念部分，并删除对 S1/S2 URL 的引用；S2 中独有的 14 玩法表与 9 鼓励方向在公开页面（创作者中心/抖音官方帮助中心）找到对应公开出处后再降级 flag。
