---
type: Concept
title: 发现器执行流程
description: 一次补全从 COMP_LINE 到候选列表的七步调用链，含 argparse 内省猴补丁、action 打桩、候选收集与格式化。
tags: [argcomplete, finder, argparse, internals]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: /references/source-snapshot.md
    title: argcomplete 源码快照登记
---

# 发现器执行流程

`CompletionFinder` 是补全的大脑。它既是可调用的补全器实例，也保存本次补全的状态。核心入口是 `__call__`，而 `argcomplete.autocomplete` 就是这个类的单例。

## 入口签名

```python
# 构造函数 CompletionFinder.__init__（finders.py:56-65）
CompletionFinder(
    argument_parser=None,
    always_complete_options=True,   # True / False / "long" / "short"
    exclude=None,
    validator=None,
    print_suppressed=False,
    default_completer=FilesCompleter(),
    append_space=None,              # 默认取 _ARGCOMPLETE_SUPPRESS_SPACE != "1"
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

`exit_method` 与 `output_stream` 只在 `__call__` 中出现，不属于构造函数参数；`__call__` 开头把其余构造相关参数回灌给 `self.__init__(...)`，因此两次补全之间不会残留上一次的 `exclude` 或 `validator`。注意构造函数里 `argument_parser` 可为 `None`，而 `__call__` 调用时必填。

参数语义要点：

- `always_complete_options`：控制「未输入 `-` 时是否提示选项」。`True` 短长选项都提示，`False` 都不提示，`"long"` 只提示长选项与无长选项形式的短选项，`"short"` 反之。
- `exclude`：从候选中剔除的字符串集合，用于隐藏不希望在 Tab 中出现的选项。
- `validator`：`(completion, prefix) -> bool`，只对补全器（含 `choices` 自动包装的 `ChoicesCompleter`）返回的候选做过滤；选项串与子命令名分别用 `startswith` 过滤，不经过 validator；默认实现是前缀匹配。
- `print_suppressed`：是否补全 `help=argparse.SUPPRESS` 的选项。
- `default_completer`：没有更具体补全器时的兜底，默认文件补全。

## 七步调用链

| # | 动作 | 关键细节 |
|---|---|---|
| 1 | 早退判断 | 环境无 `_ARGCOMPLETE` 直接 `return` |
| 2 | 打开输出通道 | 优先 `output_stream`，其次 `_ARGCOMPLETE_STDOUT_FILENAME`，最后 fd 8 |
| 3 | 读协议变量 | `_ARGCOMPLETE_IFS`（默认 `\013`）、`_ARGCOMPLETE_DFS`、`COMP_LINE`、`COMP_POINT` |
| 4 | 分词 | `_split_line` 得到前缀词的引号段、前缀、后缀、词列表、最后 wordbreak 位置、引号前文本 |
| 5 | 内省解析 | 给 `parser` 打补丁后以 `parse_known_args` 重放命令行 |
| 6 | 收集与过滤 | `collect_completions` → `filter_completions` → `quote_completions` |
| 7 | 格式化输出 | 按 shell 方言拼接、写出、`flush`、退出 |

第 4 步之后的起点索引由 `_ARGCOMPLETE` 决定：`int(os.environ["_ARGCOMPLETE"]) - 1` 作为切片的 `start`，`comp_words[start:]` 之后的词才是「用户参数」。

## argparse 内省：打补丁而非重写

`argparse` 不提供「当前解析到哪个 action」的公开接口，argcomplete 的做法是**运行期替换类**：

1. `_patch_argument_parser` 把每个 `parser` 的 `__class__` 换成 `MonkeyPatchedIntrospectiveArgumentParser`，该类型继承 `IntrospectiveArgumentParser` 与原类，从而在保留原行为的同时记录访问顺序。
2. 对每个 `action` 再派生一个子类，`__call__` 被替换成桩函数：非补全期照常调用原实现；补全期若原类是 `_SubParsersAction`，则先递归 patch 子解析器再执行。
3. 由此得到 `active_parsers`（被激活的解析器栈）与 `visited_positionals`（已走过的位置参数序列），用于判断「下一个位置参数是什么」。

这套机制的好处是零侵入：用户不需要改写 `parser`，也不需要额外声明。代价是依赖 `argparse` 私有结构（`_actions`、`_SubParsersAction`、`_get_positional_actions`），这也是仓库内保留 `packages/_argparse.py` 私有副本的原因之一。

## 副作用控制

补全期不能真的执行自定义 `action` 的副作用，否则可能写文件、发请求。因此 `CompletionFinder` 用 `self.completing` 标志把 action 调用替换成桩；只有被列入 `safe_actions` 的动作类才会在补全期真正执行。但 `action` 的 `type=` 转换器仍会在 `argparse` 解析已给出的参数值时实际执行（`packages/_argparse.py` 的 `take_action` 会调用 `self._get_values(...)`），因此 `type=` 函数应保持快速、无副作用。补全器在 `parsed_args` 中看到的字段值也来自这次解析。

```python
# 让自定义 action 在补全期也执行（默认安全动作之外）
argcomplete.safe_actions.add(MySafeAction)
```

理由是补全函数拿到的 `parsed_args` 需要这些字段。反过来，若某个 action 有远端副作用，就**不要**加入白名单。

## 重放命令行时的两个细节

- **吞异常**：解析在 `mute_stderr()` 中执行，且用 `try/except BaseException` 包住。补全时命令行往往是不完整的（比如只敲了 `--org`），抛错是常态，不能把 traceback 打到终端。
- **`--` 之后不补选项**：`if "--" in comp_words: self.always_complete_options = False`。这是 POSIX 语义：分隔符之后全部是位置参数。
- **`--option=PARTIAL`**：当光标词以 `parser.prefix_chars` 开头且含 `=` 时，会把 `--option` 追加到 `comp_words`，交给 `argparse` 处理缩写与别名，从而支持 `--org=<Tab>` 这类写法。

## 收集、过滤与引用

`collect_completions` 按固定顺序产生候选：

1. 选项串（`_get_option_completions`），受 `always_complete_options` 与当前前缀首字符约束；
2. 子命令名（当下一个位置参数是 `_SubParsersAction`）；
3. 当前活动 action 的补全器输出（`_complete_active_option`）。

随后 `filter_completions` 去重并按 `exclude` 剔除；`quote_completions` 依据当前引号状态与 `COMP_WORDBREAKS` 做转义，并在引号外、唯一候选且不以续接符结尾时追加空格（见[词法与引号](05-lexing-and-quoting.md)）。

`collect_completions`、`filter_completions`、`quote_completions` 都是公开方法，可在子类中覆写——这是扩展 argcomplete 行为而不改内部实现的推荐姿势。

## 相关概念

- [补全器体系](03-completers.md)
- [词法与引号](05-lexing-and-quoting.md)
- [设计取舍与洞察](06-design-lessons.md)
