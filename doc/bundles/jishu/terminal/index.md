---
okf_version: "0.2"
type: group
title: "💻 终端渲染与 TUI 生态"
description: "终端渲染与 TUI 生态——富文本渲染库、终端 UI 框架及其卫星工具链"
---

# 💻 终端渲染与 TUI 生态

本域存放终端渲染与终端用户界面（TUI）相关的知识包，覆盖 rich 终端富文本渲染库、textual 异步消息驱动 TUI 框架，以及围绕二者生长的卫星工具（CLI 增强、日志查看、自动 TUI 表单、Web 化发布等），构成从终端渲染协议到全屏交互应用再到浏览器发布的完整技术栈。

## 域内分组导航

| 分组 | 一句话简介 |
|------|-----------|
| [🖥️ Textualize 终端生态](textualize/index.md) | rich 终端渲染库与 textual TUI 框架及 7 个卫星工具的源码中文教程——渲染协议、消息泵、CSS/Worker/Driver 基础设施 |
| [⌨️ OpenTUI 终端 UI](opentui/index.md) | TypeScript API 与 Zig native core 协作的终端 UI 技术栈——Core、React/Solid bindings、布局渲染、交互与测试 |
| [⌨️ argcomplete CLI 补全](argcomplete/index.md) | 基于官网文档与源码快照的 argparse shell 补全教程——激活协议、发现器流程、补全器体系、多 shell 集成与设计取舍 |

```{toctree}
:hidden:
:maxdepth: 7

textualize/index
opentui/index
argcomplete/index
```
