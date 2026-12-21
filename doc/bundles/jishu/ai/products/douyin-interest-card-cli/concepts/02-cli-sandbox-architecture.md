---
type: Concept
title: "CLI 与本地—沙箱分离架构"
description: "interest-card-cli 的定位、npm 分发与版本漂移、本地编辑/远程沙箱执行模型、命令分组、skill 体系与登录态。"
tags: [CLI, 沙箱架构, npm, skill 体系, 登录态, 版本漂移]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# CLI 与本地—沙箱分离架构

## CLI 是什么

`interest-card-cli` 是抖音兴趣卡领域的命令行工具，npm 包名 [`@open-dy/interest-card-cli`](https://www.npmjs.com/package/@open-dy/interest-card-cli)，通过 `@beta` dist-tag 分发；它把「拉取平台工程 → 本地 Agent 改代码 → 同步回沙箱 → 校验/预览 → 网页发布」串成命令通道 [F-025][F-040]。它支持豆包工作、Trae、DSH、Cursor、Claude Code、Codex、WorkBuddy 等通用 Agent——官方 FAQ 的口径是「通用 Agent 平台均支持」，创建无需邀请码 [F-030][F-031]。

## 核心架构：本地编辑，沙箱运行

```mermaid
flowchart TB
    subgraph Local[本机 · Agent 工作区]
        A1[兴趣卡工程目录<br/>opencard/src · src · server]
        A2[interest-card-cli]
        A3[兴趣卡 skills<br/>随 pull 装入工程]
    end
    subgraph Cloud[抖音平台沙箱 · 约闲置1小时休眠]
        B1[卡工程与 git 版本]
        B2[dev server: landing/server/opencard]
        B3[浏览器/截图/verify/预览构建]
        B4[素材转存与内容审核]
    end
    subgraph Web[创作者中心网页]
        C1[AI 工坊/项目页]
        C2[发布配置与审核状态]
        C3[个人页作品发布]
    end
    A1 <-->|pull/push/sync/resolve| A2
    A3 --> A1
    A2 <-->|JSON/NDJSON over 授权通道| B1
    A2 -->|browser/verify/preview/transfer-file| B3
    B2 --> B3
    B4 --> B1
    A2 -->|publish submit 预检| C2
    C1 --> C3
    B1 --> C1
```

这是本束的推断性架构定性：CLI 既不连接自建服务器，也不是纯本地构建器，而是「**本地编辑 + 远程沙箱执行**」的分离式开发环境 [F-093]。关键推论：

1. **运行时不在本机**：dev server、依赖安装、浏览器渲染、截图、预览二维码构建都在沙箱；本地不装项目依赖、不跑 `pnpm dev`/`pnpm verify` [F-062][F-088]。
2. **同步是显式动作**：`pull` 下载并绑定目录，`push` 单次双向同步，`sync` 持续同步；冲突以 `<file>.remote` + `resolve` 解决 [F-050][F-085]。
3. **沙箱会休眠**：闲置约 1 小时后休眠，命令自动唤醒，首条命令可能多等几十秒；`CARD_SANDBOX_UNAVAILABLE` 时等一分钟重试 [F-067]。
4. **发布不在 CLI**：CLI 只做预检与发布后管理，最终发布在创作者网页（详见[生命周期](03-production-lifecycle.md)）[F-084]。

## 命令分组总览

0.1.14 实测命令可按生命周期分为七组（逐参数见 [命令地图](../references/command-map.md)）[F-055]：

| 组 | 代表命令 |
|---|---|
| 账号与安装 | `install`、`login/logout`、`upgrade`、`version` |
| 发现与拉取 | `list`、`pull`、`open` |
| 创建与平台 Agent | `create`、`rename`、`reply`、`answer`、`skill-event` |
| 同步与冲突 | `sync`、`push`、`status`、`resolve`、`transfer-file` |
| 运行与验收 | `dev`、`logs`、`verify`、`browser`、`preview` |
| 发布与运营 | `publish config/check/submit/share`、`review status/withdraw`、`data metrics` |
| 工程能力管理 | `deps add/remove/install`、`skills install/upgrade/uninstall` |

项目命令均支持 `card` 中缀（`interest-card-cli card push`），账户类命令保持顶层 [F-056]。

## Skill 体系：CLI 是通道，Skill 是作业规范

CLI 安装时会通过 `npx skills` 把兴趣卡技能装入检测到的本机 Agent（`~/.agents/skills/` 或宿主专属技能目录）；全局只装入口技能 `douyin-interest-card-cli`（安装返回的 `data.entrySkill`），其余细分技能在 `pull` 时装入每个工程目录，也可用 `skills install --agent <name>` 手动安装 [F-041][F-048][F-063]。

因此在 Agent 中使用时存在两层事实来源：

- **CLI `--help`/JSON 返回**：命令是否存在、参数与状态码的机器面事实（本束命令地图的依据）。
- **入口 skill 与工程内 skills**：主题准入、文件分区、验收审美、发布边界等作业纪律（本束治理篇的依据）。

skill 随 CLI 版本分发，可用 `skills upgrade` 替换；这也是版本漂移时必须以本机副本为准的原因之一 [F-095]。

## 登录态模型

- 登录走抖音创作者中心 OAuth 式授权：`login --json` 立即返回 `data.userMessage`（含 `https://creator.douyin.com/` 授权链接与约 10 分钟有效期），CLI 不自行开浏览器；`--qr` 提供抖音 App 扫码兜底 [F-044][F-046]。
- 登录态与 `douyin-ai-cli` 共用同一配置文件 `~/.douyin-ai-cli/config-creator.json`，旧 CLI 登录过即免登 [F-047][F-064]。
- 安全红线：**禁止读取、拼接或向用户索要 Cookie**；授权链接只能作为本轮最终回复原文发出（中途说明会被压缩导致链接丢失）[F-044][F-047]。

## 版本漂移：使用本束前的第一检查

2026-12-20 实测本机为 0.1.14，而 npm `beta`/`latest` 均为 0.1.16 [F-053][F-054]。官方安装命令固定走 `@beta` 渠道 [F-040]，因此：

1. 开工先执行 `interest-card-cli upgrade --check`（skill 要求），必要时 `upgrade` 后重取 `--help` 与 entrySkill；
2. 本束的命令名与状态码在 0.1.14 上一手验证，更高版本若有出入以 `--help` 为准；
3. 飞书文档本身无版本号与更新日期，其描述（尤其发布流程）可能早于当前 CLI/网页形态，冲突处理见[信源清单](../references/source-manifest.md)第 3 节与 F-094。
