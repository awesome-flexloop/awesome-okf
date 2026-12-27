---
type: reference
title: "信源清单与采集边界"
description: "四个可访问来源（两篇微信公开文章、官方安装指南、开源仓库）与一条未采集链接的登记、访问方式、停止规则"
tags: [source-manifest, provenance, wechat, douyin-open-cli, huashu-douyin-kit]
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

# 信源清单与采集边界

## 1. 公开性预检

| 来源 | URL 特征 | 访问控制 | 判定 |
|---|---|---|---|
| src-001 | `mp.weixin.qq.com/s/<id>`，无 code/token | 无（HTTP 200 直接返回正文元数据与文字描述） | 公开 |
| src-002 | `mp.weixin.qq.com/s/<id>`，无 code/token | 无（HTTP 200 直接返回正文） | 公开 |
| src-003 | `lf-aihub.douyinpic.com` 官方 CDN 的 Markdown 文档 | 无（公开可下载） | 公开 |
| src-004 | `github.com/alchaincyf/huashu-douyin-kit`（MIT） | 无（公开仓库，GitHub API 可读） | 公开 |
| 未采集 | src-001 指向的同作者长文（带 `__biz/mid/idx/sn` 参数） | 返回微信环境验证页，非正文 | 未采集（不绕过） |

采集日：**2026-12-27**（Asia/Shanghai）。本包不保存文章全文镜像或原始 HTML，只保留结构化事实摘要与短引文。

## 2. 来源登记

### src-001 元盛达AI 图片消息

| 字段 | 值 |
|---|---|
| 标题 | 抖音官方开放CLI！豆包+剪映全打通了 |
| 账号 | 元盛达AI（页面 `nick_name` / `nickname` 字段） |
| 发布时间 | 2026-12-05 10:55（页面 `create_time`） |
| 形态 | 图片消息（`item_show_type: 8`，`picture_page_info_list`），6 张图 + 2516 字符文字描述 |
| 采集方式 | 带桌面 UA 的 HTTP GET 抓取页面，解析 `og:title`、`og:description`、账号与发布时间字段；未下载图片、未 OCR |
| 页面标签 | #抖音CLI #豆包 #剪映 #AI工具 #自媒体运营 |
| 内容性质 | 资讯速览型图片帖，末尾导流到同作者「保姆级长文」 |
| 状态 | 已采集（文字描述层）；图片层未采集 |

### src-002 花叔文章

| 字段 | 值 |
|---|---|
| 标题 | 抖音Cli发布！疯狂实测后，我给你做了个开源skill！ |
| 账号 / 作者 | 花叔 / 花叔 |
| 发布时间 | 2026-12-04 14:45 |
| 形态 | 图文长文，20 张图片，正文约 5175 字符（去标签后） |
| 采集方式 | 带桌面 UA 的 HTTP GET 抓取，解析 `og:*` 与 `#js_content` 去标签文本 |
| 内容性质 | 第一人称实测报告 + 自研开源 Skill 推介（作者即 huashu-douyin-kit 维护者） |
| 利益披露 | 文末推荐作者自己的开源 skill（MIT，无付费环节）；作者同时运营同名抖音账号与个人站点 |
| 状态 | 已采集（文字层）；图片未逐张解析 |

### src-003 官方安装指南

| 字段 | 值 |
|---|---|
| 标题 | 抖音开放 CLI 安装指南 |
| 托管 | `lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md`（与 src-002 给出的安装指南地址一致） |
| 采集时间 | 2026-12-27 |
| 篇幅 | 7988 字节 Markdown，146 行 |
| 内容 | 平台支持、macOS/Linux/Windows 安装命令、默认路径、渠道参数、扫码登录、`--dry-run`/`--yes`、自动更新与手动更新、Windows ZIP 手动安装 |
| 状态 | 已采集；未在本机执行安装或登录（不做写操作、不扫二维码） |

### src-004 huashu-douyin-kit 开源仓库

| 字段 | 值 |
|---|---|
| 仓库 | `alchaincyf/huashu-douyin-kit` |
| 许可 | MIT（GitHub API `license.spdx_id`） |
| 默认分支 / 最近推送 | `main` / 2026-12-08（API 时点） |
| 社区数据 | 180 stars（2026-12-27 API 时点，动态数字） |
| 采集文件 | `README.md`、`SKILL.md`、`experience/经验.md`、`references/能做与不能做.md`（GitHub API raw） |
| 版本信号 | SKILL.md `metadata.version: 1.1.0`；README 标注「2026-12-05 更新（v1.1.0）」 |
| 状态 | 已采集；未克隆仓库、未运行其中任何脚本 |

## 3. 未采集与停止规则

| 项 | URL | 失败信号 | 处理 | 后续允许动作 |
|---|---|---|---|---|
| src-001 指向的长文《豆包+剪映+抖音CLI全打通！一个人怎么用AI跑通短视频全流程》 | `https://mp.weixin.qq.com/s?__biz=MzY5OTUzMTkxOA==&mid=2247484281&idx=1&sn=ef118a62b994b6c98eae8221fe0e9f1d` | 返回 18KB 环境验证页（含「验证/环境」提示），非文章正文 | 记录为 `not-collected`，停止重试；不绕过验证 | 用户手动打开后可补采；本包对「豆包+剪映插件」相关主张一律标注 `single-source/flagged` |
| src-001 的 6 张图片 | 页面 `picture_page_info_list` | 未下载（避免把图片镜像入库；文字描述已覆盖要点） | 只登记数量与形态 | 如需逐图核对，可在本地另行查看 |
| src-002 的 20 张图片 | 页面图片 | 未逐张解析（文字层已自足） | 只登记数量 | 同上 |

## 4. 时间线与冲突处理

- src-002 发布（**2026-12-04 14:45**）时，作者实测 CLI 0.0.39 的搜索、评论、观看历史、投稿、AI 分身均可用 [F-018~F-023]。
- src-004 的 `experience/经验.md` 记录 **2026-12-05 凌晨**起抖音收回大部分能力：1.0.10 删除写操作与搜索，1.0.11 删除历史、点赞、关注、评论列表、`video get`，`video text` 只查自己的视频，分身接口返回 28001056 [F-070~F-072]。
- src-001 发布（**2026-12-05 10:55**）时仍按「六项能力可用」介绍 [F-005~F-010]，与 src-004 的 12-05 实测存在**时效冲突**（详见 [核验报告 E-1](verification.md#e-1-能力回收时效冲突)）。
- 处理原则：**以时间更晚且带命令级/报错码级证据的 src-004 实测为准**；两篇文章作为「12-04 晚前的窗口期快照」保留，不删除其原始叙述。

## 5. 可复现采集方法

```text
1) 微信文章：带桌面 UA 的 HTTP GET → 解析 og:title / og:description / nickname / create_time；
   - 图文长文取 #js_content 去标签文本；
   - 图片消息（item_show_type=8）取 og:description 作为文字描述层；
   - 遇环境验证页/验证码/登录墙 → 记录 not-collected，停止。
2) 官方指南：直接 GET CDN 的 .md 文件。
3) 开源仓库：GitHub REST API
   - /repos/{owner}/{repo}（元数据）
   - /repos/{owner}/{repo}/contents/{path}（Accept: application/vnd.github.raw）
   - /repos/{owner}/{repo}/git/trees/main?recursive=1（文件树）
```

## 6. 引文与版权边界

- 本包不复制文章全文、不镜像原始 HTML、不保存受限内容。
- 引用作者观点时以 F 编号指向事实台账；短引文仅用于必要归因（如「该能力API已下线」「命令在≠能用」）。
- 图片仅登记数量与形态，不转存入库。
