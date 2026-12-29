---
type: Example
title: 最小可用补全
description: 五步给一个 argparse 脚本接上 Tab 补全：写标记、调用 autocomplete、注册、验证、排错入口。
tags: [argcomplete, example, quickstart]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-docs
    resource: /references/official-documentation.md
    title: argcomplete 官方文档登记
---

# 最小可用补全

## 第 1 步：写脚本

把标记放在**前 1024 字节**内——实践中写第二行注释最稳：

```python
#!/usr/bin/env python
# PYTHON_ARGCOMPLETE_OK
import argparse

import argcomplete


def main():
    parser = argparse.ArgumentParser(description="演示 argcomplete 的最小程序")
    parser.add_argument("--org", choices=["kubernetes", "python", "torvalds"])
    parser.add_argument("repo", help="仓库名")
    parser.add_argument("branch", help="分支名")
    argcomplete.autocomplete(parser)
    args = parser.parse_args()
    print(args)


if __name__ == "__main__":
    main()
```

`argcomplete.autocomplete(parser)` 必须放在 `parse_args()` **之前**：补全模式下它会在打印候选后直接退出，正常模式下则立即返回，继续走 `parse_args()`。

## 第 2 步：确认零成本

不带任何补全环境变量直接运行，行为与未接入时一致：

```bash
python demo.py --org python myrepo main
```

原因见[激活协议](../concepts/01-activation-protocol.md)：环境里没有 `_ARGCOMPLETE` 时 `__call__` 立刻 `return`。

## 第 3 步：手工复现一次补全

不依赖 shell 注册，直接构造环境变量：

```bash
COMP_LINE='python demo.py --org k' COMP_POINT=22 _ARGCOMPLETE=2 python demo.py 8>&1 1>/dev/null | cat -v
```

预期看到 `kubernetes`，若候选多于一个则以 `^K`（`\013`）分隔。要点有三：

- `COMP_POINT` 是光标字符偏移（不是字节偏移），必须与 `COMP_LINE[:point]` 的切片一致；
- `_ARGCOMPLETE` 告诉 Python 从第几个词开始取用户参数：`1` 对应 `<script> [args]`，`2` 对应 `python <script> [args]`，`3` 对应 `python -m <module> [args]`；本例 `COMP_LINE` 以 `python` 开头，故用 `2`（用 `1` 会把 `demo.py` 当成第一个参数，本例虽可能碰巧仍输出 `kubernetes`，但起点词已错位）；
- `8>&1` 把候选通道接回终端，`1>/dev/null` 丢弃程序自身输出。

`cat -v` 用来显式分隔符，否则垂直制表符在终端里不可见。

## 第 4 步：注册到 bash

```bash
eval "$(register-python-argcomplete demo.py)"
complete -p demo.py        # 查看已注册内容
```

注册名要与你实际的调用方式一致：以 `demo.py` 调用就注册 `demo.py`，以 `./demo.py` 调用就注册 `./demo.py`。只注册其一时，另一种调用方式不会触发补全——这条经常被误判为「补全失效」。

反注册：

```bash
complete -r demo.py
```

## 第 5 步：验证位置参数的补全

输入 `python demo.py ` 后按 Tab，应列出选项；输入 `python demo.py --org ` 后按 Tab，应只列出三个组织名；输入 `python demo.py --org python ` 后按 Tab，因 `repo` 没有补全器，落回默认文件补全。

此时若想给 `repo` 一个远端候选源，见[自定义补全器](02-custom-completer.md)。

## 常见偏差

| 现象 | 原因 |
|---|---|
| 按 Tab 毫无反应 | 注册名与调用方式不一致；或标记不在前 1024 字节内 |
| 补全项出现在错误位置 | `COMP_POINT` 用了字节数而非字符偏移（Python 按字符切片，含中文时最明显） |
| 终端被程序日志刷屏 | 未走 `8>&1 1>/dev/null`，或使用了 `_ARC_DEBUG` 之外的方式打开 stdout |
| 只补出文件 | 该参数没有 `choices` 也没有 `completer`，落回 `FilesCompleter` |

## 相关概念

- [激活协议](../concepts/01-activation-protocol.md)
- [各 shell 集成](../concepts/04-shell-integration.md)
- [故障排查](03-debugging-and-troubleshooting.md)

[^argcomplete-docs]: 标记位置、`autocomplete(parser)` 的调用时机与注册方式见官方文档，登记于[官方文档登记](../references/official-documentation.md)。
