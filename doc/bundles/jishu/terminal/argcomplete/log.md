---
type: Log
title: argcomplete 知识包更新日志
description: 本 bundle 的建立、扩充与验证记录。
tags: [argcomplete, log]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
status: stable
---

# 更新日志

## 2026-12-28

- 按固定提交 `34851e082137050ef27ea75971b582d2cf14197c`（tag `v3.9.2`）的源码行号级复核结果订正全包：无独立 `zshcode`（bash/zsh 共用 `bashcode`，zsh 全局补全由 `fpath` 中的 `_python-argcomplete` 经 `#compdef -default-` 加载）；`FilesCompleter` 参数为 `allowednames`/`directories`；`ChoicesCompleter` 不自行按前缀过滤；validator 只作用于补全器候选；补全器异常不被吞掉；`warn()` 不受 `_ARC_DEBUG` 控制；`type=` 转换器在补全期仍会执行；`COMP_POINT` 为字符偏移；`CompletionFinder.__init__` 与 `__call__` 参数不同；`ExclusiveCompletionFinder` 按 `_seen_non_default_actions` 去重；`_ARGCOMPLETE_SHELL` 补 `fish`、`_ARC_DEBUG` 读取点等。
- 同步订正示例命令（快速上手改 `_ARGCOMPLETE=2`、故障排查改 `COMP_POINT=15`）、`zsh`/`tcsh` 支持说明、官方文档小节名与 `LICENSE.rst` 文件名、测试与包体体量比例。
- 验证：25 个登记文件字节数 25/25 与快照一致；关键行号与行为探针在 `py314` 下复核。

## 2026-12-14

- 建立本知识包：从官网文档 <https://kislyuk.github.io/argcomplete/> 与源码快照清点事实，形成 7 篇概念教程、4 篇实战示例与 3 份信源登记。
- 事实基线：`argcomplete` 包侧文件 `__init__.py`、`finders.py`、`completers.py`、`lexers.py`、`io.py`、`exceptions.py`、`shell_integration.py`，shell 侧 `bash_completion.d/_python-argcomplete`，文档侧 `README.rst`、`docs/index.rst`、`docs/examples/describe_github_user.py`、`Changes.rst`。
- 登记口径差异一例：`pyproject.toml` 写 `requires-python = ">=3.10"`，`README.rst` 写「requires Python 3.11+」。
- 验证状态：`process:seven-concepts-v` 复核事实与链接；本包通过仓库 `check-toctrees.py` 与 `check-bundles-index.py` 门禁。
