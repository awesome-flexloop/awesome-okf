---
type: Reference
title: 源码快照登记
description: 源码快照的位置、文件清单与字节数、版本与许可证坐标，以及本知识包明确未覆盖的范围。
tags: [argcomplete, reference, source]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-source
    resource: https://github.com/kislyuk/argcomplete/tree/34851e082137050ef27ea75971b582d2cf14197c
    title: argcomplete 上游源码（核对提交 34851e08）
---

# 源码快照登记

## 位置

- 上游仓库：<https://github.com/kislyuk/argcomplete>
- 核对提交：`34851e082137050ef27ea75971b582d2cf14197c`
- 性质：公开上游源码的只读参考快照；本知识包不随附源码本体。

## 包侧文件清单

| 文件 | 字节数 |
|---|---|
| `argcomplete/__init__.py` | 833 |
| `argcomplete/finders.py` | 31,696 |
| `argcomplete/completers.py` | 5,699 |
| `argcomplete/lexers.py` | 2,458 |
| `argcomplete/io.py` | 1,010 |
| `argcomplete/exceptions.py` | 149 |
| `argcomplete/shell_integration.py` | 6,722 |
| `argcomplete/packages/_argparse.py` | 19,172 |
| `argcomplete/packages/_shlex.py` | 13,132 |
| `argcomplete/bash_completion.d/_python-argcomplete` | 11,238 |
| `argcomplete/scripts/activate_global_python_argcomplete.py` | 6,715 |
| `argcomplete/scripts/register_python_argcomplete.py` | 2,322 |
| `argcomplete/_check_console_script.py` | 2,440 |
| `argcomplete/_check_module.py` | 2,198 |

## 文档与配置

| 文件 | 字节数 | 用途 |
|---|---|---|
| `README.rst` | 15,036 | 官网正文来源 |
| `Changes.rst` | 19,675 | 版本沿革 |
| `docs/index.rst` | 293 | Sphinx 入口（include README） |
| `docs/examples/describe_github_user.py` | 731 | 远端候选示例 |
| `contrib/README.rst` | 3,377 | 非支持 shell 的说明 |
| `pyproject.toml` | 2,528 | 打包元数据与 console scripts |
| `AGENTS.md` | 255 | 仓库内代理指引 |

## 测试与夹具

| 文件 | 字节数 |
|---|---|
| `test/test.py` | 89,013 |
| `test/test_powershell.py` | 6,477 |
| `test/test_contrib_shells.py` | 3,161 |
| `test/prog` | 2,263 |

登记的四份测试与夹具合计 100,914 B，与包侧 14 个文件合计 105,784 B 大致相当（约 0.95 倍），说明兼容性验证是该项目的主要成本来源：shell 版本差异、引号差异、PowerShell 编码差异都在测试里逐条固化。

## 版本与许可证坐标

| 项 | 取值 | 出处 |
|---|---|---|
| 打包后端 | `hatchling` + `hatch-vcs`（版本动态推导） | `pyproject.toml` |
| 声明最低 Python | `>=3.10` | `pyproject.toml` |
| 文档声明最低 Python | 3.11+ | `README.rst` |
| 许可证 | Apache License 2.0 | `README.rst`、`argcomplete/__init__.py` 头部 |
| 版权年 | 2012–2026（README）；2012–2023（`__init__.py` 头部） | 两处原文 |
| console scripts | `register-python-argcomplete`、`activate-global-python-argcomplete` | `pyproject.toml` |

## 本包未覆盖的范围

1. `Changes.rst` 的逐版本条目未逐条摘录，仅在需要版本门槛时引用；
2. `test/` 下测试用例未逐条解读，只据其规模判断兼容性成本；
3. `docs/conf.py`、`common.mk`、`Makefile` 等构建脚本未展开；
4. 仓库主干在此快照之后的变化不在范围内。

## 复核方法

```bash
# 逐文件字节数
ls -l <快照>/argcomplete/*.py <快照>/argcomplete/scripts/*.py
# 版本坐标
grep -n 'requires-python\|hatch-vcs\|version' <快照>/pyproject.toml
```

## 相关概念

- [官方文档登记](official-documentation.md)
- [公开 API 与协议变量速查](api-surface.md)
- [生态与定位](../concepts/00-overview.md)
