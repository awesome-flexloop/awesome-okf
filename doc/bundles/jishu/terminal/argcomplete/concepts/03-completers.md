---
type: Concept
title: 补全器体系
description: 补全器的解析优先序、调用协议、内置五种实现、validator 过滤与自定义写法要点。
tags: [argcomplete, completer, choices, files]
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

# 补全器体系

补全器（completer）是「给定当前前缀，返回若干候选」的可调用对象。argcomplete 只规定调用约定，不规定实现方式，因此既能用内置类，也能写成普通函数或映射。

## 解析优先序

对当前活动的 action，`_complete_active_option` 依次尝试三条来源，命中即停：

1. **`action.completer`**：显式挂载的补全器，优先级最高；
2. **`action.choices`**：自动包装为 `ChoicesCompleter(choices)`——但子命令动作（`_SubParsersAction`）不走这条，子命令名由解析器自身单独提供；
3. **`default_completer`**：构造 `CompletionFinder` 时传入，默认是 `FilesCompleter()`。若该选项此前已被满足（例如重复出现的开关）或没有可补的位置参数，则不产生候选。

`action.completer` 可直接赋值：

```python
parser.add_argument("--env-var1").completer = EnvironCompleter
```

## 调用协议

补全器以**全关键字参数**被调用，签名固定为：

```python
def __call__(self, *, prefix, action, parser, parsed_args):
    ...
```

- `prefix`：当前光标词已输入的部分；
- `action`：当前动作对象，可读取 `dest`、`option_strings`、`help`；
- `parser`：当前活动的解析器（子命令层级中是子解析器）；
- `parsed_args`：内省解析出的已知参数命名空间——因此补全函数可以依据前面已输入的选项改变候选（见 `safe_actions` 一节）。

返回值的三种形态：

| 返回形态 | 语义 |
|---|---|
| 字符串可迭代对象 | 只有候选名 |
| `Mapping[str, str]` | 候选名 → 描述文本，供 fish/zsh 显示帮助串 |
| 带 `.complete(prefix, index)` 的对象 | 兼容 readline 补全器协议 |

## 内置补全器

| 类 | 行为 | 要点 |
|---|---|---|
| `ChoicesCompleter` | 返回给定 `choices` 的全部项（非字符串会 `str()`） | 自身不按前缀过滤，由默认 validator 裁剪；对 `dict` 只取键 |
| `FilesCompleter` | 借 `bash -c "bind; compgen -A file"` 列出文件 | 构造参数为 `allowednames`（如 `["*.py"]` 或 `"py"`）与 `directories=True`；启用扩展名过滤时，仅在 `directories=True` 下附带目录候选；依赖系统中存在 bash |
| `_FilteredFilesCompleter` | 文件列表再按谓词过滤 | 内部基类，`DirectoriesCompleter` 即 `predicate=os.path.isdir` |
| `DirectoriesCompleter` | 只列目录 | 适合 `--output-dir` 一类参数 |
| `EnvironCompleter` | 列环境变量名 | 实现为 `ChoicesCompleter(os.environ)` 的常量实例 |
| `SuppressCompleter` | 不产生候选 | `suppress()` 返回 `True`，用于显式关闭某参数的补全 |

注意：`FilesCompleter` 通过子进程调用 bash 完成实际的 glob 与转义，因此它不适合在无 bash 的 Windows 环境使用；该实现也解释了为什么文件补全能自动遵守 shell 的转义规则。

## 自定义补全器

三种典型写法：

**函数式（返回列表）**——最简形式：

```python
def topics(prefix, **kwargs):
    return [t for t in ("alpha", "beta", "gamma") if t.startswith(prefix)]
```

按关键字参数调用时，`**kwargs` 可吸收 `action`、`parser`、`parsed_args`。

**映射式（带描述）**——返回 `dict` 即可让 fish/zsh 显示说明文字：

```python
def regions(prefix, **kwargs):
    return {r: r.upper() for r in ("cn-north", "cn-south", "us-east")
            if r.startswith(prefix)}
```

**生成器 + 远端查询**——需要注意补全进程只有一次机会，任何网络调用都会直接体现为 Tab 延迟；建议加超时并只取前若干条。

## validator 过滤

`validator` 是可选的最后一道闸门，签名 `(completion, prefix) -> bool`：

```python
argcomplete.autocomplete(parser, validator=lambda c, p: c.lower().startswith(p.lower()))
```

默认实现就是大小写敏感的前缀匹配。改成子串匹配、忽略大小写或加白名单，都在这一层完成，比在每个补全器里重复过滤更省事。注意 validator 只过滤补全器产出的候选（含 `choices` 自动包装的 `ChoicesCompleter`）；选项串与子命令名仍由 `startswith` 过滤，不经过 validator。

## 失败与提示

补全器内部若遇到可恢复问题（例如远端接口登录失败），用 `argcomplete.warn()` 输出提示。`warn()` 直接写到 `debug_stream`（进入补全后优先 fd 9，失败退回 `sys.stderr`），**不受 `_ARC_DEBUG` 控制、也没有静音开关**；由于候选走独立的 fd 8，它不会混入候选串，但在 bash/zsh 的真实 Tab 场景会打印到终端并打断命令行交互（PowerShell 驱动把 stderr 重定向到 `Out-Null`，通常看不到）。若只想记录调试日志，用仅在 `_ARC_DEBUG` 下输出的 `debug()`。真正不可恢复时才抛 `ArgcompleteException`。

## 相关概念

- [发现器执行流程](02-completion-finder-flow.md)
- [自定义补全器示例](../examples/02-custom-completer.md)
- [公开 API 与协议变量速查](../references/api-surface.md)

[^argcomplete-source]: 类定义与调用点行号见 `completers.py`（`BaseCompleter` 第 25 行、`ChoicesCompleter` 第 36 行、`FilesCompleter` 第 54 行、`DirectoriesCompleter` 第 140 行、`SuppressCompleter` 第 145 行）与 `finders.py` 的 `_complete_active_option`（第 421 行）。
[^argcomplete-docs]: 官方文档对自定义补全器与 `validator` 的说明，见[官方文档登记](../references/official-documentation.md)。
