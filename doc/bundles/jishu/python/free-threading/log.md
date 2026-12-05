# Python free-threading Bundle 变更日志

## 2026-12-05 — 初始版本

- 新建独立 bundle `jishu/python/free-threading`，与同组 `cpython`（解释器通用架构）形成「通用 → 专题」的分工。
- 主信源：PEP 703 / 779 / 803 / 805 正文，Python 3.15.2 官方文档（`howto/free-threading-python`、`howto/free-threading-extensions`、`howto/abi3t-migration`、`library/threadsafety`），SC 决议与 discuss.python.org 讨论帖，Language Summit 2026 记录。
- 覆盖 11 个概念文档 + 4 个示例文档 + 2 个参考文档。
- 技术覆盖：GIL 的三类不变量、PEP 703 四组机制（BRC/immortal/deferred/per-thread 引用计数、mimalloc+QSBR、ob_mutex+临界区+乐观读、STW GC）、Python 层线程安全语义、运行时开关与 GIL 回退排查、3.15 `abi3t` 打包、路线争议（PEP 805 "One CPython, not two"）。
- 与既有内容的差异化：同组 `cpython/python314/02-free-threading.md` 是 3.14 视角的原理章节；本 bundle 补齐 3.15 形态（`abi3t`、`PyCriticalSection` 公共 API、`PyGILState` 软弃用、macOS 默认捆绑）与「该不该用」的决策方法，并单列一篇路线争议取证。
- 勘误记录：既有 3.14 章节中的 `Py_MOD_FREE_THREADED` 标记为早期草案名，官方最终形态是 `Py_mod_gil` 模块槽取值 `Py_MOD_GIL_NOT_USED` / `Py_MOD_GIL_USED`；本包按官方文档口径书写。
