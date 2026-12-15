---
type: Index
title: argcomplete 实战示例索引
description: 4 篇可直接照做的示例：最小可用、自定义补全器、故障排查、多 shell 安装。
tags: [argcomplete, examples, index]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
status: stable
---

# 实战示例索引

| # | 示例 | 适用场景 |
|---|------|---------|
| 01 | [最小可用补全](01-quickstart.md) | 从零给一个 `argparse` 脚本接上 Tab 补全并验证 |
| 02 | [自定义补全器](02-custom-completer.md) | 候选来自动态查询、需要描述文本或需要关闭补全 |
| 03 | [故障排查](03-debugging-and-troubleshooting.md) | Tab 没反应、补全内容错位、只对命令名生效等 |
| 04 | [多 shell 安装](04-multi-shell-setup.md) | bash/zsh/fish/PowerShell/tcsh 的注册代码与全局模式 |

所有示例都以「先能手工复现、再交给 shell」为顺序：手工复现用的是与 shell 完全相同的环境变量，因此排查时不依赖补全是否已注册成功。

```{toctree}
:hidden:
:maxdepth: 2

01-quickstart
02-custom-completer
03-debugging-and-troubleshooting
04-multi-shell-setup
```
