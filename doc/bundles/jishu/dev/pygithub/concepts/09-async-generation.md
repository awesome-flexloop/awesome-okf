---
type: Concept
title: 异步包生成与迁移
description: CI 阶段 AST+正则生成 githubasyncio 镜像、同步→异步六条迁移规则、锁替换与 lazy 语义边界
tags: [pygithub, asyncio, async, code-generation, niquests, migration]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 09 异步包生成与迁移

## 源码仓只有同步实现

`async/pyproject.toml` 声明独立发行包 `PyGithub-asyncio`，依赖 `niquests>=3.12,<4`，`packages = ["githubasyncio", "githubasyncio.compat", "githubasyncio.requestlib"]`（F-076）。快照的 `async/` 目录仅含 `README.md`、`pyproject.toml`、`requirements/`、`tox.ini` 与 `scripts/generate_async.py`（6513 行），**不含 `githubasyncio/` 生成物**（F-076）。

`.github/workflows/ci.yml`（`gen-async` 作业）与 `_build-pkg.yml` 在生成/打包前依次执行 `scripts/sync_async.sh` 与 `python async/scripts/generate_async.py`（F-077）。`doc/async.rst` 说明生成器：

1. 发现直接或传递触网的方法；
2. 复制 `github/` 每个 `.py` 文件并做 AST + 正则变换：方法改 `async def`、I/O 调用加 `await`、触发懒加载的属性升级为可 await 属性；
3. 运行 `ruff` 清理输出，生成文件带 `# FILE AUTO GENERATED DO NOT TOUCH` 头。

`scripts/sync_async.sh` 用 `git ls-files` 过滤后经 tar 复制静态文件（文档、测试数据等）到 `async/`（F-077）。**不要手工编辑生成物**；新功能只改 `github/` 源码并补齐 `:calls:` / `:graphql:` 注解与 `tests/ReplayData` 磁带，异步测试由生成器一并产出并复用同一套回放数据（F-077、F-079）。

## 同步→异步六条规则

`doc/async.rst` 给出从同步代码迁移到 `githubasyncio` 的六条规则（F-078）：

| # | 同步写法 | 异步写法 |
|---|---|---|
| 1 | `from github import Github` | `from githubasyncio import Github` |
| 2 | `repo = g.get_repo("PyGithub/PyGithub")` | `repo = g.get_repo("PyGithub/PyGithub")`（仅拼 URL，无 HTTP、无需 await）；其余触网方法加 `await` |
| 3 | `print(repo.description)` | `print(await repo.description)`（`CompletableGithubObject` 上触发 `_completeIfNotSet` 的属性） |
| 4 | `for repo in user.get_repos():` | `async for repo in user.get_repos():` |
| 5 | `first = repos[0]` | `first = await repos.getitem(0)`（Python 不可隐式 await dunder `__getitem__`） |
| 6 | `with Github(auth=auth) as g:` | `async with Github(auth=auth) as g:` |

并发原语差异：同步 API 使用 `threading.Lock` 保护连接池，异步 API 替换为 `asyncio.Lock` 与 `niquests.AsyncSession`；**不要混用同步与异步 `Github` 实例**（F-042、F-078）。

## 两个语义边界

1. **`lazy=True` 在异步下无效**：`doc/examples/LazyMode.rst` 明确提示构造函数不可 await，因而无法实现急切补全；异步对象的补全由可 await 的属性触发（F-036、F-078）。
2. **导入路径口径冲突**：`doc/async.rst` 规则 1 写 `from github.asyncio import Github`，而同页示例、导入路径表、`async/README.md` 与 `async/pyproject.toml` 均为 `githubasyncio`。以发行包配置 `githubasyncio` 为准（F-080）。

## 测试与回放

同步测试使用 `unittest` + `vcrpy` + 自定义 `VcrSerializer` 读写 `tests/ReplayData/*.txt` 磁带，按方法、URL、请求头与 JSON 请求体匹配，并要求全部录制请求被使用；`tests/ReplayDataFiles.py` 检查无测试加载的孤儿文件（F-079）。异步测试在 `async/tests/` 生成并复用同一批回放数据（F-078）。本包未运行任何测试，详细边界见 [事实台账](../references/facts-and-verification.md)。

## 阅读地图

- 同步对象补全态机：[03 懒加载与条件更新](03-lazy-loading.md)
- 单源生成模式的可迁移抽象：[10 洞察与可迁移模式](10-insights-and-patterns.md)
