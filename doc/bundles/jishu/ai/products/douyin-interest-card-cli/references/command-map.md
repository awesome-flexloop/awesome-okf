---
type: Reference
title: "interest-card-cli 命令地图（0.1.14 实测）"
description: "按生命周期分组的全命令/关键参数/退出约定速查，来自 2026-12-20 本机 --help 一手输出；与 npm 最新 0.1.16 可能存在漂移，以实际安装版本为准。"
tags: [CLI, 命令地图, interest-card-cli, 速查]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# interest-card-cli 命令地图（0.1.14 实测）

> 来源：2026-12-20 本机 `interest-card-cli --version` = 0.1.14、`interest-card-cli --help` 全文（F-053~F-066）。
> 同日 npm `beta`/`latest` = 0.1.16（F-054）。**版本漂移时以本机 `--help` 与 `data.entrySkill` 为准。**
> 所有项目命令均可加 `card` 中缀：`interest-card-cli card push` ≡ `interest-card-cli push`；账户/安装类命令保持顶层（F-056）。

## 0. 全局参数

| 参数 | 作用 |
|---|---|
| `-j, --json` | 输出 JSON；`sync` 的同步事件以 NDJSON 走 stderr |
| `--dir <path>` | 指定工程目录（默认当前目录） |
| `--force` | pull 允许非空目录；push 冲突本地优先；answer 重发已答问题 |
| `--conversation-id <id>` | pull 跳过项目选择直接绑定会话；reply/answer 临时指定会话 |
| `--tenant <space>` | create/list/pull/reply/answer 的空间，默认 `ai_ext_personal` |
| `--caller-agent=<name>` / `--caller-model=<model>` | 仅 create/pull/push；等号语法；统计用，缺失只在 stderr 提示（F-090） |

## 1. 安装、登录与版本

```text
npx -y --registry https://registry.npmjs.org/ --@open-dy:registry=https://registry.npmjs.org/ \
  @open-dy/interest-card-cli@beta install --skip-login --json
```

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `install` | `--skip-login`、`--channel <code>` | 全局装 CLI + 全局 skill，随后登录；渠道码仅在安装指南链接含 `?c=` 时追加（F-042） |
| `login` | `--json`、`--wait --link-sent`、`--qr`、`--platform creator`、`--browser-headed` | 创作者中心授权；`awaiting_authorization` 时必须原样转达 `data.userMessage`（F-044） |
| `logout` | — | 清除本机登录态 |
| `upgrade` | `--check` | 更新 CLI 并刷新 skill；开工先 `upgrade --check` |
| `version` | — | 打印版本 |

登录态文件：`~/.douyin-ai-cli/config-creator.json`，与 `douyin-ai-cli` 共用；禁止索取 Cookie（F-047）。

## 2. 项目发现与拉取

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `list` | `--json`、`--keyword`、`--page`、`--page-size`（默认 20） | 按最近更新列出项目；Agent 场景最多展示 10 张给用户（F-049） |
| `pull [url\|id] [dir]` | `--json`、`--force`、`--no-skills`、`--conversation-id` | 下载沙箱卡工程并绑定目录；无项目参数时终端交互选择 |
| `open` | `--print-only` | 浏览器打开项目页；`--print-only` 只输出 URL（个人页作品手机预览用，F-082） |

## 3. 创建与平台 Agent 对话

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `create "<prompt>"` | `--name`、`--no-wait` | 创建并交给平台 Agent 按提示词生成 |
| `create --blank` | `--name`、`--no-wait` | 只复制空模板，供本地 Agent 实现；失败码 `CARD_BLANK_COPY_FAILED`（F-080） |
| `rename --name <name>` | `--project <ref>` | 改创作者中心列表名，1–20 字；**不改**卡面标题（F-080） |
| `reply "<message>"` | `--new-conversation`、`--project`、`--no-wait` | 向平台 Agent 追问/提修改；默认同一会话 |
| `answer --tool-call-id <id> --answers '<json>'` | `--project`、`--force` | 非交互回答平台 Agent 的待决问题（`data.questions`） |
| `skill-event <game-remix\|game-perf>` | `--game-name`、`--source-type`、`--source-url` | 游戏类 skill 遥测事件，无需登录/沙箱 |

## 4. 本地编辑同步与冲突

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `sync` | — | 持续双向同步直到 Ctrl+C；事件 NDJSON 到 stderr |
| `push` | `--message <text>`（≤16 中文字从严，F-059）、`--no-commit`、`--force`、`--json` | 单次同步：本地改动上行、沙箱改动下行后退出 |
| `status` | `--offline` | 查看绑定项目、未同步文件与冲突 |
| `resolve <file>` | `--keep local\|remote` | 对照 `<file>.remote` 合并后标记冲突解决 |
| `transfer-file <local-file>` | `--json` | 工程内素材转存；图片/音视频/字体/GLB，≤10 MiB；非图床（F-077） |

## 5. 沙箱运行、校验与浏览器验收

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `dev [status\|restart\|stop]` | `--no-wait`、`--timeout`（默认 180） | 查看/重启/停止沙箱 dev 服务 |
| `logs` | `--errors`、`--service <name>`、`--lines <n>`（默认 200，上限 2000）、`--grep`、`--all` | 读沙箱 dev 日志（landing/server/opencard）；`data.hint` 提示需 restart（F-087） |
| `verify` | `--full`、`--timeout`（静态 180/全量 300） | 沙箱内兴趣卡检查；失败按 hint 修，勿绕过（F-066） |
| `browser <verb>` | `open`/`close`/`shot`/`snap`/`act`/`read`/`run`；`--area card\|face`、`--page landing`、`--full`、`--target`、`--viewport` | 沙箱浏览器操作与三区域截图；console 用 `browser read console`（F-068） |
| `preview` | `--json`、`--output`、`--timeout 180`、`--no-vconsole` | 构建模式 1 单卡真机预览二维码（抖音 App 扫码） |

## 6. 发布预检、审核与数据（发布动作本身在网页）

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `publish config` | `--name`（4–20，中文按 2 计）、`--summary`（≤120 字符）、`--code-version` | 查看/保存发布表单（名称、介绍、图标） |
| `publish check` | `--code-version`（默认最新） | 预检，含个人页作品适配 |
| `publish submit` | `--code-version` | 本地+沙箱预检；就绪后退出码 `CARD_PUBLISH_WEB_ONLY` 并给 `projectUrl`，去创作者网页完成发布（F-060/F-084） |
| `publish share` | `--output` | 生成抖音内打开正式卡的分享二维码 PNG |
| `review status` | `--watch`、`--poll-interval 15`（最小 5）、`--timeout 1800`、`--limit`（默认 5，最大 20） | 最近提交的审核/发布状态 |
| `review withdraw` | `--version-id`、`--reason` | 撤回审核中版本；须创作者明确同意（F-084） |
| `data metrics` | `--range 1d\|7d\|30d\|180d`、`--start/--end`、`--metrics`、`--trend` | 曝光/点击/落地页等运营数据，北京时间 |

## 7. 依赖与技能管理

| 命令 | 关键参数 | 说明 |
|---|---|---|
| `deps add <pkg...>` / `deps remove <pkg...>` | `--target root\|server\|opencard`、`--dev`、`--no-sync`、`--no-restart`、`--timeout 300` | 沙箱内改依赖，回传 package.json 与 pnpm-lock.yaml 并重启服务（F-062） |
| `deps install` | — | 按锁文件重装（如 push 了 package.json 后） |
| `skills install` | `--agent cursor\|claude\|codex\|trae\|workbuddy`、`--global`、`--from <dir>` | 工程全量技能或全局入口技能 |
| `skills upgrade` / `skills uninstall` | `--global` | 替换/移除 CLI 安装的技能 |

## 8. 关键状态码与错误文本（实测/skill 登记）

| 标识 | 含义与处置 |
|---|---|
| `awaiting_authorization` | 链接授权待确认；原样转达 `data.userMessage`，结束本轮（F-044） |
| `awaiting_scan` | 二维码待扫；发送 `data.qrImagePath` 图片（F-046） |
| `BROWSER_LAUNCH_FAILED` / `PASSPORT_QR_INIT_TIMEOUT` | 本机无法出二维码；回落到链接授权（F-046） |
| `CARD_BLANK_COPY_FAILED` | 空白模板复制失败；勿 pull/reply，数分钟后重试 `create --blank`（F-080） |
| `CARD_SANDBOX_UNAVAILABLE` | 沙箱不可用/休眠唤醒中；等约 1 分钟重试（F-067） |
| `CARD_PUBLISH_WEB_ONLY` | CLI 预检完成，发布必须在创作者网页完成，附 `projectUrl`（F-084） |
| `CARD_CONVERSATION_FORBIDDEN` | 新建会话被平台拒绝；用 `.dycard/project.json` 原 conversationId 切回（F-083） |
| `data.status = seeded/finished/needs_input/needs_web` | 平台 Agent 对话状态；`needs_input` 走 answer，`needs_web` 走 open/链接（F-083） |

## 9. 最小命令序列（本地编辑流）

```text
# 一次性安装与登录（详见 examples/01-install-and-first-list.md）
npx -y --registry https://registry.npmjs.org/ --@open-dy:registry=https://registry.npmjs.org/ \
  @open-dy/interest-card-cli@beta install --skip-login --json
interest-card-cli login --json

# 首次进入
interest-card-cli list --json
interest-card-cli pull <id> ./my-card --json
cd my-card
interest-card-cli skills install --agent trae      # 若 pull 未自动装入

# 新建（可选；已有卡则跳过 create/rename）
interest-card-cli create --blank --json
interest-card-cli pull <newId> ./new-card --json
interest-card-cli rename --name "今日灵感签" --json

# 编辑—同步—验收—预览
interest-card-cli push --message "首版卡面与落地页" --json
interest-card-cli status --json
interest-card-cli verify --full --json
interest-card-cli browser snap --area card --name card --json
interest-card-cli browser snap --area face --name face --json
interest-card-cli browser snap --page landing --full --name landing --json
interest-card-cli preview --json

# 发布预检（最终发布在网页）
interest-card-cli publish submit --json
interest-card-cli review status --watch --json
interest-card-cli data metrics --range 7d --json
```
