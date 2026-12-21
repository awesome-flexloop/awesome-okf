---
type: Concept
title: "端到端生产生命周期"
description: "从安装、登录、发现/新建、改名、开发、同步、验收、预览到网页发布与运营数据的完整阶段、命令与交接物。"
tags: [生命周期, 工作流, 发布, 预览, 验收, interest-card-cli]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# 端到端生产生命周期

本篇把散落在安装指南、CLI help 与本机 skill 中的流程串成一条主链。可照做的命令序列见 [Agent 快速上手](../examples/01-install-and-first-list.md) 与[官方案例流](../examples/02-official-case-flows.md)。

## 阶段总览

```mermaid
flowchart LR
    S0[0 安装] --> S1[1 登录授权]
    S1 --> S2{2 已有还是新建}
    S2 -->|已有| S3[3 list 选择 + pull]
    S2 -->|新建| N1[create --blank] --> N2[pull] --> N3[rename + 卡面标题]
    N3 --> S4
    S3 --> S4[4 本地开发]
    S4 --> S5[5 push/status 同步]
    S5 --> S6[6 verify + browser 三截图 + 审美评分]
    S6 -->|不通过| S4
    S6 --> S7[7 preview 真机预览]
    S7 --> S8[8 publish 预检]
    S8 --> S9[9 创作者网页发布/审核]
    S9 --> S10[10 review/data 运营]
```

## 阶段 0：安装（Node 22+ 与双 registry）

环境要求 Node.js ≥ 22（自带 npm/npx），可访问 npm 官方源。官方一行命令（`--skip-login` 先装后登，两个 registry 参数都不能省，防止 `.npmrc` 镜像把 `@open-dy` 指向旧版）[F-039][F-040]：

```bash
npx -y --registry https://registry.npmjs.org/ \
  --@open-dy:registry=https://registry.npmjs.org/ \
  @open-dy/interest-card-cli@beta install --skip-login --json
```

返回 `ok:true` 后记录 `data.cli.version`、`data.skills.agents` 与 `data.entrySkill`；若 `ok:false` 且带 `error.details.installCommand`（常见于无全局安装权限），把该命令原样交用户在自己的终端执行后重跑 [F-041][F-043]。仅当安装指南链接带 `?c=<码>` 时追加 `--channel <码>`，不得编造渠道码 [F-042]。

## 阶段 1：登录授权（链接优先，二维码按需）

执行 `interest-card-cli login --json`：

- 已登录：直接返回成功 [F-047]。
- `awaiting_authorization`：把 `data.userMessage` **原文**作为本轮最终回复（含完整授权链接与 `expiresAtText`，约 10 分钟有效），不要概括、不要在中途说明里贴链接；支持后台唤醒的命令工具可改用 `login --wait --link-sent` 后台挂起并立即结束本轮，否则等用户确认后再执行一次 `login --json` [F-044][F-045]。
- 用户明确要求扫码时才用 `login --qr --json`，并发送 `data.qrImagePath` 图片；出码失败（`BROWSER_LAUNCH_FAILED`/`PASSPORT_QR_INIT_TIMEOUT`）回落链接授权 [F-046]。

## 阶段 2：发现项目或新建空卡

### 2a. 已有项目：先 list，不代选

登录后立即 `list --json`。把最近项目（**最多 10 个**）以正文 Markdown 编号列表发给用户，每行形如 `1. ［项目名称］（项目 url）（updatedAtText）`（名称本身渲染为可点击链接），**不要放进代码块**（链接不可点、长链接折行），不替用户选择、不提前 pull [F-049]。选定后 `pull <id> ./<拼音或英文目录> --json`，目录已存在就换名 [F-050]。列表为空时引导创作者中心建卡入口 [F-051]。

### 2b. 新建：空白模板流（不要用一句话直接生成）

本机 skill 要求本地 Agent 生产时走空白模板，而非 `create "<需求>"`（后者把需求交给平台 Agent）[F-058][F-080]：

1. `create --blank --json`（不传需求描述）；`CARD_BLANK_COPY_FAILED` 时不要 pull、不要 reply，几分钟后重试，遗留空项目可在网页删除。
2. `pull <projectId> <新目录> --json`。
3. **写任何代码前**立刻 `rename --name "<1–20 字中文名>"`，不得保留「空白兴趣卡」「CLI」占位名；返回 `nameError` 也要先改名。
4. 同步改 `feed/feed-card.json` 的 `RecommendReasonPrefix`（2–4 字）+ `RecommendReasonSuffix`（2–6 字，拼接 4–10 字、仅中英文数字）与 `PlanName`。注意 `rename` 只改列表名，卡面顶部标题由这两个字段决定。
5. 外场新建默认按「个人页作品」适配：`config/card-routing.json` 顶层补 `"cardType": "post"` 后 push [F-081]。

## 阶段 3：本地开发（在治理边界内）

- 卡面只写 `opencard/src/`，落地页写 `src/`、`server/`；视觉以工程 `DESIGN.md` 为准 [F-073]。
- 禁 WebView/iframe；禁改 `scripts/`、`server/scripts/` 模板脚本（push 会拒）；禁本地装依赖，依赖走 `deps add/remove`；禁跑工程自带的 install/dev/verify 脚本 [F-074][F-075][F-088]。
- 素材先放工程内 `.tmp/`，再 `transfer-file` 转存（≤10 MiB、白名单扩展名、仅本工程使用）；运行时资源只能用转存地址、平台曲库地址或既有平台 URL [F-076][F-077]。
- 运行时只调本工程 `server/` 与平台 SDK，不请求第三方外网 API；外部数据用静态数据/项目数据库兜底 [F-078]。
- BGM 只在 `feed-card.json` 的 `BgMusicUrl` + `BgmConfig` 配置，由宿主播放 [F-079]。
- 与平台 Agent 协作（封面等本地做不了的事）用 `reply`/`answer`，状态机为 `seeded/finished/needs_input/needs_web`；封面必须交平台生成 [F-082][F-083]。

## 阶段 4：同步与冲突

`push --message "≤16 中文字摘要" --json` 做单次双向同步（help 上限 20 chars，skill 从严要求 16 中文字）[F-059]。随后 `status` 检查冲突；有冲突时读 `<file>.remote`，人工合并后 `resolve <file> --keep local|remote` [F-085]。长时间编辑可用 `sync` 持续同步 [F-055]。

## 阶段 5：验收闭环（未看图不算完成）

1. `verify`（必要时 `--full` 带运行时检查）；失败按 stdout/stderr 的 hint 修，不绕过 [F-066]。
2. `browser` 截三张证据图并**实际打开 PNG 查看**：卡片 `375x812`、卡面 `343x436`、落地页（可 `--full` 长图）[F-068]。
3. `browser read console` 检查 console error [F-086]。
4. 按七项审美维度打分（主视觉、主题氛围、背景利用、层次质感、文字处理、交互反馈、记忆点，各 1–5），任一 <4 分返工，同一处最多 3 轮 [F-069]。
5. 异常排查用 `logs --errors [--service ...] [--grep ...]`；日志提示属于旧运行时先 `dev restart` [F-087]。

## 阶段 6：真机预览

`preview --json` 在沙箱构建模式 1 单卡预览二维码（默认 `.dycard/preview/card-preview-qr.png`，180 秒超时，默认带 vConsole），用抖音 App 扫码 [F-065]。个人页作品的真机效果不支持该预览模式，用 `open --print-only` 取项目链接后在手机端网页扫码 [F-082]。

## 阶段 7：发布预检 → 网页发布（CLI 的硬边界）

```mermaid
sequenceDiagram
    participant A as Agent/CLI
    participant W as 创作者中心网页
    participant R as 平台审核
    A->>A: publish config（名称4-20/简介≤120）
    A->>A: publish check / publish submit 预检
    A-->>W: CARD_PUBLISH_WEB_ONLY + projectUrl
    W->>W: 确认卡面+落地页预览，填名称/介绍
    W->>W: 配置侧边栏/Feed(建议开)/搜索三开关
    W->>R: 确认发布
    R-->>W: 各场景审核状态/驳回理由
    A->>R: review status --watch
    A->>A: data metrics 看曝光/点击/落地页
```

- `publish submit` 通过后只返回 `CARD_PUBLISH_WEB_ONLY` 与 `projectUrl`；**首次发布与更新发布都必须在创作者中心网页以个人页作品完成**，CLI 不能发布 [F-032][F-060][F-084]。
- 网页发布要素：AI 工坊确认预览 → 右上角【发布】或预览页【发布 tab】→ 名称与介绍 → 三场景开关（侧边栏/Feed 建议开/搜索）→【确认发布】等审核；发布配置页与发布结果页可查各场景状态和驳回理由 [F-035][F-036][F-037][F-038]。
- 发布后：`review status --watch` 跟踪审核（撤回 `review withdraw` 必须先征得创作者明确同意）；`publish share` 生成抖音内打开的分享二维码；`data metrics --range 7d` 等查看曝光、点击、落地页数据 [F-061][F-084]。

## 两个官方实践案例的流程骨架

飞书文档给出的案例可抽象为两条可复用流，完整拆解见 [02-official-case-flows.md](../examples/02-official-case-flows.md)：

1. **优化已有卡（小王子案例）**：Agent 改代码 → 调度平台生成素材 → 完成总结 → 平台模拟器查看效果 [F-029]。
2. **仿照生成（录屏/H5 案例）**：提供样例 → 仿照生成 H5 → 提供 H5 生成兴趣卡 → 创作者中心查看 [F-029]。
