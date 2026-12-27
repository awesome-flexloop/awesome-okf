---
type: concept
title: "能力地图与窗口期：12-04 晚前 vs 12-05 后"
description: "两篇文章描述的六项能力、12-05 凌晨的能力回收时间线、当前三态能力矩阵（CLI 可用 / 网页补位 / 已下线）与报错码"
tags: [capability-map, timeline, rollback, douyin-open-cli, web-fallback]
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
  - id: src-004
    resource: https://github.com/alchaincyf/huashu-douyin-kit
    title: "alchaincyf/huashu-douyin-kit（抖音百宝箱）"
---

# 能力地图与窗口期

## 先说结论

两篇文章（12-04 14:45、12-05 10:55）描述的「六项能力」只在 **2026-12-04 晚之前**成立。12-05 凌晨起，抖音收回大部分 CLI 能力：搜索、评论、观看历史、投稿、AI 分身下线，`video text` 只能查自己的视频 [F-060][F-070~F-072]。截至 2026-12-27，CLI 自身只剩三件事：

1. **自己的作品列表 + 四项互动**（点赞/评论/分享/收藏）[F-071][F-076]
2. **自己作品的文稿**（`video text/parse`，别人视频报 `28001007`）[F-071]
3. **收藏夹**（`user favorites`）[F-071]

其余玩法靠两层补位：**网页补位**（已登录浏览器）+ **视频理解**（多模态模型）[F-061][F-066]。

## 时间线

```mermaid
flowchart LR
    A["12-04 晚<br/>CLI 0.0.39<br/>搜索/评论/观看历史/投稿/分身 全部能用"] --> B["12-05 凌晨<br/>回评论报 28001056<br/>该能力API已下线"]
    B --> C["升 1.0.10<br/>删 comment create/reply<br/>删 video upload/publish<br/>删 search"]
    C --> D["约 02:30 自动升 1.0.11<br/>删 history、user likes/following/profile<br/>删 comment list、video get<br/>video text 只查自己视频"]
    D --> E["12-05 10:55<br/>元盛达AI 仍按六项能力介绍"]
    E --> F["当前 2026-12-27<br/>CLI 仅剩：自己的作品/自己的文稿/收藏夹<br/>+ 网页补位 + 视频理解"]
```

- 12-04 14:45 花叔文章发布时，作者实测 0.0.39 的六项能力可用 [F-016~F-023]。
- 12-05 凌晨回收，1.0.10/1.0.11 连续删命令；作者记录「命令在 ≠ 能用」（分身命令还在但接口全部返回 28001056）[F-070~F-072]。
- 12-05 10:55 元盛达AI 图片消息仍列六项能力 [F-001][F-005~F-010]，属时效滞后（见 [E-1](../references/verification.md#e-1-能力回收时效冲突)）。

## 两篇文章描述的「窗口期六项能力」

| # | 能力 | 文章口径 | 现状（12-27） |
|---|---|---|---|
| 1 | 拆爆款文稿 | 丢视频 ID 拿口播逐字稿 + 画面描述 + 关键帧截图 [F-005][F-018] | 仅自己的视频可用；别人的视频需下载 + 视频理解 [F-071][F-066] |
| 2 | 搜近 7 天热榜 | 关键词搜近 1/7/180 天高赞视频，按赞排序，多带文稿 [F-006][F-020] | `search` 命令已删；改网页补位搜索 [F-070][F-084] |
| 3 | 翻公开视频评论 | 任意公开视频评论原文 + 点赞数逐页翻 [F-007][F-019] | `comment list` 已删；改网页补位高赞评论 [F-070][F-066] |
| 4 | 读近 30 天记录 | 观看历史、点赞、收藏记录 [F-008][F-021] | `history`、`user likes/following` 已删；收藏夹仍可用 [F-070][F-071] |
| 5 | 先预演再投稿 | 上传视频/封面/标题话题/可见范围，`--dry-run` 预演 [F-009][F-022] | `video upload/publish` 已删；改创作者中心网页上传，停在发布前 [F-070][F-062] |
| 6 | AI 分身托管 | 建分身、改人设、录音色、开关场景，评论/私信/群聊/Format 四场景 [F-010][F-023][F-029] | 命令仍在但接口返回 28001056，已下线 [F-072] |

> ⚠️ 第 5 项「预演再投稿」在 12-04 晚前有作者实测：让 AI 做到投稿前最后一步并用预演模式跑过，没有真发 [F-022]。这只是当时的行为，不代表现在还能用 CLI 发布。

## 当前三态能力矩阵（2026-12-27）

| 能力 | CLI 自身 | 网页补位 | 视频理解 / 其他 | 证据 |
|---|---|---|---|---|
| 自己的作品列表 + 四项互动 | ✅ `video list` | — | — | [F-071][F-076] |
| 自己作品的文稿 | ✅ `video text/parse` | — | — | [F-071] |
| 收藏夹 | ✅ `user favorites` | — | — | [F-071] |
| 别人作品的文稿 | ❌ 报 `28001007 只能查自己的视频` | 下载视频 + 转写 | ✅ `understand.py --mode transcript` | [F-071][F-066][F-085] |
| 别人作品的互动数据、高赞评论 | ❌ `video get`、`comment` 已删 | ✅ `__dyk.detail` / `__dyk.comments` | — | [F-070][F-066][F-084] |
| 搜视频、搜用户 | ❌ `search` 已删 | ✅ `__dyk.search` | — | [F-070][F-066] |
| 列别人主页作品 | ❌（以前也没有） | ✅ `__dyk.posts` | — | [F-066][F-036] |
| 下载视频 | ❌（以前也没有） | ✅ `__dyk.detail` 拿地址 + `download.py` | — | [F-066][F-084] |
| 看懂画面、剪辑、配乐 | ❌（文稿只有字） | — | ✅ `understand.py --mode breakdown`（Seed 2.1 lite） | [F-066][F-085] |
| 观看历史、点赞、关注、评论历史、搜索历史 | ❌ `history`、`user likes/following` 已删 | 暂无（网页有页面，skill 未做） | — | [F-070][F-066] |
| 发视频 | ❌ `video upload/publish` 已删 | 创作者中心网页上传（停在发布前） | — | [F-070][F-062] |
| 回评论、发评论 | ❌ `comment create/reply` 已删 | 创作者中心网页回自己作品评论 | — | [F-070][F-086] |
| AI 分身 | ❌ 命令在、接口 28001056 | — | 暂无 | [F-072] |
| 播放量 / 完播率 | ❌ | 自己作品播放量在创作者中心可见 | 完播率不可得 | [F-076][F-044] |

> 上表的「网页补位」与「视频理解」来自 `huashu-douyin-kit` 的实测记录（同一维护者），不是官方 CLI 能力；它们需要额外条件：浏览器登录态、火山方舟 API Key、ffmpeg 等 [F-061][F-063][F-084][F-085]。

## 报错码与现象速查

| 现象 / 报错 | 含义 | 处理 | 证据 |
|---|---|---|---|
| `28001056 该能力API已下线` | 命令还在但服务端已关闭 | 不是重试问题；换补位路径 | [F-070][F-072] |
| `28001007 只能查自己的视频` | `video text` 对别人视频的拒绝 | 只对自己的视频调用；别人视频走下载+理解 | [F-071] |
| `28001007 item_id not available` | 该视频没有 `high_quality_text` 文稿 | 标 `transcript_status: missing`，不要以为 CLI 坏了 | [F-078] |
| `28001007 invalid keyword` | `search users --keyword <sec_uid>` 不接受 sec_uid | 按昵称搜并处理同名 | [F-089] |
| `REQUEST_TIMEOUT` | 搜索偶发超时 | 只读请求重试一次即可 | [F-082] |
| `PC device identity unavailable: DID and IID are required` | 偶发设备身份错误 | 单独重试即恢复，不是登录失效 | [F-082] |
| `WRITE_OUTCOME_UNKNOWN` | 写请求结果未知 | **先读回实际状态**，确认没生效才重发 | [F-068][F-080] |
| `search_nil_type: service_empty` | 网页搜索限流 | 停手，等恢复；一次会话搜 3–5 个词 | [F-084] |
| `credential_status: expired` 但命令成功 | access token 过期后自动续期 | 不要只凭 status 让用户重扫；满 1 天再重扫 | [F-073][F-074] |
| 上传失败 | 上传超时写死 120 秒 | 先压小视频；上行约 180KB/s 时 40MB 会失败 | [F-079] |
| 最近一天视频没文稿 | 新视频多数还没生成文稿 | 10 条里 2 条有；只能按标题判断 | [F-083][F-038] |

## 为什么「文章还能读」但不能当现状

- 两篇文章本身没有错，它们记录的是各自时点的观察；错的是把**时点快照**当**长期契约**。
- 平台官方 CLI 的能力集是**可回收的授权**，不是稳定 API：命令可以被删除、接口可以被关闭、返回码可以变成「已下线」[F-070~F-072]。
- 因此本包把「如何判断能力还在不在」抽象成可迁移方法：见 [05 可迁移模式 · 能力窗口期三态核验法](05-transferable-patterns.md#模式一能力窗口期三态核验法)。

## 关联

- 上一篇：[00 它是什么](00-what-is-douyin-open-cli.md)
- 下一篇：[02 抖音百宝箱](02-huashu-douyin-kit-skill.md)
- 核验：[verification.md](../references/verification.md)（E-1、E-2）
- 事实编号：F-005~F-010、F-018~F-023、F-036、F-038、F-044、F-060~F-062、F-066、F-070~F-089
