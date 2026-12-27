---
type: concept
title: "实操与自检：从安装到第一次只读调用"
description: "按官方安装指南的最短路径、能力探针（先 --help 再实调一次）、只读优先、故障排查与上线前自检表"
tags: [practice, checklist, troubleshooting, douyin-open-cli, capability-probe]
status: draft
stale_after: 2027-01-31
generated:
  by: seven-concepts-cmd+wechat-public-okf
  at: "2026-12-27T12:00:00+08:00"
sources:
  - id: src-002
    resource: https://mp.weixin.qq.com/s/SYyGSRwaLS8NaNKRSljEyQ
    title: "花叔：抖音Cli发布！疯狂实测后，我给你做了个开源skill！"
  - id: src-003
    resource: https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md
    title: "抖音开放 CLI 安装指南（官方 CDN）"
  - id: src-004
    resource: https://github.com/alchaincyf/huashu-douyin-kit
    title: "alchaincyf/huashu-douyin-kit（抖音百宝箱）"
---

# 实操与自检：从安装到第一次只读调用

> ⚠️ **本包未在本机执行以下命令**（未安装、未扫码、未写操作）。以下步骤来自官方安装指南 [src-003] 与仓库文档 [src-004]，执行前请以你本机 `--help` 与官方指南最新版为准。

## 0. 先选最短路径

| 你的目标 | 最少需要 | 说明 |
|---|---|---|
| 只看自己的作品与收藏 | CLI + 扫码登录 | 第一层能力 [F-066][F-071] |
| 拆解/分析别人的视频 | CLI + 已登录浏览器 + 火山方舟 Key + ffmpeg | 需要网页补位 + 视频理解 [F-061][F-063][F-084][F-085] |
| 只想看看热点 | CLI + 已登录浏览器 | 网页搜索补位 [F-066] |
| 照妖镜 / 自动分身 | — | 当前不可用（观看历史读不到 / 接口下线）[F-062][F-072] |

## 1. 安装（按平台二选一）

**macOS / Linux**（官方指南命令）：

```sh
tmp_dir="$(mktemp -d)"
curl --fail --location --proto '=https' --proto-redir '=https' \
  'https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/install.sh' \
  --output "$tmp_dir/install.sh" &&
sh "$tmp_dir/install.sh"
```

默认 CLI 在 `~/.local/bin/douyin-open-cli`，Skill 在 `~/.agents/skills/douyin-open-cli/`；找不到命令时把 `~/.local/bin` 加入 PATH [F-050]。

**Windows**（官方指南命令，PowerShell 5.1 / 7）：

```powershell
$installer = Join-Path $env:TEMP "douyin-open-cli-install.ps1"
Invoke-WebRequest -UseBasicParsing `
  "https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/install.ps1" `
  -OutFile $installer
# 确认脚本内容和来源后执行：
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $installer -AddToPath
```

默认 CLI 在 `%LOCALAPPDATA%\douyin-open-cli\bin\douyin-open-cli.exe`，Skill 在 `%USERPROFILE%\.agents\skills\douyin-open-cli/`；无需管理员权限或 Node.js [F-051]。

## 2. 扫码登录

```sh
douyin-open-cli auth login
```

Agent 非阻塞流程（官方指南）：

```sh
douyin-open-cli auth login --begin
# 把返回的 qr_image_path（PNG）展示给用户，用户确认扫码后：
douyin-open-cli auth login --complete
# 若仍返回 pending，按 retry_after_seconds 等待后再检查
```

- 登录会申请本版本的全部默认权限 [F-053]；有效期 1 天，过期重扫 [F-074]。
- `auth status` 显示 expired 时业务命令仍可能自动续期成功，不要只凭 status 判定掉线 [F-073]。

## 3. 能力探针（本包最重要的实操步骤）

**命令在 ≠ 接口可用** [F-072]。任何自动化前，先做三步探针：

```sh
# ① 版本：确认 CLI 当前版本（自动升级可能已改变命令集）
douyin-open-cli --version

# ② 命令面：看命令/子命令是否还在
douyin-open-cli -h
douyin-open-cli video -h
douyin-open-cli video list -h

# ③ 实调一次最小只读命令
douyin-open-cli video list --count 1
```

判读规则：

| 探针结果 | 判定 | 动作 |
|---|---|---|
| 命令不存在 / `unknown command` | 该能力在当前版本被删 | 查 `experience/经验.md` 或官方指南，走补位或放弃 |
| 命令在、返回 `28001056` | 服务端已下线 | 不要重试；换补位或放弃 [F-072] |
| 命令在、返回业务数据 | 可用 | 继续；注意只读优先 |
| 返回 `28001007` | 参数/对象不被允许（如查别人视频） | 按 [01 报错码表](01-capability-map-and-window.md#报错码与现象速查) 处理 |

## 4. 只读优先的首次调用

```sh
# 只读：自己的作品列表（带四项互动）
douyin-open-cli video list --count 10

# 只读：自己某条视频的文稿（只能查自己的视频）
douyin-open-cli video text <你的视频ID>

# 只读：收藏夹
douyin-open-cli user favorites
```

> 以上命令名来自官方指南与经验文件 [F-050][F-054][F-071]；具体参数以 `--help` 为准。若命令不存在，说明你的版本已晚于 1.0.11 再次调整，按探针结果处理。

## 5. 接入 `huashu-douyin-kit`（可选）

1. 先装好 CLI 并扫码登录 [F-063]。
2. 把仓库放进所用 AI 助手的 skill 目录（如 `~/.agents/skills/huashu-douyin-kit/` 或 `~/.claude/skills/huashu-douyin-kit/`）[F-063]。
3. 需要网页补位：确保 AI 助手能操作你已登录抖音的浏览器 [F-063]。
4. 需要视频理解：到火山方舟控制台建 API Key、开通 Seed 2.1 lite，设置 `ARK_API_KEY`，装好 ffmpeg [F-063]。
5. 照妖镜出卡需要 `pip install playwright && playwright install chromium`；其他脚本只用 Python 标准库 [F-063][F-092]。
6. 装完先用一句人话试：`拆解一下这条抖音` + 分享链接；或 `复盘一下我的抖音` [F-041]。

## 6. 故障排查

| 现象 | 先查 | 处理 |
|---|---|---|
| `unknown command` | `douyin-open-cli --version` | CLI 可能已自动升级并删命令 [F-070][F-092] |
| 写操作超时 / `WRITE_OUTCOME_UNKNOWN` | 读回实际状态（如 `get`/列表） | 确认没生效才重发，不盲目重试 [F-068][F-080] |
| 上传失败 | 视频大小与上行速度 | 上传超时写死 120 秒；先压小视频 [F-079] |
| 搜不到 / 搜到旧的 | 是否依赖 `publish_time` 参数 | 网页搜索的 `publish_time` 不生效，脚本本地按 `create_time` 过滤 [F-084] |
| 网页搜索突然空 | 是否触发限流 | 约 6 次搜索后 `service_empty`；一次会话 3–5 个词，停手等恢复 [F-084] |
| 新视频没文稿 | 发布时间 | 最近一天视频 10 条里 2 条有；只能按标题判断 [F-083] |
| 搜索偶发超时 / 设备身份错误 | 重试一次 | `REQUEST_TIMEOUT` 与 `DID and IID are required` 多为偶发 [F-082] |
| 分身命令能跑但全报错 | 返回码是否 `28001056` | 接口已下线，停用 [F-072] |

## 7. 上线前自检表

- [ ] 已确认 CLI 版本，并做过「命令面 + 实调一次」双探针
- [ ] 已明确当前能力属于「CLI 可用 / 网页补位 / 视频理解 / 已下线」哪一态
- [ ] 所有写操作都走「预演 → 用户确认 → 执行 → 读回状态」
- [ ] `--yes` 没有被当作「用户已确认」
- [ ] 发布默认停在最后一步，用户看过标题/封面/可见范围
- [ ] 不批量评论别人作品、不刷量、不冒充他人
- [ ] AI 生成内容按平台要求标识
- [ ] 照妖镜/收藏夹等隐私数据不上传、不进对外内容
- [ ] 视频理解前已告知第三方模型与按量计费
- [ ] 网页补位请求间隔 ≥1.3 秒、单会话 3–5 词，撞验证码/限流即停
- [ ] 代回评论前已查是否回过，敏感话题不代回
- [ ] 不用时已在抖音「设置—授权管理」撤销授权

## 关联

- 上一篇：[03 边界、合规与隐私](03-boundaries-and-compliance.md)
- 下一篇：[05 可迁移模式](05-transferable-patterns.md)
- 事实编号：F-041、F-050~F-054、F-061、F-063、F-066、F-068、F-070~F-073、F-079~F-085、F-092
