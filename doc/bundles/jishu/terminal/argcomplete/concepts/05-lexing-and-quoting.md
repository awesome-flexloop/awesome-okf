---
type: Concept
title: 词法与引号
description: COMP_LINE 如何被切成待补全词、wordbreak 为何要与 readline 对齐、引号内的转义规则与唯一候选的空格追加条件。
tags: [argcomplete, lexing, shlex, quoting]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: /references/source-snapshot.md
    title: argcomplete 源码快照登记
---

# 词法与引号

补全的第一个技术动作不是「找候选」，而是「判断用户在补哪个词、已经输入了什么、外面有没有引号」。这一步做错，后面全错：候选看起来对，但插入位置偏一格。

## 切分结果

`lexers.split_line(line, point)` 以光标位置 `point` 为界，把整行切成两半，返回五元组：

| 位置 | 名称 | 含义 |
|---|---|---|
| 0 | `prequote` | 当前词的引号前缀片段，用于判断是否在引号内 |
| 1 | `prefix` | 光标前已输入的词片段 |
| 2 | `suffix` | 光标后的同一词剩余片段 |
| 3 | `words` | 除当前词外的完整词列表，交由 `argparse` 重放 |
| 4 | `last_wordbreak_pos` | 最后一个 wordbreak 字符的位置 |

模块内部另有 `_split_line`，在上述五元组之外再返回第 6 项 `word_before_quote`——它记录引号前的词片段，用于 bash 的「引号内只补后缀」逻辑。

## 为什么不用标准库 shlex

argcomplete 使用 `packages/_shlex.py` 这份 vendored 副本，并让分词规则跟随 shell 的 `COMP_WORDBREAKS`：

- bash 把 `=`、`:`、`@` 等字符也算作词边界，readline 按这套边界定位插入点；
- 若 Python 侧按标准 `shlex` 的纯空白分词，两边对「词」的定义不一致，插入位置就会错位；
- 因此 shell 侧把 `COMP_WORDBREAKS` 原样写入 `_ARGCOMPLETE_COMP_WORDBREAKS`，Python 侧据此构造分词器；变量缺失时退回内置默认串。

`packages/` 里同时存在 `_argparse.py`，两者同属「把与解释器版本相关的行为钉住」这一策略。

## 引号内的补全

当 `prequote` 非空（用户已经敲了 `"`、`'` 或未闭合的引号）时：

1. 已在引号内的部分不再重复转义，只对 `prefix` 之后新增的字符做处理；
2. 候选插入点取 `last_wordbreak_pos` 之后，避免把 `--opt=` 的前缀整体替换；
3. 若当前词带 `word_before_quote`，则只补「引号内那一段」，这正是 bash 用户输入 `--opt="foo` 时的期望。

zsh 不走这套转义：它把候选与描述一起交给 `_describe`，由 zsh 自己做引用，因此 `bashcode` 在 zsh 分支里显式改用 `_describe` 并关闭补全后的自动空格（`nospace`）。

## 唯一候选的空格追加

命中唯一候选时，多数人期望光标后自动补一个空格，便于继续输入下一个参数。argcomplete 的条件是：

- 默认追加；
- 若候选以 `/`、`:`、`=` 结尾，则**不**追加——这些是「还要继续输入」的续接符；
- 若 `_ARGCOMPLETE_SUPPRESS_SPACE` 等于 `"1"`，全部不追加（zsh 恒为该值，由 `nospace` 接管）；
- 也可在调用时传 `append_space=False` 关闭。

这条规则看似细节，实际决定补全是否「顺手」：少了空格要手动敲，多了空格会让用户无法继续在同一路径下补全。

## 多候选时的列表行为

`quote_completions` 之后，候选按 `_ARGCOMPLETE_IFS` 拼成一个字符串交给 shell。此时不再插入任何空格，由 shell 自己决定是显示列表还是填入公共前缀。因此：

- 「公共前缀自动补齐」由 readline/zsh 完成，argcomplete 不重复实现；
- 候选数量过多时没有内建分页与去抖，延迟完全取决于补全函数的耗时。

## 相关概念

- [发现器执行流程](02-completion-finder-flow.md)
- [激活协议](01-activation-protocol.md)
- [源码快照登记](../references/source-snapshot.md)
