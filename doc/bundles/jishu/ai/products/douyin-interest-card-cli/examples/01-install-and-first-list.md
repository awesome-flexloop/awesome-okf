---
type: Tutorial
title: "Agent 快速上手：安装、登录与首次拉卡"
description: "面向在 Trae/豆包工作/DSH 等 Agent 中首次使用兴趣卡 CLI 的完整操作脚本：环境检查、安装、授权话术、list 选择、pull 与首轮验收。"
tags: [教程, 安装, 登录, list, pull, 首次使用]
generated:
  by: trae-solo-agent
  at: "2026-12-20"
status: flagged
stale_after: "2027-03-20"
---

# Agent 快速上手：安装、登录与首次拉卡

> 适用：在通用 AI Agent（Trae、豆包工作、DSH、Cursor、Claude Code 等）中首次接入 `interest-card-cli`。
> 命令依据 2026-12-20 公开安装指南与本机 0.1.14 实测；版本差异先看 [命令地图](../references/command-map.md)。

## 前置检查

- Node.js **22 及以上**，自带 npm/npx；在终端执行 `node -v` 确认 [F-039]。
- 网络可访问 `registry.npmjs.org`；在沙箱化 Agent 中执行联网命令遇拦截时，需要用户在授权弹窗允许。
- 准备一个**实名抖音账号**，授权时在浏览器中保持登录抖音创作者中心 [F-021][F-044]。

## 第 1 步：安装（双 registry 参数不可省）

```powershell
npx -y --registry https://registry.npmjs.org/ --@open-dy:registry=https://registry.npmjs.org/ @open-dy/interest-card-cli@beta install --skip-login --json
```

成功判据：JSON 中 `ok: true`；记录三个字段 [F-041]：

- `data.cli.version`：实际安装版本（本束采集时 npm 为 0.1.16，本机已装为 0.1.14）；
- `data.skills.agents`：实际装入技能的 Agent 列表（只包含检测到的宿主，可能比文档列举的少）；
- `data.entrySkill`：入口技能绝对路径，例如 `C:\Users\<用户>\.trae-cn\skills\douyin-interest-card-cli\SKILL.md` 或 `~/.agents/skills/douyin-interest-card-cli/SKILL.md`。

异常分支 [F-043]：

- `ok:false` 且存在 `error.details.installCommand`：把其中命令**原样**发给用户，在用户自己的终端执行；完成后回到本步重跑安装命令。
- 安装指南 URL 末尾若有 `?c=<渠道码>`，才在命令末尾追加 `--channel <渠道码>`；没有就不加，更不能猜测 [F-042]。

## 第 2 步：登录授权（严格照做的交互协议）

执行：

```powershell
interest-card-cli login --json
```

按返回分别处理 [F-044~F-047]：

| 返回 | Agent 动作 |
|---|---|
| 直接 `ok:true`，无 awaiting 状态 | 已登录（可能复用 `douyin-ai-cli` 的 `~/.douyin-ai-cli/config-creator.json`），进入第 3 步 |
| `status:"awaiting_authorization"` | 把 `data.userMessage` **一字不改**作为本轮最终回复（其中有 `https://creator.douyin.com/...` 完整链接），并用中文提示链接约 10 分钟有效；不要只说「请点击授权链接」 |
| 用户明确要求扫码 | 改执行 `interest-card-cli login --qr --json`，把 `data.qrImagePath` 指向的 PNG 作为图片发给用户，告知 `data.expiresAtText`；出码失败则回到链接方式 |

等待方式二选一 [F-045]：

1. **支持后台命令并在退出时自动唤醒**：后台运行 `interest-card-cli login --wait --link-sent --json`，立刻以 `data.userMessage` 结束本轮；用户确认/拒绝后由命令退出唤醒。
2. **不支持或不确定**：不要运行 `--wait`、不要前台轮询。以 `data.userMessage` 结束本轮；用户回复「已授权」后，重新执行一次 `interest-card-cli login --json` 验证。

安全红线：不读取、不拼接、不索要 Cookie 或 `config-creator.json` 内容 [F-047]。

## 第 3 步：读取入口技能

无需重启 Agent。用文件读取工具打开 `data.entrySkill` 并完整遵循；它包含主题准入、工程结构、验收与发布纪律。全局只装入口技能，工程级技能在 `pull` 时进入项目目录 [F-048]。

## 第 4 步：列出项目并让用户选择

直接执行（不需要等用户再下指令）：

```powershell
interest-card-cli list --json
```

- `data.projects` 非空：把最近更新的项目整理成**正文普通 Markdown 编号列表**（最多 10 条，不放代码块、不把 URL 另起一行）[F-049]：

```markdown
1. [今日灵感签](https://creator.douyin.com/...)（2026-12-19 21:08）
2. [周末去哪儿测](https://creator.douyin.com/...)（2026-12-18 10:32）
```

  然后询问要协作哪一张；**不要替用户选择，也不要提前 pull**。名称对不上时用 `interest-card-cli list --keyword <名称> --json` 或 `--page/--page-size` 翻页 [F-052]。

- 列表为空：把创作者中心建卡入口发给用户，请其先在网页建卡：

  `https://creator.douyin.com/creator-micro/ai-application/creator?_withType=true&space=%22ai_ext_personal%22`

  用户建好回来后重新 `list` [F-051]。

## 第 5 步：拉取并进入工程

```powershell
interest-card-cli pull <选中项 id> ./<英文或拼音目录名> --json
```

- 目录已存在则换一个名字（或经用户确认后用 `--force`）[F-050][F-057]。
- 成功后记录 `data.dir`，后续命令用 `--dir <data.dir>` 或先 `cd` 进入。
- `pull` 默认把工程级兴趣卡技能装入该目录；若曾用 `--no-skills`，执行 `interest-card-cli skills install --agent trae`（按实际宿主选 `cursor|claude|codex|trae|workbuddy`）[F-063]。
- 建议在 create/pull/push 上附带统计参数（等号语法，模型不确定就省略模型）[F-090]：

```powershell
interest-card-cli pull <id> ./my-card --caller-agent=trae --caller-model=<你的模型标识> --json
```

## 第 6 步：首次体检与预览

进入工程后建议顺序（只读为主，不会发布）：

```powershell
interest-card-cli status --json
interest-card-cli verify --json
interest-card-cli preview --json
```

- `status` 看绑定信息与未同步文件；`verify` 跑沙箱静态检查（需要运行时检查加 `--full`）；`preview` 产出单卡真机预览二维码 PNG，用抖音 App 扫码 [F-065][F-066]。
- 若要改代码，先读工程内 `DESIGN.md` 与入口 skill 的工程分区规则，再按[生命周期](../concepts/03-production-lifecycle.md)阶段 3–6 执行。
- 任何阶段都**不要**向用户声称「已发布」：CLI 不具备发布能力，发布必须回创作者网页 [F-032][F-084]。

## 官方三句开箱提示词

安装完成后，官方推荐直接对 Agent 说 [F-029]：

1. `把我的兴趣卡列表拉出来`
2. `${项目链接}，帮我把这张兴趣卡的封面修改得更吸引用户点击`
3. `帮我按照这个录屏生成一张同类型兴趣卡`

第 2 句对应「优化已有卡」流，第 3 句对应「仿照生成」流，拆解见下一篇。
