---
type: Concept
title: 运行时开关与构建识别——安装、验证、切换 GIL
description: 如何获取 free-threaded 构建、用三个层级判断当前解释器状态、以及在运行时开关 GIL 的完整方法
tags: [free-threading, 安装, 运行时, 开关, 验证]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:24:00+08:00" }
sources:
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（3.15 文档）
  - id: installing
    resource: https://py-free-threading.github.io/installing-cpython/
    title: Installing a Free-Threaded Python（社区维护指南）
  - id: whatsnew315
    resource: https://docs.python.org/3.15/whatsnew/3.15.html
    title: What's New In Python 3.15
---

# 运行时开关与构建识别——安装、验证、切换 GIL

## 一、获取 free-threaded 构建

三条路径，按省事程度排序。

### 路径 A：官方安装包（推荐）

从 Python 3.13 起，官方 Windows 与 macOS 安装器提供 free-threaded 二进制的可选项。

> **3.15 的变化**：官方 macOS 二进制**默认安装 free-threading 支持**（不再需要额外勾选）。Windows 仍需在安装器中选择 free-threaded 组件。

下载地址：<https://www.python.org/downloads/>

### 路径 B：源码构建

```bash
./configure --disable-gil --enable-optimizations
make -j"$(nproc)"
```

构建产物的可执行文件名带 `t` 后缀（`python3.15t`），ABI 标签同样是 `cpython-315t-<platform>`。

常见组合：

```bash
# 性能优先：free-threading + JIT + 尾调用解释器（3.14+）
./configure --disable-gil --enable-experimental-jit=yes --with-tail-call-interp
```

### 路径 C：包管理器 / 容器

- conda-forge 提供 free-threaded 变体包；
- 社区维护的多平台指南：<https://py-free-threading.github.io/installing-cpython/>；
- 容器镜像需自行构建（官方不发布 FT 基础镜像）。

## 二、识别：三层判断，别搞混

这三层回答的是**不同问题**，混用会导致判断错误。

| 层级 | 代码 | 回答的问题 |
|---|---|---|
| L1 构建能力 | `sysconfig.get_config_var("Py_GIL_DISABLED") == 1` | 这个解释器**能不能**无 GIL 运行 |
| L2 文本标识 | `"free-threading build" in sys.version` / `python -VV` | 人类可读的构建标识 |
| L3 运行时实况 | `sys._is_gil_enabled()` | **此刻**GIL 是否真的关闭 |

官方推荐：**与构建配置相关的决策用 L1**（`sysconfig.get_config_var`），因为它稳定、不受运行时开关影响。

```python
import sys, sysconfig

def describe():
    built_ft = sysconfig.get_config_var("Py_GIL_DISABLED") == 1
    print(f"构建支持 free-threading: {built_ft}")
    print(f"版本串含标识: {'free-threading build' in sys.version}")
    if hasattr(sys, "_is_gil_enabled"):
        print(f"此刻 GIL 是否启用: {sys._is_gil_enabled()}")
    else:
        print("此刻 GIL 是否启用: 该构建无 _is_gil_enabled（3.12 及更早）")

describe()
```

命令行快速核查：

```console
$ python -VV
Python 3.15.2 (main, Oct  9 2026) [GCC 13.2.0]   # 无标识 → 默认构建
$ python3.15t -VV
Python 3.15.2 experimental free-threading build   # 有标识 → FT 构建
```

> 注意 `-VV` 里 3.13 显示 "experimental free-threading build"，3.14 之后去掉了 experimental 前缀，但字符串 `free-threading build` 仍在。

## 三、运行时开关 GIL

即使拿到 FT 构建，GIL 也可能被打开——两种情况：你主动开、或 C 扩展强制开。

### 主动控制

```bash
# 方式一：环境变量
PYTHON_GIL=0 python3.15t script.py    # 关闭 GIL（默认行为）
PYTHON_GIL=1 python3.15t script.py    # 强制启用 GIL

# 方式二：命令行
python3.15t -X gil=0 script.py
python3.15t -X gil=1 script.py
```

### 被动启用：C 扩展的逃生阀

导入一个未声明支持 free-threading 的 C 扩展时，CPython 会：

1. 打印一条警告；
2. **自动重新启用 GIL**（进程级，不可逆）。

```
RuntimeWarning: The global interpreter lock (GIL) has been enabled to load module 'foo',
which has not declared that it can run safely without the GIL.
```

这是理解「为什么我的 FT 构建没加速」的第一诊断点。检查方式：

```python
import sys
import some_suspicious_package
print(sys._is_gil_enabled())      # True 说明中途被重新启用了
```

逐个导入排查：

```python
import importlib, sys
mods = ["numpy", "pandas", "torch", "your_dependency"]
for m in mods:
    try:
        importlib.import_module(m)
    except Exception as e:
        print(f"{m}: 导入失败 {e}")
        continue
    print(f"{m}: GIL enabled = {sys._is_gil_enabled()}")
```

## 四、轮子兼容性：`cp315t` 与 `abi3t`

free-threading 构建**不能直接使用**默认构建的 C 扩展轮子。两类可用标签：

| 场景 | 标签 | 说明 |
|---|---|---|
| 版本专用 | `cp315t` | 仅 3.15 的 FT 构建可用 |
| 稳定 ABI（3.15+） | `abi3t` 或 `abi3.abi3t` | 跨 3.15+ 的 FT 构建可用；`abi3.abi3t` 同时兼容两种构建 |

检查当前环境会接受哪些标签：

```python
from packaging import tags
for t in list(tags.sys_tags())[:10]:
    print(t)
```

若看到 `cp315t` 或 `abi3t`，说明该解释器能找到对应轮子。

> 关于 `abi3t` 的打包细节见 [abi3t 轮子发布](../examples/abi3t-wheels.md)，生态兼容状态见 [生态兼容状态](../references/ecosystem-status.md)。

## 五、虚拟环境与依赖安装的实操

```bash
# 用 FT 解释器创建环境（venv 会继承构建类型）
python3.15t -m venv .venv-ft
source .venv-ft/bin/activate        # Windows: .venv-ft\Scripts\activate

python -VV                          # 确认带 free-threading build
python -c "import sysconfig; print(sysconfig.get_config_var('Py_GIL_DISABLED'))"
```

安装依赖时若报「找不到匹配的发行版」，说明该包未发布 FT 轮子：

```bash
pip install numpy          # 成功：有 cp315t 轮子
pip install some-old-pkg   # 失败：无 FT 轮子，只有源码包
```

两条出路：

1. 从源码构建（需要该包支持 FT，见 [C 扩展迁移](../examples/c-extension-porting.md)）；
2. 回到默认构建，或接受「导入后 GIL 被重新启用」。

## 六、CI 中如何双构建测试

```yaml
# GitHub Actions 骨架（示意）
jobs:
  test:
    strategy:
      matrix:
        python: ["3.15", "3.15t"]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python }}
      - run: |
          python -c "import sys; print('free-threading build' in sys.version)"
          python -m pip install -e .[test]
          python -m pytest -q
```

`cibuildwheel` 从 3.14 起支持为 FT 构建产出轮子，`manylinux` 镜像亦提供 `python3.15t`。

## 七、常见困惑速查

| 现象 | 原因 | 处置 |
|---|---|---|
| `python3.15t` 不存在 | 安装器未勾选 FT 组件 / 源码未加 `--disable-gil` | 重装或重建 |
| `_is_gil_enabled()` 返回 True | 某个 C 扩展强制启用 | 逐个导入定位，换包或源码构建 |
| 装了 FT 但性能无提升 | 工作负载 I/O 密集，或共享对象争用 | 见 [选型决策](10-decision-guide.md) |
| `abi3` 轮子装不上 | FT 构建不支持 `abi3`（3.14）；3.15 起需 `abi3t` | 用 `cp315t` 或 `abi3t` 轮子 |
| 单线程比默认构建慢 | 预期行为，见 [代价与限制](09-costs-limits.md) | 按实测决定是否采用 |

## 下一步

- 装好了想跑基准：[安装、验证与基准测量](../examples/install-and-verify.md)
- 想知道版本演进与路线争议：[发布节奏与路线争议](08-release-timeline.md)
