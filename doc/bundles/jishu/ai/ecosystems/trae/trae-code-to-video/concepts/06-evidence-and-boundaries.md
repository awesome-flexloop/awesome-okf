---
type: concept
title: "06 证据与边界：哪些有旁证，哪些是单源或未采集"
description: "汇总 25 项 P0 核验（17 ✅ / 8 ⚠️ / 0 ❌）：页面元数据、Manim/Remotion/HyperFrames/Seedance 2.5、鹈鹕测试与 4 个案例作品有页面或第三方旁证；剪映/漫剧插件的上架与功能清单、示例页面与成片可核验性、案例热度数字、训练营报名细节为源文单源或未采集；给出引用纪律与失效触发器"
tags: [trae, code-to-video, verification, boundary, single-source, stale]
generated:
  by: seven-concepts-cmd
  at: "2026-12-17T09:22:00+08:00"
status: draft
stale_after: "2027-03-16"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/LUE5TQIuFsCcK47OzEPd8g
    title: CodeToVideo：如何用 TRAE 生成视频（微信公众号「TRAE.ai」，2026-12-16 20:09）
---

# 06 证据与边界：哪些有旁证，哪些是单源或未采集

> 完整逐项证据见 [references/verification.md](../references/verification.md)，信源清单见 [references/article-source.md](../references/article-source.md)。本节只给阅读与引用时的判断依据。

## 1. 一句话判断

**这是一篇「技术概念与案例有外部旁证、TRAE 插件功能与示例成片为单源/未采集」的厂商官方教程文章**：25 项 P0 核验中 **17 ✅ / 8 ⚠️ / 0 ❌**。因此本束 `status: draft`，可用作方法参考，但引用插件能力或示例效果时必须加限定。

## 2. 哪些已获旁证（✅ 17 项）

| 类别 | 核验项 | 旁证 |
|---|---|---|
| 页面元数据 | 1–3 | S1 页面抓取（标题、账号、作者署名、发布时间 2026-12-16 20:09、原创标记） |
| 技术事实 | 4–8、11 | S2/S3（3Blue1Brown 与 Manim）、S4（Remotion）、S6（HyperFrames 开源 HTML 视频框架）、S7（Seedance 2.5 官方页）、S15（Three.js ShaderMaterial） |
| 模型测试与 Skill | 9、10 | S8（Simon Willison 的 pelican-riding-a-bicycle 标签页）、S5（Remotion 官方 Agent Skills） |
| TRAE 机制 | 12 | S9（官方插件市场文档：设置→插件市场、`/` 选择、插件可含 MCP/Skill） |
| 案例作品 | 13–16 | S11（电子智人《信息论·惊奇之学》）、S14（twoclipping 14 秒 UI 变形）、S12（数字生命卡兹克圆明园复原）、S13（冯骥《差一点》） |
| 日历自洽 | 17 | 2026-12-23 为周三、12-24 为周四，与源文「下周三/下周四」一致 |

## 3. 哪些仍是单源或未采集（⚠️ 8 项）

| # | 事项 | 为什么判 ⚠️ | 引用时怎么写 |
|:--:|---|---|---|
| 18 | TRAE 插件市场已上线「剪映」「漫剧创作工具」 | 官方插件文档未列具体插件清单；本次抓取的 TRAE 更新日志未见条目；只有 TRAE 社区热门帖标题提及（S16） | 「据源文/社区，需以客户端插件市场为准」 |
| 19 | 剪映插件功能清单（多轨道、口播智能粗剪、8 款包装预设、对话式同屏修改、原生草稿衔接、Seedance 2.5） | 仅 S1 单源，未实机走查 | 「源文单源，未实机验证」 |
| 20 | 漫剧创作工具四场景、平台授权、积分确认 | 仅 S1 单源，未实机走查 | 同上 |
| 21 | 示例页面可达 + 示例成片可核验 | 页面抓取连接超时（WinError 10060，not-collected）；正文只有图片，无成片文件/链接；27 张图未 OCR | 不引用「生成效果」；只描述提示词写法 |
| 22 | 圆明园「用 Blender 搭建三维场景」细节 | 多家报道确认「代码搭建三维世界」，未见独立来源提 Blender | 引用整体案例时注明该细节为源文单源 |
| 23 | 「抖音上点赞百万」等热度数字 | 作品存在已确认，点赞量级无独立来源、无截点 | 不引用热度数字 |
| 24 | 训练营报名路径、平台、课程内容 | 仅 S1 单源；报名问卷与公众号菜单未访问 | 标「活动信息以官方公众号当前页面为准」 |
| 25 | 「Three.js Shaders」为唯一官方 Skill 名称 | Three.js 着色器能力真实；但同名/近名 Agent Skill 有多套社区实现 | 写「社区有同名/近名技能，非唯一官方命名」 |

## 4. 未采集 / 失败项

- 示例页面 `https://37px2w0bnh6pi1ewp5k.traesite.bytedance.net/`：连接超时（WinError 10060）；
- 源文 27 张内容区图片：未做 OCR，不据图推断；
- 示例提示词产出的成片与可编辑源工程：未公开链接，未获取；
- 训练营报名页与公众号菜单：未访问；
- 剪映 / 漫剧插件实际界面与授权/积分流程：未实机走查。

## 5. 引用纪律

1. 引用**技术概念**（Code-to-Video 定义、对比、六类、Manim/Remotion/HyperFrames/Seedance 2.5）可标 ✅，并保留 S 来源；
2. 引用**插件功能、上架状态、授权与积分**必须标「源文单源」；
3. 不把文中**示例规格**（30 秒、1920×1080、30 fps、停 1.5/2/3 秒）写成行业标准或平台硬性要求；
4. 不引用**热度数字**（「点赞百万」）作为成效证据；
5. 源文没有提效倍数、成本或工时数据——不要替它补「省了多少」。

## 6. 失效与复核触发器（`stale_after: 2027-03-16`）

- 训练营两讲结束（2026-12-24）后，F-058/F-059 转为历史活动信息；
- 若 TRAE 官方插件市场/文档出现或下架「剪映」「漫剧创作工具」，立即重评核验项 18–20；
- 若拿到示例成片或可访问的示例页面，重评核验项 21；
- 若 Remotion / HyperFrames / Three.js 的 Skill 名称或安装方式变更，重评核验项 10、25。

返回 [00 概览](00-overview.md)；查看 [insights.md](../insights.md)、[patterns.md](../patterns.md)。
