---
type: Example
title: abi3t 轮子发布——一次编译覆盖 GIL 与 free-threading 两种构建
description: PEP 803 的编译目标选择、不透明 PyObject 的改造、wheel 标签与构建工具配置
tags: [free-threading, abi3t, pep803, 打包, wheel, abi3]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:40:00+08:00" }
sources:
  - id: pep803
    resource: https://peps.python.org/pep-0803/
    title: 'PEP 803 – "abi3t": Stable ABI for Free-Threaded Builds'
  - id: pep793
    resource: https://peps.python.org/pep-0793/
    title: 'PEP 793 – PyModExport: A new entry point for C extension modules'
  - id: migration
    resource: https://docs.python.org/3.15/howto/abi3t-migration.html
    title: Migrating to Stable ABI for free threading (abi3t)
---

# abi3t 轮子发布——一次编译覆盖 GIL 与 free-threading 两种构建

## 为什么需要 abi3t

没有稳定 ABI 时，FT 构建的轮子数量是 O(小版本数)：

| 项目 | 现状（若无可稳定 ABI） |
|---|---|
| cryptography | 已发 14 个 `cp314t` 轮子，3.15 再来 14 个 |
| scipy | 每次发版 60 个版本专用轮子 |
| pydantic-core | 112 个轮子，还会继续增长 |

PEP 803 把标签变成 `cp315-abi3.abi3t`：**一次编译，同时覆盖 3.15+ 的 GIL 与 FT 构建**。

## abi3t 与 abi3 的关系（容易绕晕）

精确表述是：

- `abi3t` 允许的 API 是 `abi3` 的**子集**；
- `abi3t` 兼容的解释器集合是 `abi3` 的**超集**。

所以「为 abi3t 编译的扩展在实践中也能跑在 GIL 构建上」，但官方建议**显式声明两者都支持**：

```toml
# wheel 元数据
abi_tag = "abi3.abi3t"
```

理由：显式标签能让打包工具与人类读者都明确知道兼容范围，也为将来两个 ABI 分道扬镳留出空间。

## 兼容矩阵

| Wheel 标签 | 3.15 GIL | 3.15 FT | 3.16+ GIL | 3.16+ FT |
|---|---|---|---|---|
| `cp315-abi3` | ✅ | ❌ | ✅ | ❌ |
| `cp315-abi3t` | ❌ | ✅ | ❌ | ✅ |
| `cp315-abi3.abi3t` | ✅ | ✅ | ✅ | ✅ |
| `cp315-cp315t` | ❌ | ✅ | ❌ | ❌ |

推荐目标：`cp315-abi3.abi3t`。

## 编译目标选择

两个宏：

| 宏 | 用途 |
|---|---|
| `Py_LIMITED_API=<version>` | 编译为 `abi3`（现有机制） |
| `Py_TARGET_ABI3T=<version>` | 编译为 `abi3t`（PEP 803 新增） |

自动推导规则：

- 定义 `Py_LIMITED_API` 且 `Py_GIL_DISABLED` 已定义 → 自动设 `Py_TARGET_ABI3T`；
- 定义 `Py_TARGET_ABI3T` → CPython 可能同时定义 `Py_LIMITED_API`。

两种等价写法：

```bash
# 写法一：显式两个宏
CFLAGS="-DPy_LIMITED_API=0x030F0000 -DPy_TARGET_ABI3T=0x030F0000"

# 写法二：Limited API + FT 头文件（Linux/macOS）
CFLAGS="-DPy_LIMITED_API=0x030F0000" && CC="$(python3.15t-config --cflags)" ...
```

> 版本号必须 ≥ 3.15。**无法为 3.14 生成 abi3t**（架构上不允许）。

## 代码改造：两个必改点

### 1. `PyObject` 变不透明

```c
/* 旧：直接访问字段 */
PyObject *t = o->ob_type;
size_t sz = sizeof(PyObject);

/* 新：必须用访问器 */
PyObject *t = Py_TYPE(o);
/* sizeof(PyObject) 不再可用；需要类型化内存用 PEP 697 的 PyObject_GetTypeData */
```

影响面：

- 不能把 `PyObject` 嵌进自定义结构体头部 → 改用 PEP 697 的「负 basicsize」模式；
- 不能声明 `PyObject` 类型的变量；
- 静态 `PyModuleDef` 变量不可用（见下一点）。

### 2. 模块入口从 `PyInit_*` 改为 `PyModExport_*`

```c
/* 旧（PEP 793 之前） */
PyMODINIT_FUNC PyInit_mymodule(void) { ... }

/* 新（PEP 793） */
PyModExport_mymodule(void) { ... }
```

配套：`PyModuleDef` 被 `PySlot`（PEP 820）体系取代，模块定义改为 slot 数组形式。这使得「模块定义」不再需要静态可变结构，天然线程安全。

### 3. 模块 ABI 声明（强制）

PEP 803 引入 `Py_mod_abi` slot，声明模块的 ABI 信息。加载时会校验，不匹配直接拒绝（而不是崩溃）。

```c
static PySlot slots[] = {
    {Py_mod_gil, Py_MOD_GIL_NOT_USED},
    {Py_mod_abi, &(PyABIInfo){ .abi_version = ..., .flags = PyABIInfo_FREETHREADING_AGNOSTIC }},
    /* ... */
    {0, NULL}
};
```

`PyABIInfo_FREETHREADING_AGNOSTIC` 表示「同时兼容两种构建」。

## 构建工具配置

三个主流工具已支持 `abi3t`：

### meson-python

```toml
# pyproject.toml
[build-system]
requires = ["meson-python>=0.18"]
build-backend = "mesonpy"

[tool.meson-python.args]
# abi3t 通过 meson 的 compile_args 传入
```

```meson
# meson.build
py = import('python').find_installation()
py.extension_module('mymodule',
  sources,
  limited_api: '3.15',
  install: true,
)
```

### scikit-build-core

```toml
[tool.scikit-build]
wheel.py-api = "cp315-abi3.abi3t"
```

### maturin（Rust）

```toml
[build-system]
requires = ["maturin>=1.9"]
build-backend = "maturin"

[tool.maturin]
# PyO3 支持 abi3t 目标
```

## 文件名与搜索顺序

在 Linux/macOS 上，扩展文件名从 `*.abi3.so` 变为 `*.abi3t.so`：

```python
import importlib.machinery
print(importlib.machinery.EXTENSION_SUFFIXES)
```

| 解释器 | 后缀搜索顺序 |
|---|---|
| `python3.15`（GIL） | `.cpython-315-x86_64-linux-gnu.so` → `.abi3.so` → `.abi3t.so` → `.so` |
| `python3.15t`（FT） | `.cpython-315t-x86_64-linux-gnu.so` → `.abi3t.so` → `.so` |

关键点：**FT 构建不再加载 `abi3.so`**（3.14 是可以的），这是 PEP 803 引入的收紧。若同时存在 `foo.abi3.so` 与 `foo.abi3t.so`，GIL 构建优先用前者。

## 迁移路径决策

```mermaid
flowchart TD
    Start{"当前如何分发轮子?"}
    Start -->|"版本专用轮子<br/>cp315 / cp315t"| A["维持现状<br/>轮子数量 ×2"]
    Start -->|"纯 abi3 轮子"| B{"能否改代码<br/>（PyObject 不透明 + PyModExport）?"}
    B -->|"能"| C["改为 abi3.abi3t<br/>轮子数量不变，覆盖两种构建"]
    B -->|"不能"| D["继续 abi3（仅 GIL）<br/>另出 cp315t 专用轮子"]
    Start -->|"源码分发"| E["用户自行编译<br/>加 Py_TARGET_ABI3T 文档说明"]
```

## 常见问题

| 问题 | 原因与处置 |
|---|---|
| 想为 3.14 出 abi3t | 不支持。PEP 803 明确不提供 3.14 的 abi3t 构建机制，3.14 只能用 `cp314t` |
| 编译报 `PyObject` 不完整类型 | 已启用 `Py_TARGET_ABI3T`，需改用 `Py_TYPE`/`PyObject_GetTypeData` |
| 静态 `PyModuleDef` 报错 | abi3t 下不可用，改用 `PyModExport_*` + `PySlot` |
| 装到 FT 环境后 import 失败 | 检查 wheel 标签；`abi3.so` 在 3.15 FT 上不会被加载 |
| 性能下降明显 | 不透明 `PyObject` 会让部分内联访问变成函数调用。这是稳定 ABI 的固定代价，需实测是否可接受 |

## 生态现状

已知采用或计划采用 `abi3t` 的项目：cryptography（PyO3/CFFI）、pydantic-core（Rust/PyO3）、SciPy（评估中）、moocore（CFFI）。Cython 亦已支持该目标。

`nanobind` 有一个未决问题：无法获取 `PyVarObject` 派生对象的第 N 个数据项指针，PEP 803 未覆盖此 API。

## 检查清单

- [ ] 编译目标版本 ≥ 3.15
- [ ] `PyObject` 相关代码全部改用访问器
- [ ] 模块入口改为 `PyModExport_*`
- [ ] 加了 `Py_mod_abi` 声明（`FREETHREADING_AGNOSTIC`）
- [ ] wheel tag 为 `cp315-abi3.abi3t`
- [ ] 在 `python3.15` 与 `python3.15t` 上都装过并跑通测试
- [ ] 性能回退已实测，在可接受范围内

## 延伸阅读

- 生态兼容状态：[生态兼容状态与工具链](../references/ecosystem-status.md)
- C 扩展并发改造：[C 扩展迁移三步法](c-extension-porting.md)
- 官方：[Migrating to Stable ABI for free threading](https://docs.python.org/3.15/howto/abi3t-migration.html)
