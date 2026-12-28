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
- 因此 shell 侧把 `COMP_WORDBREAKS` 原样写入 `_ARGCOMPLETE_COMP_WORDBREAKS`，Python 侧据此构造分词器；变量缺失时取空串（不启用自定义 wordbreak），不回退到内置默认列表。

`packages/` 里同时存在 `_argparse.py`，两者同属「把与解释器版本相关的行为钉住」这一策略。

## 引号内外的转义

`quote_completions` 按 `cword_prequote`（引号状态）与 `_ARGCOMPLETE_SHELL` 选择转义与裁剪规则：

1. **不在引号内（`cword_prequote == ""`）**：若 `last_wordbreak_pos` 非空，先把每个候选裁剪为最后一个 wordbreak 之后的部分（对应 bash 的 `__ltrim_colon_completions` 行为，避免把 `--opt=` 等前缀重复插入）；随后转义反斜杠与 `();<>|&!` 等 bash 特殊字符（完整的 `special_chars` 集合）。
2. **双引号内（`prequote == '"'`）**：不按 wordbreak 裁剪，只额外转义 `"`、`` ` ``、`$`、`!`（连同反斜杠）。
3. **单引号内（`prequote == "'"`）**：不转义反斜杠，而是把每个 `'` 替换为 `'\''`，以闭合再重开单引号。
4. **bash 的引号前缀**：若当前词在开引号之前已有前缀（`word_before_quote` 非空），只把以该前缀开头的候选取其剩余后缀返回，由 readline 保留引号前已输入的部分。
5. **zsh**：只额外转义反斜杠与冒号（`_describe` 把冒号当描述分隔符）；描述与 `nospace` 由 shell 侧辅助函数 `__python_argcomplete_zsh` 调用 `_describe` 处理。zsh 驱动会设 `_ARGCOMPLETE_SUPPRESS_SPACE=1`，因此 Python 侧不追加尾随空格。

## 唯一候选的空格追加

命中唯一候选时，多数人期望光标后自动补一个空格，便于继续输入下一个参数。argcomplete 的条件是：

- 默认追加，但仅在引号外（`cword_prequote == ""`）且候选不以 `/`、`:`、`=` 结尾时执行；这些续接符表示「还要继续输入」；
- 若 `_ARGCOMPLETE_SUPPRESS_SPACE` 等于 `"1"`，`__init__` 中 `append_space` 默认为 `False`，全部不追加（zsh、fish、PowerShell 驱动恒设该值；zsh 把 `nospace` 交给 `_describe`/`compopt`）；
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
