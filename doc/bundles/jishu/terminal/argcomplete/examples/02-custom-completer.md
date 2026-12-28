---
type: Example
title: 自定义补全器
description: 三种返回形态、依赖已输入参数的补全、带描述文本、validator 过滤与 SuppressCompleter 关闭补全的完整写法。
tags: [argcomplete, example, completer]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: /references/source-snapshot.md
    title: argcomplete 源码快照登记
  - id: argcomplete-docs
    resource: /references/official-documentation.md
    title: argcomplete 官方文档登记
---

# 自定义补全器

## 场景

一个 `gh-org` 工具：先从固定组织表选组织，再按组织列出仓库，最后按仓库列出分支。仓库列表来自远端，并需要带一句说明。

## 完整程序

```python
#!/usr/bin/env python
# PYTHON_ARGCOMPLETE_OK
import argparse
import json
import urllib.request

import argcomplete
from argcomplete.completers import SuppressCompleter

ORGS = {"kubernetes": "Kubernetes 项目", "python": "CPython", "torvalds": "Linux"}


def orgs(prefix, **kwargs):
    """映射式：候选名 -> 描述，fish/zsh 会显示右侧说明。"""
    return {o: d for o, d in ORGS.items() if o.startswith(prefix)}


def repos(prefix, action, parser, parsed_args, **kwargs):
    """依赖已输入参数：只有 --org 已知时才发请求。"""
    org = getattr(parsed_args, "org", None)
    if not org:
        return []
    url = f"https://api.github.com/orgs/{org}/repos?per_page=100"
    try:
        with urllib.request.urlopen(url, timeout=1) as resp:
            names = [r["name"] for r in json.load(resp)]
    except Exception:
        argcomplete.warn("拉取仓库列表失败，退化为无候选")
        return []
    return [n for n in names if n.startswith(prefix)]


def branches(prefix, parsed_args, **kwargs):
    """位置参数的补全：需要 repo 已知，这里用本地占位表代替远端。"""
    repo = getattr(parsed_args, "repo", None)
    if not repo:
        return []
    return [b for b in ("main", "master", "develop") if b.startswith(prefix)]


def main():
    parser = argparse.ArgumentParser(prog="gh-org", description="演示自定义补全器")
    org = parser.add_argument("--org", metavar="ORG")
    org.completer = orgs
    repo = parser.add_argument("repo", help="仓库名")
    repo.completer = repos
    branch = parser.add_argument("branch", help="分支名")
    branch.completer = branches
    token = parser.add_argument("--debug-token", help="仅占位，不参与补全")
    token.completer = SuppressCompleter()

    argcomplete.autocomplete(parser)
    args = parser.parse_args()
    print(f"{args.org}/{args.repo}@{args.branch}")


if __name__ == "__main__":
    main()
```

`add_argument` 返回的就是 action 对象，因此既可以把返回值接到变量再赋 `.completer`，也可以直接链式写 `parser.add_argument(...).completer = f`；两种写法都是合法语句。

## 三个要点

**一、补全器是普通可调用对象**，唯一约束是接受关键字参数。除 `prefix` 外都可能用到 `action`、`parser`、`parsed_args`：

- `parsed_args` 中能拿到什么，取决于前面的参数是否被 `argparse` 认为「已满足」；
- 若某参数由自定义 action 类处理，需把该类加入 `argcomplete.safe_actions`，否则补全期不执行它，`parsed_args` 里就没有对应字段。

**二、返回值决定显示形态**。返回 `dict` 得到「候选 + 描述」，返回列表只有候选名，返回带 `.complete(prefix, index)` 的对象则走 readline 协议。

**三、远端查询要自设超时与兜底**。补全进程只启动一次，一次 5 秒的请求等于 5 秒内无法输入。示例用 `timeout=1`，失败时调用 `argcomplete.warn(...)` 后返回空列表。`warn` 会把提示直接写到调试流（进入补全后优先 fd 9，失败退回 `sys.stderr`），不受 `_ARC_DEBUG` 控制；它不会混入 fd 8 的候选串，但会在终端打断当前命令行。若只想在调试时记录信息，改用 `argcomplete.debug(...)`。

## validator：统一收紧候选

```python
argcomplete.autocomplete(
    parser,
    validator=lambda completion, prefix: prefix.lower() in completion.lower(),
)
```

这行把默认的「前缀匹配」改成「子串、忽略大小写」。validator 只作用于补全器产出的候选（包括 `choices` 自动包装成的 `ChoicesCompleter`）；选项串与子命令名分别由 `startswith` 过滤，不经过 validator。因此放宽 validator 只会影响值候选（可能列出本不属于当前前缀的值），不会改变选项串或子命令名的过滤方式。

## SuppressCompleter：显式关闭

`--debug-token` 这类值为机密的参数不应出现在 Tab 中。它与「不设置 completer」的区别是：后者会落回默认的 `FilesCompleter`，把当前目录文件名当候选暴露出来。

## 自定义补全器同样受 validator 过滤

默认 validator 会对所有补全器返回的候选按前缀裁剪，自定义函数返回的列表**同样会被裁剪**；`ChoicesCompleter` 自身也只是返回全部 `choices`，并不自行按前缀过滤。示例中每个函数显式 `startswith(prefix)` 只是减少无用候选，并不是让前缀匹配生效的必要条件。若传入自定义 `validator`（例如子串匹配），所有补全器的候选都按新规则过滤。

## 相关概念

- [补全器体系](../concepts/03-completers.md)
- [发现器执行流程](../concepts/02-completion-finder-flow.md)
- [公开 API 与协议变量速查](../references/api-surface.md)

[^argcomplete-source]: `validator`、`warn`、`safe_actions`、`SuppressCompleter` 的实际行为见 `finders.py`、`io.py` 与 `completers.py`，登记于[源码快照登记](../references/source-snapshot.md)。
[^argcomplete-docs]: 官方文档给出的补全器调用签名与参数说明，见[官方文档登记](../references/official-documentation.md)。
