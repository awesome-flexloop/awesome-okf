---
type: Reference
title: 官方信源登记——PEP、文档与追踪站
description: free-threading 主题下的一手资料清单，按「规范 / 文档 / 工具 / 追踪」四类组织并标注可信度
tags: [free-threading, 信源, pep, 文档]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:42:00+08:00" }
sources:
  - id: peps
    resource: https://peps.python.org/
    title: Python Enhancement Proposals
  - id: docs
    resource: https://docs.python.org/3.15/
    title: Python 3.15 Documentation
---

# 官方信源登记——PEP、文档与追踪站

## 一、规范类（最高可信度）

| 编号 | 标题 | 状态 | 作用 |
|---|---|---|---|
| [PEP 703](https://peps.python.org/pep-0703/) | Making the Global Interpreter Lock Optional in CPython | Final | 整个方案的总设计文档 |
| [PEP 779](https://peps.python.org/pep-0779/) | Criteria for supported status for free-threaded Python | Final | Phase II 的入场门槛（性能/内存/API/文档） |
| [PEP 803](https://peps.python.org/pep-0803/) | "abi3t": Stable ABI for Free-Threaded Builds | Final | 3.15 的稳定 ABI 方案 |
| [PEP 793](https://peps.python.org/pep-0793/) | PyModExport: A new entry point for C extension modules | Final | abi3t 的模块导出入口 |
| [PEP 820](https://peps.python.org/pep-0820/) | Unified slot system for the C API | Final | `PySlot` 结构 |
| [PEP 788](https://peps.python.org/pep-0788/) | Protecting the C API from interpreter finalization | Final | 解释器终结保护（配套新线程 API） |
| [PEP 697](https://peps.python.org/pep-0697/) | Limited C API for Extending Opaque Types | Final | 不透明类型下的实例内存访问 |
| [PEP 684](https://peps.python.org/pep-0684/) | A Per-Interpreter GIL | Final | 子解释器路线（对照参考） |
| [PEP 734](https://peps.python.org/pep-0734/) | Multiple Interpreters in the Stdlib | Final | `concurrent.interpreters` |
| [PEP 805](https://peps.python.org/pep-0805/) | Safe Parallel Python | **Draft** | 争议路线：对象状态 + ThreadGroup |
| [PEP 795](https://peps.python.org/pep-0795/) | Deep Immutability for Efficient Sharing and Concurrency Safety | Draft | 深不可变（与 805 相关） |

> 阅读顺序建议：703（为什么/怎么做）→ 779（什么时候算准备好）→ 803（怎么分发）→ 805（反对意见）。

## 二、官方文档（3.15）

| 文档 | 链接 | 关键内容 |
|---|---|---|
| Python support for free threading | [howto/free-threading-python](https://docs.python.org/3.15/howto/free-threading-python.html) | 安装、识别、线程安全、已知限制、内存增长原因 |
| C API Extension Support for Free Threading | [howto/free-threading-extensions](https://docs.python.org/3.15/howto/free-threading-extensions.html) | `Py_mod_gil`、借用引用、临界区、构建 |
| Migrating to Stable ABI for free threading | [howto/abi3t-migration](https://docs.python.org/3.15/howto/abi3t-migration.html) | abi3t 迁移实操 |
| Thread safety guarantees | [library/threadsafety](https://docs.python.org/3.15/library/threadsafety.html) | 内置类型的三档安全保证（3.14 新增） |
| What's New in 3.15 | [whatsnew/3.15](https://docs.python.org/3.15/whatsnew/3.15.html) | `abi3t`、`PyCriticalSection`、`PyGILState` 软弃用 |
| C API 同步原语 | [c-api/synchronization](https://docs.python.org/3.15/c-api/synchronization.html) | `PyMutex`、`PyCriticalSection` |
| 配置选项 | [using/configure](https://docs.python.org/3.15/using/configure.html) | `--disable-gil` |

## 三、工具与基准

| 工具 | 用途 | 链接 |
|---|---|---|
| pyperformance | 官方基准套件 | <https://github.com/python/pyperformance> |
| faster-cpython/benchmarking-public | 官方基准结果公开镜像 | <https://github.com/faster-cpython/benchmarking-public> |
| facebookexperimental/free-threading-benchmarking | Meta 的 FT 专项基准 | <https://github.com/facebookexperimental/free-threading-benchmarking> |
| pytest-run-parallel | 并发测试插件 | <https://github.com/Quansight-Labs/pytest-run-parallel> |
| pythoncapi-compat | 新 C API 的向后兼容垫片 | <https://github.com/python/pythoncapi-compat> |
| cibuildwheel | 跨平台轮子构建（3.14+ 支持 FT） | <https://github.com/pypa/cibuildwheel> |
| manylinux | 提供 `python3.15t` 等镜像 | <https://github.com/pypa/manylinux> |

## 四、追踪站（生态状态）

| 站点 | 覆盖 | 链接 |
|---|---|---|
| Python Free-Threading Guide | 包状态 + 安装指南 + 移植指南 + abi3t 示例 | <https://py-free-threading.github.io/tracking/> |
| free-threaded-wheels | 按包查 FT 轮子 | <https://hugovk.github.io/free-threaded-wheels/> |
| Installing a Free-Threaded Python | 各平台安装方式 | <https://py-free-threading.github.io/installing-cpython/> |
| Porting Extension Modules | 扩展移植指南 | <https://py-free-threading.github.io/porting/> |

## 五、治理与讨论（判断路线的必读）

| 材料 | 说明 |
|---|---|
| [PEP 703 接受公告](https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075) | SC 的保留条款：渐进、少破坏、可回滚 |
| [PEP 779 讨论帖（144 帖）](https://discuss.python.org/t/pep-779-criteria-for-supported-status-for-free-threaded-python/84319) | 门槛的制定过程；2026-06 关于 Phase III 的澄清 |
| [PEP 805 讨论帖（109 帖）](https://discuss.python.org/t/pep-805-safe-parallel-python/108670) | 「可能永远双构建」论点的一手辩论 |
| [Summit 2026: Free-Threaded Python Post-Era](https://blog.python.org/2026/09/language-summit-2026-free-threading-post-era/) | 高层并发原语（BOC/Cown）的讨论记录 |

## 六、源码入口

| 路径 | 内容 |
|---|---|
| `Include/object.h` | `PyObject` 头部布局（GIL/FT 双模式） |
| `Include/internal/pycore_object.h` | 引用计数内联函数（BRC 快速路径） |
| `Objects/obmalloc.c` | 默认构建的 pymalloc |
| `Objects/mimalloc/` | FT 构建使用的 mimalloc |
| `Python/qsbr.c` | QSBR 实现 |
| `Python/gc_free_threading.c` | FT 构建的循环 GC |
| `InternalDocs/qsbr.md` | QSBR 实现说明 |
| `InternalDocs/free-threading.md` | FT 内部机制总览（如存在） |

## 可信度分级建议

| 级别 | 来源 | 用法 |
|---|---|---|
| A | PEP 正文、官方文档、SC 决议 | 可直接引用为事实 |
| B | 核心开发者讨论帖、Summit 记录 | 引用时注明「个人观点/讨论中」 |
| C | 社区追踪站、博客、第三方基准 | 需交叉验证；数字标注环境 |
| D | 自媒体转述、二手总结 | 不作为事实依据 |

## 相关文档

- 路线争议的完整梳理：[发布节奏与路线争议](../concepts/08-release-timeline.md)
- 生态状态：[生态兼容状态与工具链](ecosystem-status.md)
