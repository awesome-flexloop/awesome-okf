---
type: Concept
title: 各 shell 集成
description: bash、zsh、fish、tcsh、PowerShell 的注册与全局补全方式，以及 shell 侧驱动脚本如何识别 python 脚本、模块与 pyenv/asdf 包装器。
tags: [argcomplete, bash, zsh, fish, powershell, tcsh]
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

# 各 shell 集成

`shell_integration.py` 的 `shellcode(shell)` 负责生成注册代码：bash 与 zsh 共享同一个 `bashcode` 字符串（该字符串自带 `#compdef` 头部，供 zsh 的 `compdef` 使用），fish、tcsh、PowerShell 各有独立实现，通过 `shell_codes` 映射分发。zsh 分支还会在共享代码之外追加 `zshcode`，补上 `_describe` 与 `nospace` 处理。

## bash：单命令注册

```bash
activate-global-python-argcomplete --help   # 先确认脚本可用
eval "$(register-python-argcomplete my-python-app)"
```

`register-python-argcomplete` 只输出注册代码，必须由 `eval` 执行或写入 shell 启动文件。注册范围有个容易踩的坑：**只有以注册名调用时才生效**，`./my-python-app`、`/path/to/my-python-app` 都不会触发。需要覆盖路径调用时改用全局补全。

## bash：全局补全

全局模式让 shell 在每次补全时自行探测目标文件，要求：

1. bash ≥ 4.2（`complete -D` 自该版本引入）；
2. 已安装 `bash-completion` 包；
3. 执行 `activate-global-python-argcomplete`（系统级）或 `activate-global-python-argcomplete --user`（用户级）安装 `_python-argcomplete`；
4. 在启动文件里 `source` 对应文件；
5. 目标脚本首部写入 `PYTHON_ARGCOMPLETE_OK`。

探测逻辑在 `bash_completion.d/_python-argcomplete` 内：

- `__python_argcomplete_scan_head` 只读文件头部 **1024 字节**查找魔法串，避免大文件被整读；
- 命中后由 `__python_argcomplete_run` 以 fd 8/fd 9 重定向启动目标程序；
- 若目标是 `python` 解释器本身，再用 `__python_argcomplete_scan_head_noerr` 检查随后的脚本或 `-m` 模块；
- 若目标是 pyenv 或 asdf 生成的 shim，解析到真实解释器路径后再判定；
- 判定为模块或 console script 时，先调用 `argcomplete._check_module` / `argcomplete._check_console_script` 做可用性预检，通过才继续补全。

## zsh

zsh 既可沿用 bash 的 `complete` 语义，也可使用原生补全。最小接法是桥接：

```zsh
autoload -U bashcompinit
bashcompinit
eval "$(register-python-argcomplete my-python-app)"
```

全局模式则把注册代码写入一个文件后 `source`，再用 `compdef` 把补全函数绑定到 `python` 与扫描脚本。官方注明 zsh **≥ 5.1** 才能正确处理帮助串与 `nospace`，老版本会丢失描述列。

一个体验细节：zsh 默认把选项排在位置参数之前，若希望「先补值、后补选项」，可追加

```zsh
zstyle ":completion:*" tag-order "options:-"
```

## fish

fish 通过 `__fish_*_complete` 系列函数注册，环境变量上与 bash 有两点差异：

- `_ARGCOMPLETE_DFS` 设为制表符 `\t`，因此候选输出为「名称 + TAB + 描述」，fish 直接显示为帮助文本；
- 分隔符与命令替换均按 fish 语法处理，`IFS` 设为换行。

fish 支持属 `contrib` 范围，文档给出的定位是「可用但不由维护者承诺」。

## tcsh 与 PowerShell

- **tcsh**：由 `python-argcomplete-tcsh` 驱动，属 contrib。
- **PowerShell**：不使用 fd 8，而是通过 `_ARGCOMPLETE_STDOUT_FILENAME` 指定临时文件，Python 侧按 UTF-8 写入，PowerShell 读取后转成 `CompletionResult`。这条路径的引号处理由 `test/test_powershell.py` 与 `powershell_quoting.ps1` 覆盖。

## 支持范围与选型建议

| 场景 | 建议 |
|---|---|
| Linux / macOS 日常使用 | bash 或 zsh + 全局补全，覆盖 `python -m` 与脚本 |
| 只发布一个命令 | 单命令注册即可，避免全局扫描开销 |
| Windows | 走 PowerShell 驱动；`FilesCompleter` 依赖 bash，需换自定义补全器 |
| 跨平台发行包 | 同时提供 bash/zsh 注册说明，fish 与 PowerShell 作为可选增强 |

## 相关概念

- [激活协议](01-activation-protocol.md)
- [多 shell 安装示例](../examples/04-multi-shell-setup.md)
- [官方文档登记](../references/official-documentation.md)

[^argcomplete-docs]: 注册命令、bash 4.2 与 zsh 5.1 版本门槛、`tag-order` 建议均见官方文档，登记于[官方文档登记](../references/official-documentation.md)。
[^argcomplete-source]: 驱动脚本的 1024 字节扫描、pyenv/asdf 解析与模块/脚本预检见 `bash_completion.d/_python-argcomplete`，登记于[源码快照登记](../references/source-snapshot.md)。
