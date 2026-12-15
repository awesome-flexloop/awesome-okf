---
type: Index
title: argcomplete 概念教程索引
description: 7 篇概念文档的顺序导览，从定位、协议、执行流程到补全器、shell 集成、词法与设计取舍。
tags: [argcomplete, index]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
status: stable
---

# 概念教程索引

按「先边界、再协议、后实现、终取舍」的顺序阅读：

| # | 页面 | 一句话内容 |
|---|------|-----------|
| 00 | [生态与定位](00-overview.md) | argcomplete 是什么、由哪两部分组成、版本与许可证坐标 |
| 01 | [激活协议](01-activation-protocol.md) | 环境变量、fd 8/fd 9、分隔符与退出方式构成的跨语言契约 |
| 02 | [发现器执行流程](02-completion-finder-flow.md) | 一次补全从 `COMP_LINE` 到候选列表的完整调用链 |
| 03 | [补全器体系](03-completers.md) | 内置补全器、解析优先序、自定义协议与 validator |
| 04 | [各 shell 集成](04-shell-integration.md) | bash/zsh/fish/tcsh/powershell 的注册方式与全局补全 |
| 05 | [词法与引号](05-lexing-and-quoting.md) | 分词、wordbreak、引号转义与空格追加规则 |
| 06 | [设计取舍与洞察](06-design-lessons.md) | 六条可复用的工程结论及其代价 |

```{toctree}
:hidden:
:maxdepth: 2

00-overview
01-activation-protocol
02-completion-finder-flow
03-completers
04-shell-integration
05-lexing-and-quoting
06-design-lessons
```
