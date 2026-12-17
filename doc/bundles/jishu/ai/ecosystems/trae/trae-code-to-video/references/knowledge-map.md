---
type: reference
title: "知识地图：事实层 / 机制层 / 迁移层，与可复现性判定"
description: "把 trae-code-to-video 束的知识分三层组织——事实层（F-001–F-059）、机制层（编者洞察 I1–I5，源文+旁证驱动）、迁移层（M1–M4 可迁移实践）；并给出为何不设 examples/ 的两问可复现性门"
tags: [trae, code-to-video, knowledge-map, transfer, reproducibility]
generated:
  by: seven-concepts-cmd
  at: "2026-12-17T09:06:00+08:00"
status: draft
stale_after: "2027-03-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/LUE5TQIuFsCcK47OzEPd8g
    title: CodeToVideo：如何用 TRAE 生成视频（微信公众号「TRAE.ai」，2026-12-16 20:09）
---

# 知识地图：三层结构与可迁移实践

## 1. 事实层（Fact Layer）

事实层只收录可回查的内容，不掺编者判断：

- **页面事实 F-001–F-014**：标题、账号、发布时间、原创标记、体量、结构、4 个案例、工具名、示例链接、4 段提示词、鹈鹕测试题、技巧小节与训练营小节；
- **作者主张 F-015–F-059**：Code-To-Video 定义与对比、六类视频、方式一提示词路线、方式二剪映插件、方式三漫剧插件、五条技巧、训练营安排；
- **构造物 T-001–T-012**：速查表、对照表、时间轴模板、提示词骨架、版本对照表、模型测试题与 Skill 选配表。

完整台账见 [article-source.md](article-source.md)，核验结论见 [verification.md](verification.md)。

## 2. 机制层（Mechanism Layer，编者洞察）

机制层是**编者对事实的解释假设**，不是源文原话：

| 编号 | 一句话机制 | 回指事实 |
|---|---|---|
| I1 | 代码渲染的护城河不是「画质更高」，而是「改哪个对象、哪个参数说得清」 | F-018、F-024、F-026–F-027 |
| I2 | 可验收的提示词是「时间分段契约 + 分层控制 + 禁止项」，不是形容词堆砌 | F-037–F-040、F-055 |
| I3 | 产品演示的可信度来自真实界面与阅读节奏，而不是重画 UI 的美术自由 | F-037、F-039、F-055 |
| I4 | 同一条内容按渠道拆版本（时长/开场/结尾/画幅），并保留可编辑草稿与独立轨道 | F-043–F-045、F-047 |
| I5 | 插件路线把门槛降到「描述需求」，但引入平台授权、积分消耗与单源功能口径的代价 | F-042、F-046、F-050–F-051；核验项 18–20 |

展开见 [insights.md](../insights.md)，抽象为可迁移模式见 [patterns.md](../patterns.md)。

## 3. 迁移层（Transfer Layer，M1–M4）

迁移层回答「离开 TRAE 这篇文章，这套东西还能怎么用」。四条实践按**中性、可逆、尊重边界**原则编写：

| 编号 | 实践 | 何时用 | 关键动作 | 不依赖源文的可替代工具 |
|---|---|---|---|---|
| M1 | 30 秒产品介绍片（时间轴契约） | 独立开发者/小团队用一条片子讲清一个核心场景 | 写「只讲一件事」的主线 → 六段时间轴（0–4/4–9/9–14/14–23/23–27/27–30）→ 真实页面/截图采集 → 分层控制（光标/镜头/高亮/片外字幕）→ 交付 1920×1080 30 fps MP4 + 可编辑源工程 | Remotion（React）、HyperFrames（HTML/CSS/JS + GSAP）、纯 HTML/CSS/SVG + 浏览器录屏/渲染 |
| M2 | 三平台竖屏口播版本 | 已有录屏与口播、要分发多平台 | 共用一份口播 → 按平台目标写三版：小红书 30 秒体验、抖音 15 秒答题、视频号 40 秒讲解 → 三版 9:16、独立轨道、命名规范、字幕避让、拼写校对 | 剪映桌面端手工/脚本、FFmpeg + 字幕脚本、Remotion 竖屏重排 |
| M3 | 知识讲解 / 数据可视化短片 | 概念难懂或数据需要「让数字驱动图形」 | 先定「一个为什么」或「一套数据映射规则」 → 用代码定义图形与动画 → 规则不变换数据即换画面 | Manim（数学/过程）、Remotion（React 图表动画）、HyperFrames（网页排版） |
| M4 | 代码生成的场景还原 / 短剧 | 需要空间感、故事感、角色一致性 | 写授权与积分预算 → 分镜脚本 → 三维场景/角色（代码驱动 Blender 或生图/生视频工具）→ 视觉特效只做局部（WebGL Shader） | Blender + 脚本、漫剧/短视频插件、视频模型 + 后期 |

## 4. 可复现性判定：为何不设 `examples/`

两问门：

1. **能否不依赖专用账号重复执行？** 不能——方式一/二/三均需在 TRAE 中调用模型、安装剪映或漫剧插件并完成平台授权（F-046、F-051），示例页面链接本次抓取超时（核验项 21），成片未公开下载。
2. **源文是否提供命令、配置、接口或可运行代码？** 没有——文中给出的是 4 段自然语言提示词和测试题（F-011、F-012），不是可直接执行的程序；提示词的实际产出效果未经本束复核（核验项 21）。

结论：**不设 `examples/`**，示例性内容以「提示词骨架 + 构造物」形态放在 `concepts/` 与 `references/` 中，并明确标注为源文示例、未经实跑。

## 5. 与同分组各束的分工

| 束 | 管什么 | 与本束的关系 |
|---|---|---|
| [trae-agent-camp-01](../../trae-agent-camp-01/index.md) / [trae-agent-camp-02](../../trae-agent-camp-02/index.md) | TRAE 官方训练营课程笔记 | 本束是训练营第五期预告对应的文章知识拆解；那两束是往期训练营笔记 |
| [trae-one-click-deploy](../../trae-one-click-deploy/index.md) | 对话式部署上线 | 同为 TRAE 官方功能教程式拆解；主题不同（部署 vs 视频生成） |
| [trae-weekly-update-20261115](../../trae-weekly-update-20261115/index.md) | 周报更新与读图方法 | 同为 TRAE 官方资讯；本束聚焦 Code-To-Video 单一主题 |
| [miaowu-vibe-video-playbook](../../../miaowu/miaowu-vibe-video-playbook/index.md) | 秒悟 Meoo 的 Vibe 视频提示词库与三路径选路 | 同为「AI 生成视频」主题；那束是 Meoo 平台内视频指南，本束是「代码渲染 vs 视频模型」与 TRAE 三路线 |
| [miaowu-remix-video](../../../miaowu/miaowu-remix-video-guide/index.md) | 二创短视频分时段提示词 | 互补：那束管参考绑定与分时段二创，本束管代码渲染视频与产品演示 |
| 相关 Skill | `code-to-video-route-gate`、`vibe-video-prompt-design`、`procedural-explainer-video`、`procedural-video-delivery-gate`、`hyperframes` | 本束萃取的 Skill 负责「路线判定 → 提示词契约」，其余 Skill 负责具体栈的执行与交付门禁 |
