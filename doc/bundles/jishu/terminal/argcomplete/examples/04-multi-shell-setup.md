---
type: Example
title: 多 shell 安装
description: register-python-argcomplete 的选项全集，以及 bash、zsh、fish、PowerShell、tcsh 的最小安装片段与全局补全步骤。
tags: [argcomplete, example, bash, zsh, fish, powershell, tcsh]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-docs
    resource: /references/official-documentation.md
    title: argcomplete 官方文档登记
  - id: argcomplete-source
    resource: /references/source-snapshot.md
    title: argcomplete 源码快照登记
---

# 多 shell 安装

## register-python-argcomplete 的选项

| 选项 | 作用 |
|---|---|
| `-s` / `--shell {bash,zsh,tcsh,fish,powershell}` | 输出对应 shell 的代码，默认 `bash` |
| `--no-defaults` | 无匹配时不回退到 readline 默认补全（仅 bash 生效） |
| `--complete-arguments ...` | 直接指定传给 `complete` 的参数，**会丢弃默认选项**（仅 bash 生效） |
| `-e` / `--external-argcomplete-script` | 指定外部 argcomplete 脚本，用于包装命令的补全 |
| `executable ...` | 一个或多个目标命令名（`nargs="+"`），仅当以该名字调用时生效 |

一个便捷用法是让注册器自己输出 shell 判定结果：

```bash
eval "$(register-python-argcomplete -s "$(basename "$SHELL")" my-python-app)"
```

## bash

```bash
eval "$(register-python-argcomplete my-python-app)"
```

全局模式（覆盖 `python script.py`、`python -m module` 与 shim）：

```bash
# 1) 确认 bash >= 4.2 且已安装 bash-completion
# 2) 安装补全脚本
activate-global-python-argcomplete          # 系统级
activate-global-python-argcomplete --user   # 用户级
# 3) 在启动文件里 source 对应文件后重开终端
```

`activate-global-python-argcomplete` 的可选项：`--user`（装到用户目录）、`--dest`（指定目录，须已存在）、`-y`（所有询问自动回答 yes）。

## zsh

单命令：

```zsh
autoload -U bashcompinit
bashcompinit
eval "$(register-python-argcomplete my-python-app)"
```

全局：

```bash
activate-global-python-argcomplete --dest=- > ~/.python-argcomplete.zsh
```

```zsh
# ~/.zshrc
source ~/.python-argcomplete.zsh
compdef _python-argcomplete python
```

描述列与 `nospace` 需要 zsh ≥ 5.1；希望选项排在位置参数之后时追加 `zstyle ":completion:*" tag-order "options:-"`。

## fish

```fish
register-python-argcomplete -s fish my-python-app | source
```

fish 路径下的关键差异是 `_ARGCOMPLETE_DFS` 为制表符，因此补全函数返回 `dict` 时右侧描述会显示在 fish 的帮助列。fish 支持属 `contrib` 范围。

## PowerShell

```powershell
register-python-argcomplete -s powershell my-python-app | Invoke-Expression
```

PowerShell 不使用 fd 8，而是由 `_ARGCOMPLETE_STDOUT_FILENAME` 指定的临时文件传回候选，按 UTF-8 解码。因此若终端出现中文乱码，先查编码而非补全逻辑。

## tcsh

```tcsh
eval `register-python-argcomplete -s tcsh my-python-app`
```

实际执行由 `python-argcomplete-tcsh` 驱动，同属 `contrib`。

## 选择建议

| 目标 | 做法 |
|---|---|
| 只装一个命令、确定调用名 | 单命令注册，开销最小 |
| 分发脚本给他人、调用方式不可控 | 全局补全 + 文件头标记 |
| 需要在子命令下补全远端资源 | 仍用全局补全，把逻辑放进 `completer` |
| Windows 环境 | PowerShell 驱动 + 自定义补全器（`FilesCompleter` 依赖 bash） |

## 相关概念

- [各 shell 集成](../concepts/04-shell-integration.md)
- [激活协议](../concepts/01-activation-protocol.md)
- [故障排查](03-debugging-and-troubleshooting.md)

[^argcomplete-docs]: 安装片段、版本门槛与 `tag-order` 建议见官方文档，登记于[官方文档登记](../references/official-documentation.md)。
[^argcomplete-source]: 选项集合取自 `scripts/register_python_argcomplete.py` 与 `scripts/activate_global_python_argcomplete.py`，登记于[源码快照登记](../references/source-snapshot.md)。
