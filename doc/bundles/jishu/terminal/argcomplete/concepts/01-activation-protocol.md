---
type: Concept
title: 激活协议
description: shell 与 Python 之间的补全契约——触发入口、环境变量、文件描述符、分隔符、退出方式与失败即中止的校验。
tags: [argcomplete, protocol, envvar, fd]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: /references/source-snapshot.md
    title: argcomplete 源码快照登记
  - id: argcomplete-api
    resource: /references/api-surface.md
    title: argcomplete 公开 API 与协议变量速查
---

# 激活协议

补全不是「调用一个函数」，而是一次带特殊环境的进程启动。理解这套契约后，任何语言都能实现同一协议的目标程序。

## 两种触发入口

| 入口 | 机制 | 生效范围 |
|---|---|---|
| 单命令注册 | `eval "$(register-python-argcomplete my-python-app)"` 生成 `complete` 指令 | 只对以注册名调用的命令生效；`./my-python-app` 与绝对路径调用不生效 |
| 全局补全 | shell 在每次补全时扫描可执行文件前 1024 字节，命中 `PYTHON_ARGCOMPLETE_OK` 则接管 | 所有打了标记的脚本，含 `python <script>` 与 `python -m <module>` |

bash 的全局模式依赖 `complete -D`，该选项自 bash 4.2 起提供；macOS 自带的 bash 3.2 不支持，官方建议改用 zsh 或通过 Homebrew 安装新版 bash。[^argcomplete-api]

## 环境变量表

| 变量 | 写入方 | 读取方 | 含义 |
|---|---|---|---|
| `COMP_LINE` | shell | Python | 当前完整命令行文本 |
| `COMP_POINT` | shell | Python | 光标在 `COMP_LINE` 中的字符偏移 |
| `COMP_TYPE` | bash | 传递给目标程序 | 补全触发类型（普通 Tab、列表、唯一补全等） |
| `_ARGCOMPLETE` | shell | Python | 参数起始索引：`1` 为 `<script> [args]`，`2` 为 `python <script> [args]`，`3` 为 `python -m <module> [args]` |
| `_ARGCOMPLETE_SHELL` | shell | Python | 取值 `bash` / `zsh` / `fish` / `powershell`，决定输出格式（各驱动按自身 shell 写入） |
| `_ARGCOMPLETE_COMP_WORDBREAKS` | bash | Python | bash 的 `COMP_WORDBREAKS`，用于与 readline 分词对齐 |
| `_ARGCOMPLETE_SUPPRESS_SPACE` | shell | Python | 为 `1` 时不追加尾随空格（zsh、fish、PowerShell 驱动恒设 `1`；bash 在可用 `compopt` 时设为 `1`） |
| `_ARGCOMPLETE_IFS` | shell | Python | 候选分隔符，默认 `\013`（垂直制表），**长度必须为 1** |
| `_ARGCOMPLETE_DFS` | shell | Python | 描述分隔符，fish 设为 `\t`，**长度必须为 1** |
| `_ARGCOMPLETE_STDOUT_FILENAME` | shell | Python | 用临时文件替代 fd 8 接收输出，PowerShell 走此路径且按 UTF-8 写入 |
| `PYTHONSAFEPATH` | shell 导出为 `1` | 解释器 | 不把脚本所在目录或当前目录前置到 `sys.path`，避免补全把工作目录里的同名模块导入 |
| `_ARC_DEBUG` | 用户 | 两侧 | 打开后 `debug()` 才输出；shell 驱动同时把 fd 9 与程序 stdout/stderr 接到终端 |

## 文件描述符分工

shell 侧统一用 `__python_argcomplete_run` 启动目标程序：

```bash
"$@" 8>&1 9>&2 1>/dev/null 2>&1 </dev/null
```

- **fd 8**：候选输出通道，Python 侧用 `os.fdopen(8, "w")` 打开。
- **fd 9**：调试输出通道，`CompletionFinder._init_debug_stream` 优先 `os.fdopen(9, "w")`，失败则退回 `sys.stderr`。
- **stdout/stderr**：非调试模式下全部丢弃，防止程序自身的打印污染候选流。
- **stdin**：接 `/dev/null`，因此补全期不能交互式提问。

当 `_ARC_DEBUG` 被设置时，stdout/stderr 改为接到 fd 9，便于在终端里看到内部状态；此时命令行合成状态会被打乱，官方文档也注明这是可预期的副作用。

## 输出格式

Python 侧把候选列表按 shell 方言拼接后一次写出并 `flush`：

| shell | 单条格式 |
|---|---|
| 通用（bash / tcsh / PowerShell） | `候选` |
| 设置 `_ARGCOMPLETE_DFS` 时（fish） | `候选<DFS>描述` |
| zsh | `候选:描述` |

随后 `output_stream.flush()`、刷新调试流，并以 `exit_method(0)` 结束。默认 `exit_method` 是 `os._exit`，即**跳过 `atexit` 回调与对象析构**：补全进程的目的只是打印，任何用户侧的清理逻辑都可能多打一行字或覆盖输出。需要正常退出语义时可传入 `exit_method=sys.exit`。

## 失败即中止的校验

`CompletionFinder.__call__` 在进入收集流程前有一组前置校验，任一不满足立即 `exit_method(1)`：

1. 环境里没有 `_ARGCOMPLETE`：直接 `return`——这是正常运行时最常见的情形，也解释了为什么把 `autocomplete(parser)` 放在 `parse_args()` 之前几乎没有成本。
2. fd 8 打不开且未提供 `_ARGCOMPLETE_STDOUT_FILENAME`：调试记录「Unable to open fd 8 for writing」，退出码 1。
3. `_ARGCOMPLETE_IFS` 长度不为 1：判定为非法分隔符，退出码 1。
4. `_ARGCOMPLETE_DFS` 长度不为 1：同上。
5. `COMP_POINT` 不是整数：退出码 1。

这五项都属于「协议输入不合法」而非「候选为空」。空候选是合法结果（补全列不出东西），协议非法则必须中止，否则会在终端里插入错位文本。

## 相关概念

- [发现器执行流程](02-completion-finder-flow.md)
- [各 shell 集成](04-shell-integration.md)
- [公开 API 与协议变量速查](../references/api-surface.md)

[^argcomplete-api]: 变量语义与取值来自 `finders.py` 的读取点与 `bash_completion.d/_python-argcomplete` 的写入点，逐项登记见[公开 API 与协议变量速查](../references/api-surface.md)。
