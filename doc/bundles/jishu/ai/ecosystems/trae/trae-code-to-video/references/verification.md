---
type: reference
title: "P0 核验：25 项（17 ✅ / 8 ⚠️ / 0 ❌）"
description: "对 trae-code-to-video 束的 P0 级事实与声明逐项核验：页面元数据、Manim/3Blue1Brown、Remotion、HyperFrames、Seedance 2.5、Simon Willison 鹈鹕测试、TRAE 插件市场机制、4 个案例作品、训练营星期等 17 项有页面或外部旁证；剪映/漫剧插件功能清单、示例页面与成片可核验性、案例热度数字、训练营报名细节等 8 项为源文单源或未采集"
tags: [trae, code-to-video, verification, p0, single-source]
generated:
  by: seven-concepts-cmd
  at: "2026-12-17T09:05:00+08:00"
status: draft
stale_after: "2027-03-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/LUE5TQIuFsCcK47OzEPd8g
    title: CodeToVideo：如何用 TRAE 生成视频（微信公众号「TRAE.ai」，2026-12-16 20:09）
  - id: S2
    resource: https://www.3blue1brown.com/faq
    title: 3Blue1Brown FAQ（Manim 自述，取证 2026-12-17）
  - id: S6
    resource: https://hyperframes.wiki/
    title: HyperFrames Wiki（HTML 视频框架，取证 2026-12-17）
  - id: S7
    resource: https://seed.bytedance.com/en/seedance2_5
    title: Seedance 2.5（字节跳动官方产品页，取证 2026-12-17）
  - id: S8
    resource: https://simonwillison.net/tags/pelican-riding-a-bicycle/
    title: pelican-riding-a-bicycle 标签页（Simon Willison，取证 2026-12-17）
  - id: S9
    resource: https://docs.trae.cn/ide_marketplace
    title: TRAE 插件市场文档（取证 2026-12-17）
  - id: S10
    resource: https://docs.trae.cn/ide_changelog
    title: TRAE 更新日志（取证 2026-12-17）
---

# P0 核验：25 项（17 ✅ / 8 ⚠️ / 0 ❌）

> 取证时间：2026-12-17（UTC+8）。取证对象：S1 原文（HTTP 200 抓取）与 S2–S16 旁证。评级口径：
> - **✅**：页面元数据自证完整，或有独立第三方/上游项目页面可回查；
> - **⚠️**：仅有源文单方叙述、旁证不充分、或本次未采集到可核验内容（`not-collected` 也计入 ⚠️ 并在说明中标注）；
> - **❌**：有明确反证或核心声明落空。
>
> 本束 `status: draft`，无 ❌，但插件能力与示例成片为单源/未采集，因此不升 `stable`。

## 1. 逐项结果

| # | 核验项 | 源文依据 | 对照/取证 | 判定 | 说明 |
|:--:|---|---|---|---|:--:|---|
| 1 | 页面可访问、标题与元数据一致 | F-001–F-005 | S1（HTTP 200，2026-12-17 抓取） | ✅ | `og:title` 与 `msg_title` 一致；URL 与正文一致 |
| 2 | 发布账号与作者署名一致 | F-002 | S1 页面元数据 | ✅ | `js_name=TRAE.ai`、页面 JS `nickname: 'TRAE.ai'`、`user_name=gh_f5ae7e78ca23`、正文署名「小菠，TRAE 用户运营」 |
| 3 | 发布时间与原创标记 | F-003–F-004 | S1 页面元数据 | ✅ | `ct=1797422940` → 2026-12-16 20:09 UTC+8；`copyright_stat: 1` |
| 4 | 3Blue1Brown 很早就用自研动画引擎 Manim 做动画 | F-019 | S2 3Blue1Brown FAQ | ✅ | FAQ 原文自述「Almost all animations are made using a custom open-source Python library named Manim」 |
| 5 | Manim 是解释性数学视频的动画引擎（开源、Python） | F-019（隐含） | S3 Manim 文档 | ✅ | 文档定位「animation engine for explanatory math videos」；有 3b1b/manim 与 ManimCommunity/manim |
| 6 | Remotion 是用 React 编程渲染视频的框架 | F-036 | S4 Remotion 文档 | ✅ | 官方文档：用 React 组件与帧号渲染，`<Composition>` 注册可渲染视频 |
| 7 | HyperFrames 是把 HTML/CSS/JS 页面渲染成视频的开源框架 | F-057 | S6 HyperFrames Wiki | ✅ | 开源（Apache-2.0，HeyGen）；无头 Chrome 逐帧 + FFmpeg 渲染为 MP4/MOV/WebM |
| 8 | Seedance 2.5 是新一代音视频生成模型，支持 30 秒叙事、参考与编辑 | F-044 | S7 字节 Seedance 2.5 页面 | ✅ | 单段 30 秒、支持两次延长、精准参考与编辑（白模控制、绿幕编辑等） |
| 9 | Simon Willison 原版 SVG 鹈鹕骑车测试 | F-012、F-054 | S8 Simon Willison 标签页 | ✅ | 标签页存在且收录大量相关文章；源文注明原版测试来源属实 |
| 10 | Remotion Best Practices（Remotion Agent Skills）存在 | F-057 | S5 Remotion: Agent Skills | ✅ | 官方维护 Agent Skills 列表，含 best-practices 类技能，可 `npx remotion skills add` 安装 |
| 11 | Three.js 支持自定义 Shader（WebGL / GLSL） | F-056–F-057 | S15 Three.js ShaderMaterial 文档 | ✅ | 官方提供 `ShaderMaterial` 等自定义着色器能力 |
| 12 | TRAE 插件市场机制（设置→插件市场、`/` 选择、插件可含 MCP/Skill） | F-042 | S9 TRAE 插件市场文档 | ✅ | 官方文档明确安装/启用/禁用/卸载与 `/` 选择插件，插件可集成 MCP Server 与 Skill |
| 13 | 电子智人《信息论·惊奇之学》存在，从「床前明月__」讲信息量 | F-028 | S11 腾讯新闻 | ✅ | 报道确认作品存在、作者为抖音科技创作者「电子智人」、讲信息量/熵/比特 |
| 14 | twoclipping 14 秒单形状 UI 变形作品存在 | F-030 | S14 open-design.ai 等收录 | ✅ | 14 秒、120 BPM、7 小节、同一形状贯穿全片；与源文描述一致 |
| 15 | 数字生命卡兹克《24 小时复原圆明园》存在（代码搭 3D、参考史料） | F-031 | S12 腾讯新闻等多家报道 | ✅ | 多家报道确认：24 小时、300+ 份资料、约 30 亿 Token、92.5 秒 / 2220 帧 / 4K、代码搭三维世界 |
| 16 | 冯骥《差一点》无对白旁白、AI 写代码操控 Blender 生成三维动画并合成配乐 | F-032 | S13 网易等多家报道 | ✅ | 多源确认：GPT-6.3 Astra Ultra 档位 53 分钟一次性生成、未调用外部文生视频 API、AI 写代码操控 Blender、合成原创音乐、无二次修改 |
| 17 | 训练营日期 12.23「下周三」、12.24「下周四」与其星期一致 | F-059 | 日历计算 | ✅ | 2026-12-17 为周四；2026-12-23 为周三、2026-12-24 为周四，与原文一致 |
| 18 | TRAE 插件市场已上线「剪映」「漫剧创作工具」2 个插件 | F-042 | S9/S10 官方文档 + S16 社区帖 | ⚠️ | 官方插件市场文档未列具体插件清单；本次抓取的更新日志未见条目；仅 TRAE 官方社区热门帖标题提及「新上架了两个插件 剪映 / 漫剧创作工具」 |
| 19 | 剪映插件功能清单（多轨道 / 口播智能粗剪 / 8 款包装预设 / 对话式同屏修改 / 原生草稿衔接 / Seedance 2.5） | F-044–F-047 | 仅 S1 | ⚠️ | 全部为源文单源描述；未实机安装或访问插件详情页 |
| 20 | 漫剧创作工具四场景、首次平台授权与生成前积分确认 | F-049–F-051 | 仅 S1 | ⚠️ | 全部为源文单源描述；未实机走查授权与积分流程 |
| 21 | 示例页面可达 + 示例成片可核验 | F-010、F-038、F-040 | 抓取示例链接 + 正文检查 | ⚠️ | 示例页 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/` 抓取连接超时（WinError 10060，not-collected）；正文只附图片，未给成片文件或可播放链接；27 张图未做 OCR，不据图判断成片效果 |
| 22 | 圆明园案例「用 Blender 搭建三维场景」 | F-031 | S12 多家报道 | ⚠️ | 报道确认「通过代码搭建三维世界」，未独立提及 Blender；源文该细节仅单源，不否定整体案例 |
| 23 | 「抖音上点赞百万」与案例热度类数字 | F-028（正文表述） | 未检索到该数字的独立来源 | ⚠️ | 作品存在已核验，点赞/播放量级为源文未注明截点的单源表述，不作引用 |
| 24 | 训练营报名路径、平台与课程内容 | F-058–F-059 | 仅 S1 | ⚠️ | 公众号菜单与报名问卷页未访问（not-collected）；课程安排为源文单源 |
| 25 | 「Three.js Shaders」是唯一官方 Skill 名称 | F-057 | S15 + 检索结果 | ⚠️ | Three.js 著色器能力真实存在；但「Three.js Shaders」作为 Agent Skill 有多套社区近名实现，非唯一官方命名 |

## 2. 汇总

| 判定 | 数量 | 编号 |
|---|:--:|---|
| ✅ | 17 | 1–17 |
| ⚠️ | 8 | 18–25 |
| ❌ | 0 | — |
| 合计 | 25 | |

**关键边界**：
- 源文由 TRAE 官方公众号发布（F-002），且正文引导报名官方训练营（F-014、F-059），存在厂商推广的利益相关性；因此对「TRAE 插件已上线」「剪映/漫剧插件功能」的口径保持 ⚠️。
- 技术概念与案例作品获外部旁证（核验项 4–17），但「文中的提示词实际产出了什么视频」没有可独立访问的成片证据（核验项 21）。
- 源文未给出提效倍数、成本、工时等成效数字；文中数字集中在示例规格（30 秒 / 1920×1080 / 30 fps）与训练营时间，不构成成效营销污染。

## 3. 未采集 / 失败项（not-collected）

- 示例页面 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/`：连接超时（WinError 10060），未取得 HTML；
- 源文 27 张内容区图片：未做 OCR，不据图推断任何未见于正文的内容；
- 示例提示词生成的成片与可编辑工程：源文未提供下载/播放链接，未获取；
- 训练营报名问卷与公众号菜单：未访问；
- 剪映插件、漫剧插件的实际客户端界面与积分/授权流程：未实机走查。

## 4. 复核优先项

若后续要升级为 `stable`，优先复核：**18、19、20**（插件上架与能力清单需官方文档或实机）、**21**（示例成片可核验性）、**24**（训练营报名页）；并在 `stale_after: 2027-03-16` 前重查插件列表与训练营信息（含活动结束后该文时效性）。
