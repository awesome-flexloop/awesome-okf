---
type: Example
title: 故障排查
description: 按症状定位 argcomplete 失效原因：注册名不匹配、标记位置、COMP_POINT 字符偏移、bash 版本、程序输出污染、PowerShell 编码。
tags: [argcomplete, example, debugging, troubleshooting]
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

# 故障排查

## 排查顺序

先分清问题出在**shell 侧（是否触发）**还是**Python 侧（候选是否正确）**。分界线是手工复现：若能手工产出正确候选，问题在注册与 shell 配置；若手工也不对，问题在脚本与补全器。

```bash
COMP_LINE='demo.py --org k' COMP_POINT=15 _ARGCOMPLETE=1 python demo.py 8>&1 1>/dev/null | cat -v
```

## 症状对照表

| 症状 | 首查项 | 处置 |
|---|---|---|
| 按 Tab 完全无反应 | 注册名与调用方式是否一致 | `complete -p demo.py` 查注册；`./demo.py` 与 `demo.py` 视为不同命令 |
| 无反应且脚本首部很长 | 标记是否在前 1024 字节内 | 把 `PYTHON_ARGCOMPLETE_OK` 移到文件头部注释 |
| 无反应且用全局模式 | bash 版本与 `_python-argcomplete` 是否加载 | `bash --version` ≥ 4.2；macOS 自带 3.2 需改用 zsh 或新版 bash；确认安装脚本被 source/加载（系统常由 `bash-completion` 目录加载） |
| 候选出现但位置错位 | `COMP_POINT` 是否为字符偏移 | Python 按字符索引切片；含中文或 emoji 时不要按字节数设置 |
| 只补出文件名 | 该参数没有 `choices` 也没有 `completer` | 显式挂补全器，或用 `SuppressCompleter` 关闭 |
| 终端被日志刷屏 | 程序自身写 stdout/stderr | 确认走 `8>&1 1>/dev/null`；检查是否有 `print` 在补全路径上 |
| `python -m 模块` 不生效 | 全局补全是否安装、模块是否可导入 | 用全局模式；先 `python -m 模块 --help` 确认可运行 |
| PowerShell 中文乱码 | 输出编码 | 走 `_ARGCOMPLETE_STDOUT_FILENAME` 临时文件路径，按 UTF-8 写入 |
| zsh 描述列缺失 | zsh 版本 | 需 ≥ 5.1 |

## 打开内部调试

```bash
_ARC_DEBUG=1 COMP_LINE='demo.py --org k' COMP_POINT=15 _ARGCOMPLETE=1 python demo.py 8>&1 1>/dev/null
```

`_ARC_DEBUG` 打开后，`debug()` 才会输出；`debug_stream` 初始为 `sys.stderr`，进入补全后 `_init_debug_stream` 优先接 fd 9，失败则退回 `sys.stderr`。shell 驱动在调试模式下把 fd 9 接到终端 stderr，并把程序 stdout/stderr 也导向 fd 9，因此可以看到：读到哪些协议变量、分词结果、激活的解析器与位置参数、每个补全器返回了什么。

注意官方文档的提醒：调试模式下 shell 侧的 `COMP_LINE` 合成状态会被打乱，因此**调试只能用这种手工命令**，不要在真实 Tab 场景下期待完整流程。

## 两个诊断动作

**反注册再注册**，排除多条 `complete` 规则叠加：

```bash
complete -r demo.py
eval "$(register-python-argcomplete demo.py)"
```

**打印注册代码原文**，确认生成的是你以为的东西：

```bash
register-python-argcomplete demo.py
```

该命令只输出代码、不执行；若输出涉及 `-o nospace`、`-o default` 等选项，可直接对照[各 shell 集成](../concepts/04-shell-integration.md)。

## 不要把异常当补全失败

补全期命令行通常不完整（例如只敲了 `--org`），`argparse` 抛 `SystemExit` 属正常路径，argcomplete 在 `mute_stderr()` 上下文内解析，并用 `try/except BaseException` 吞掉解析异常继续收集候选。若你自定义的补全器抛异常，则**不会**被 argcomplete 捕获：异常从补全进程抛出并以非零码退出；shell 正常补全时 stderr 被重定向，终端通常只表现为无候选，打开 `_ARC_DEBUG`（或手工复现且不重定向 stderr）才能看到 traceback。也可在函数内部用 `argcomplete.debug(...)` 打点。

## 相关概念

- [激活协议](../concepts/01-activation-protocol.md)
- [各 shell 集成](../concepts/04-shell-integration.md)
- [最小可用补全](01-quickstart.md)

[^argcomplete-source]: 早退条件、`mute_stderr`、`debug`、fd 9 与 1024 字节扫描的实现见 `finders.py`、`io.py` 与 `bash_completion.d/_python-argcomplete`，登记于[源码快照登记](../references/source-snapshot.md)。
[^argcomplete-docs]: bash 4.2 门槛、zsh 5.1 门槛与 `_ARC_DEBUG` 的副作用见官方文档，登记于[官方文档登记](../references/official-documentation.md)。
