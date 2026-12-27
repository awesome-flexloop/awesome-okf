---
type: concept
title: "它是什么：抖音开放 CLI 与官方安装指南"
description: "douyin-open-cli 的定位、平台支持、安装/登录/更新路径、权限与渠道参数，以及新手术语速查"
tags: [douyin-open-cli, cli, installation, auth, official-guide]
status: draft
stale_after: 2027-01-31
generated:
  by: seven-concepts-cmd+wechat-public-okf
  at: "2026-12-27T12:00:00+08:00"
sources:
  - id: src-001
    resource: https://mp.weixin.qq.com/s/eByWcStSfl7nBtIsETAAKA
    title: "元盛达AI：抖音官方开放CLI！豆包+剪映全打通了"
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

# 它是什么：抖音开放 CLI 与官方安装指南

## 一句话定位

`douyin-open-cli` 是抖音开放平台提供的官方命令行工具，安装后把「扫码登录的抖音账号能力」暴露成一组命令，供 Claude Code、Codex、WorkBuddy 等 AI 助手调用 [F-017][F-049]。它同时会安装一份配套 Skill（默认 `~/.agents/skills/douyin-open-cli/`），把子命令说明交给 Agent [F-049][F-050][F-051]。

> ⚠️ **时效前提**：截至 2026-12-27，CLI 的能力集已从 12-04 的「搜索/评论/观看历史/投稿/分身」收缩为「自己的作品列表与四项互动、自己作品的文稿、收藏夹」[F-060~F-072]。本篇讲「它是什么与怎么装」，能力现状见 [01 能力地图](01-capability-map-and-window.md)。

## 术语速查（给第一次接触 CLI 的读者）

| 术语 | 含义 |
|---|---|
| CLI | 命令行工具；在终端输入 `douyin-open-cli ...` 执行 |
| Skill | 给 AI 助手看的说明书 + 脚本包；CLI 安装时会附带一份，仓库 `huashu-douyin-kit` 是另一份更上层的编排 Skill |
| 扫码登录 | 执行 `auth login` 后返回二维码图片，用抖音 App 扫码确认授权 |
| scope | 授权范围；登录时一次性授予本版本的全部默认权限 [F-053][F-075] |
| `--dry-run` | 预演：只展示将要发生什么，不真正执行写操作 [F-054] |
| `--yes` | 执行开关；官方要求写操作需用户确认并传入，但**它不等于用户确认本身** [F-054][F-068] |
| 网页补位 | CLI 能力被回收后，用已登录的浏览器页面内同源请求补齐数据 [F-061][F-066] |
| 视频理解 | 把下载的视频交给多模态模型（如豆包 Seed 2.1 lite）读画面与口播 [F-061][F-066] |

## 平台支持与默认安装位置

| 平台 | 安装方式 | CLI 默认位置 | Skill 默认位置 | 来源 |
|---|---|---|---|---|
| macOS / Linux | `install.sh` | `~/.local/bin/douyin-open-cli` | `~/.agents/skills/douyin-open-cli/` | [F-049][F-050] |
| Windows（Intel/AMD、ARM64） | `install.ps1` | `%LOCALAPPDATA%\douyin-open-cli\bin\douyin-open-cli.exe` | `%USERPROFILE%\.agents\skills\douyin-open-cli/` | [F-049][F-051] |

- 安装器自动选择平台与架构版本，并安装配套 Skill [F-049]。
- 可自定义目录：`--bin-dir`、`--skills-dir`（Windows 为 `-BinDir`、`-SkillsDir`）[F-050][F-051]。
- Windows 无需管理员权限或 Node.js；`-AddToPath` 只追加**用户级** PATH，不传则可用完整路径执行 [F-051]。
- 安装脚本不可用时可走 Windows ZIP 手动安装，校验 `SHA256SUMS-<version>` [F-056]。

## 安装与登录流程

```mermaid
flowchart TD
    A["读取官方安装指南"] --> B{"平台"}
    B -->|"macOS / Linux"| C["install.sh 安装 CLI + Skill"]
    B -->|"Windows"| D["install.ps1 -AddToPath"]
    C --> E["auth login"]
    D --> E
    E --> F["展示二维码 qr_image_path"]
    F --> G["用户用抖音扫码并确认"]
    G --> H["登录成功：申请本版本全部默认权限"]
    H --> I["先跑只读命令自检（如 --version / -h）"]
    I --> J{"要做写操作？"}
    J -->|"是"| K["先 --dry-run 预览 → 用户确认 → 再 --yes"]
    J -->|"否"| L["只读使用"]
```

- 登录命令：`douyin-open-cli auth login`；Agent 可用非阻塞流程 `auth login --begin` → 展示二维码 PNG → 用户确认后 `auth login --complete`；返回 `pending` 时按 `retry_after_seconds` 等待 [F-053]。
- 登录会申请**本版本的全部默认权限**；0.0.39 实测拿到 23 个 scope [F-053][F-075]。
- 登录有效期：扫码一次有效期为 **1 天**（开放平台 12-03 文章口径），过期需重扫；access token 约 6 小时到期，到期后业务命令会自动续期 [F-014][F-074]。
- 不想用了，在抖音「设置—授权管理」撤销授权 [F-064]。

## 更新机制（平台差异明显）

| 项 | macOS / Linux | Windows |
|---|---|---|
| 自动检测 | 普通命令每 24 小时经 `open.douyin.com` 版本接口检测 [F-055] | 同左 |
| 自动更新 | 发现新版后从发行 CDN 下载校验，更新二进制与 Skill，再用新版执行原命令 [F-055] | **暂不支持自升级**，提示用 `install.ps1 -Force` 或手动重装 ZIP [F-055] |
| 手动命令 | `douyin-open-cli self update` / `self update --check` | 重新下载 `install.ps1` 后执行 `-Force -AddToPath` [F-055] |
| 不触发自动安装 | `help`、版本查询、`self update --check`、开发构建 [F-055] | 同左 |
| 关闭检测 | `DOUYIN_OPEN_CLI_NO_UPDATE_CHECK` 已**不再**关闭检测 [F-055] | 同左 |

> 维护者实测：同一晚 CLI 从 1.0.10 自动升到 1.0.11，没有提示；脚本报 `unknown command` 时先看 `--version` [F-070][F-092]。

## 渠道参数（给分发方看）

官方指南支持渠道安装入口，渠道值写入用户配置目录的 `douyin-open-cli/channel`，后续普通升级保留该值 [F-052][F-057]：

| 渠道值 | 对应来源 |
|---|---|
| `aihsx` | 小红书创作者 |
| `kaka` | 兴趣卡官号 |
| `zhendi` | 兴趣卡小程序 |
| `kpznx` | 开放平台站内信 |
| `syhcb` | 商业化传播 |

- 可用 `DOUYIN_OPEN_CLI_CONFIG_DIR` 指定绝对配置目录；安装后不要随意改动，否则 CLI 读不到之前的渠道标记 [F-052]。
- OpenAPI 与 Passport 账号请求每次读取一次安装渠道，同时填入 `app_channel` 和 `channel`，缺失或非法时两项均为 `cli`；MCS 埋点用 `app_channel` [F-057]。

## 官方指南里两个值得注意的细节

1. **Windows 手动 ZIP 流程带预发布样式请求头**：请求版本接口时示例携带 `x-tt-env: ppe_20261123212427` 与 `x-use-ppe: 1` [F-056]。本包不对其成因下结论，只提示以官方指南当前版本为准（见 [核验表第 17 项](../references/verification.md#p0-核验表)）。
2. **PowerShell 传 JSON**：复杂 JSON 放无 BOM 的 UTF-8 文件，用 `--data '@C:\path\request.json'` 传入，不要照搬 Bash 的 `\` 换行 [F-058]。

## 两篇文章对它的定性（均为作者观点）

- 元盛达AI：CLI 是「抖音给 AI 开的合规入口」，在豆包、WorkBuddy 里说句话就能操作抖音 [F-003]；并称同步放出了 AI 分身 CLI 与兴趣卡 CLI [F-002]。
- 花叔：抖音以前开放平台接口主要给企业和开发者（要申请、审核），这次普通用户扫码即用，意味着把「AI 助手」当成一种正式用户 [F-045]；作者还观察到观看历史、评论等接口路径里带 `doubao`，猜测这些能力最早为字节豆包准备 [F-047][F-087]。

> 以上「平台意图」判断属作者观点（见 [核验表第 15 项](../references/verification.md#p0-核验表)），读者可作为理解背景，不宜当作官方战略声明。

## 关联

- 下一步：[01 能力地图与窗口期](01-capability-map-and-window.md)
- 信源：[官方安装指南（src-003）](../references/source-manifest.md#src-003-官方安装指南)
- 事实编号：F-002、F-003、F-014、F-017、F-045~F-058、F-064、F-070~F-075、F-092
