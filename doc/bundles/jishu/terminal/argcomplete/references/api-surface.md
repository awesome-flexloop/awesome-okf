---
type: Reference
title: 公开 API 与协议变量速查
description: argcomplete 对外导出符号表、CompletionFinder 调用签名、输出格式与退出码，含模块导入行号。
tags: [argcomplete, reference, api]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: https://github.com/kislyuk/argcomplete/blob/34851e082137050ef27ea75971b582d2cf14197c/argcomplete/__init__.py
    title: argcomplete/__init__.py（门面模块）
---

# 公开 API 与协议变量速查

## 导出符号

`argcomplete/__init__.py`（833 B）的全部对外符号，按导入行顺序：

| 行 | 符号 | 来源模块 | 用途 |
|---|---|---|---|
| 8 | `completers` | `.completers` | 子模块本身，便于 `argcomplete.completers.X` |
| 9 | `ChoicesCompleter` | `.completers` | 从 `choices` 生成候选 |
| 9 | `DirectoriesCompleter` | `.completers` | 只补目录 |
| 9 | `EnvironCompleter` | `.completers` | 补环境变量名（`ChoicesCompleter(os.environ)` 常量实例） |
| 9 | `FilesCompleter` | `.completers` | 补文件（借 bash `compgen`） |
| 9 | `SuppressCompleter` | `.completers` | 关闭某参数的补全 |
| 10 | `ArgcompleteException` | `.exceptions` | 唯一异常类型 |
| 11 | `CompletionFinder` | `.finders` | 补全器主类 |
| 11 | `ExclusiveCompletionFinder` | `.finders` | 排他补全变体 |
| 11 | `safe_actions` | `.finders` | 允许在补全期执行的 action 类集合 |
| 12 | `debug` | `.io` | 写调试信息（受 `_ARC_DEBUG` 控制） |
| 12 | `mute_stderr` | `.io` | 静音上下文管理器 |
| 12 | `warn` | `.io` | 用户可见告警，直接写到调试流（不受 `_ARC_DEBUG` 控制、无静音开关） |
| 13 | `split_line` | `.lexers` | 命令行切分（公开版，五元组） |
| 14 | `get_num_consumed_args` | `.packages._argparse` | 计算某 action 已消费的参数个数 |
| 15 | `shellcode` | `.shell_integration` | 生成各 shell 注册代码 |
| 17 | `autocomplete` | 本模块 | `CompletionFinder()` 单例，日常入口 |

## CompletionFinder 调用签名

```python
# 构造函数 CompletionFinder.__init__（finders.py:56-65）
CompletionFinder(
    argument_parser=None,
    always_complete_options=True,   # True | False | "long" | "short"
    exclude=None,
    validator=None,                 # (completion, prefix) -> bool
    print_suppressed=False,
    default_completer=FilesCompleter(),
    append_space=None,
)

# 补全入口 CompletionFinder.__call__（finders.py:81-92）
__call__(
    argument_parser,                # 必填，无默认值
    always_complete_options=True,
    exit_method=os._exit,
    output_stream=None,
    exclude=None,
    validator=None,
    print_suppressed=False,
    append_space=None,
    default_completer=FilesCompleter(),
)
```

`exit_method` 与 `output_stream` 只在 `__call__` 中出现；`__call__` 开头把其余构造相关参数回灌 `self.__init__(...)`，因此每次补全都从干净状态开始。可覆写的公开方法：`collect_completions`、`filter_completions`、`quote_completions`。

`ExclusiveCompletionFinder`（`finders.py` 第 690 行）继承 `CompletionFinder` 并覆写 `_action_allowed`：当 action 已记录在 `parser._seen_non_default_actions` 中时，不再参与补全；`_AppendAction` 与 `_AppendConstAction` 例外，仍允许重复补全。它按 action 是否已出现过去重，而不是「某个补全器给出候选后就停止其它来源」。

## 协议变量

变量的完整语义见[激活协议](../concepts/01-activation-protocol.md)，此处只列名字，便于对照源码检索：

| 变量 | 读取方位置 |
|---|---|
| `_ARGCOMPLETE` | `CompletionFinder.__call__`（起点索引与早退判断） |
| `_ARGCOMPLETE_IFS` | `CompletionFinder.__call__`（默认 `\013`，长度须为 1） |
| `_ARGCOMPLETE_DFS` | `CompletionFinder.__call__`（可选，长度须为 1） |
| `_ARGCOMPLETE_STDOUT_FILENAME` | `CompletionFinder.__call__`（替代 fd 8） |
| `_ARGCOMPLETE_SUPPRESS_SPACE` | `CompletionFinder.__init__`（`append_space is None` 时读取，`finders.py:77-79`） |
| `_ARGCOMPLETE_SHELL` | `CompletionFinder.__call__`（PowerShell 输出文件编码）、`_get_completions` 与 `quote_completions`（方言与转义）；由 bash/zsh/fish/PowerShell 驱动写入 |
| `_ARGCOMPLETE_COMP_WORDBREAKS` | `lexers._split_line` 分词器构造（缺失时取 `""`） |
| `COMP_LINE` / `COMP_POINT` | `CompletionFinder.__call__` |
| `_ARC_DEBUG` | `io` 模块导入时读取（`io.py:8`），并影响 shell 驱动的重定向 |

## 输出与退出码

| 场景 | 行为 |
|---|---|
| 正常输出 | 候选用 IFS 连接后写 fd 8（或 `_ARGCOMPLETE_STDOUT_FILENAME`），flush 后 `exit_method(0)` |
| 带描述（fish） | 每项为 `候选<DFS>描述` |
| 带描述（zsh） | 每项为 `候选:描述` |
| 无 `_ARGCOMPLETE` | 立即 `return`，不写任何字节 |
| fd 8 不可用 | 调试信息「Unable to open fd 8 for writing」，退出码 1 |
| IFS 长度 ≠ 1，或非空 DFS 长度 ≠ 1 | 退出码 1 |
| `COMP_POINT` 非整数 | 退出码 1 |

## 相关概念

- [激活协议](../concepts/01-activation-protocol.md)
- [补全器体系](../concepts/03-completers.md)
- [源码快照登记](source-snapshot.md)
