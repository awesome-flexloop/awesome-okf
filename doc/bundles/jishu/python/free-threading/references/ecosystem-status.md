---
type: Reference
title: 生态兼容状态与工具链——如何判断一个包能不能用
description: 官方追踪站、轮子标签识别法、逐包核查脚本，以及已知的兼容性分档与打包工具支持矩阵
tags: [free-threading, 生态, 兼容性, wheel, 工具链]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:44:00+08:00" }
sources:
  - id: tracking
    resource: https://py-free-threading.github.io/tracking/
    title: Compatibility Status Tracking（Python Free-Threading Guide）
  - id: wheels
    resource: https://hugovk.github.io/free-threaded-wheels/
    title: Free-Threaded Wheels
  - id: pep803
    resource: https://peps.python.org/pep-0803/
    title: PEP 803（生态采用动机与轮子数量论证）
---

# 生态兼容状态与工具链——如何判断一个包能不能用

> 本页不给「某包是否支持」的快照清单。生态每周都在变，任何静态清单都会迅速过期。本页给的是**可复用的判断方法**与**已知的结构性事实**。

## 一、三个层次的含义不同

「某个包支持 free-threading」这句话至少有三种含义，混用会导致误判：

| 层次 | 含义 | 判定方式 |
|---|---|---|
| L1 有轮子 | PyPI 上有 `cp3XXt` 或 `abi3t` 轮子 | 看 PyPI 文件列表 / 追踪站 |
| L2 能导入 | 导入后不触发 GIL 回退 | `sys._is_gil_enabled()` 仍为 False |
| L3 真并行 | 内部无全局锁瓶颈，多线程能线性扩展 | 实测加速比 |

很多包只到 L2：**能导入、不重新启用 GIL，但内部有全局锁，多线程照样不扩展**。

## 二、查轮子：四种方法

### 方法一：直接问 pip

```bash
# 在 FT 环境里试装
python3.15t -m pip install --only-binary=:all: numpy
```

- 成功 → 有 FT 轮子；
- 报 `Could not find a version that satisfies the requirement` → 无 FT 轮子。

### 方法二：看 PyPI 文件列表

```bash
python3.15t -m pip download --no-deps --only-binary=:all: -d /tmp/whl numpy
ls /tmp/whl
# numpy-2.x-cp315-cp315t-manylinux_2_27_x86_64.whl   ← FT 轮子
# numpy-2.x-cp315-cp315-manylinux_2_27_x86_64.whl     ← GIL 轮子
```

### 方法三：代码查询兼容标签

```python
"""check_tags.py —— 当前解释器能接受哪些标签"""
import sys
from packaging import tags

fts = [str(t) for t in tags.sys_tags() if "t" in t.abi or "abi3t" in t.abi]
print("\n".join(fts[:20]))
```

### 方法四：脚本批量核查依赖树

```python
"""audit_deps.py —— 检查已安装包是否真的在 FT 下工作"""
import importlib, sys, sysconfig
from importlib.metadata import distributions

def main():
    if sysconfig.get_config_var("Py_GIL_DISABLED") != 1:
        print("当前不是 FT 构建，跳过")
        return

    gil_off = sys._is_gil_enabled() is False
    print(f"起始状态: GIL enabled = {not gil_off}\n")

    for dist in sorted(distributions(), key=lambda d: d.metadata["Name"].lower()):
        name = dist.metadata["Name"]
        try:
            importlib.import_module(name.replace("-", "_"))
        except Exception as exc:
            print(f"{name:30s} 导入失败 {type(exc).__name__}")
            continue
        state = sys._is_gil_enabled()
        print(f"{name:30s} {'GIL 已启用 ⚠️' if state else '无 GIL ✅'}")

if __name__ == "__main__":
    main()
```

> 注意：一旦某个包把 GIL 打开，后续全部显示「已启用」。**第一个从 ✅ 变成 ⚠️ 的就是元凶**。

## 三、追踪站怎么用

| 站点 | 强项 | 局限 |
|---|---|---|
| [py-free-threading.github.io/tracking](https://py-free-threading.github.io/tracking/) | 官方社区维护，标注「进行中的适配工作」与 issue 链接 | 依赖人工更新，可能滞后 |
| [hugovk.github.io/free-threaded-wheels](https://hugovk.github.io/free-threaded-wheels/) | 自动抓 PyPI，直接反映「有没有轮子」 | 只反映 L1，不反映 L2/L3 |

建议：先用 wheels 站查 L1，再用 `audit_deps.py` 验证 L2，最后自己跑基准定 L3。

## 四、结构性事实（不随周变化）

这些是设计层面的事实，比「某包现在支持不支持」更稳定：

### 4.1 纯 Python 包天然兼容

没有 C 扩展的包（纯 `.py` 分发）在 FT 下可直接运行——不涉及 `Py_mod_gil`，不触发回退。但**这不等于它的并发逻辑正确**（见 [线程安全模型](../concepts/06-thread-safety-model.md)）。

### 4.2 C 扩展必须显式声明

未声明 `Py_mod_gil` 的扩展在导入时会触发 GIL 回退。这是**默认安全**的设计：宁可回退也不崩。

### 4.3 稳定 ABI 的断代

| 3.14 及更早 | 3.15+ |
|---|---|
| FT 不支持 Limited API，只能用 `cp3XXt` 版本专用轮子 | `abi3t` / `abi3.abi3t` 一次编译覆盖两种构建 |
| FT 构建可加载 `abi3.so` | FT 构建**不再加载** `abi3.so` |

### 4.4 已知采用或计划采用 abi3t 的项目

来自 PEP 803 正文的项目陈述（截至 PEP 定稿）：

| 项目 | 技术栈 | 动机 |
|---|---|---|
| cryptography | PyO3 + CFFI | 减少轮子数量（当前 46 个文件，FT 会再加 14 个） |
| pydantic-core | Rust + PyO3 | 当前 112 个轮子，目标是压回可控数量 |
| SciPy | C/Cython | 希望切换稳定 ABI，但需先确认性能代价可接受 |
| moocore | CFFI | 明确表示「没有稳定 ABI 就不为 FT 出轮子」 |
| Cython | 编译器 | 已支持 `abi3t` 目标 |
| nanobind | C++ | 有一个未决 API 缺口（`PyVarObject` 派生对象取第 N 项指针） |

### 4.5 工具链支持矩阵

| 工具 | `abi3t` | FT 轮子 | 备注 |
|---|---|---|---|
| meson-python | ✅ | ✅ | 官方文档点名支持 |
| scikit-build-core | ✅ | ✅ | `wheel.py-api = "cp315-abi3.abi3t"` |
| maturin | ✅ | ✅ | Rust/PyO3 路线 |
| setuptools | 部分 | ✅ | 3.14 期需 `py_limited_api=not Py_GIL_DISABLED` 绕行 |
| cibuildwheel | — | ✅（3.14+） | 负责多平台构建 |
| manylinux 镜像 | — | ✅ | 提供 `python3.15t` |

## 五、给库维护者的优先级建议

```mermaid
flowchart TD
    A["先做: 跑通 FT 测试矩阵<br/>（CI 加 3.15t）"] --> B["再做: 声明 Py_mod_gil<br/>（如确实安全）"]
    B --> C{"有 C 扩展吗?"}
    C -->|"有"| D["审计借用引用<br/>→ *Ref API"]
    D --> E["共享状态加临界区"]
    E --> F["评估 abi3t<br/>（3.15+，降低轮子数）"]
    C -->|"无"| G["审计并发逻辑<br/>（纯 Python 也会有竞争）"]
```

理由：**先测再改**。不测就改，等于盲改；测了不改，至少能给出准确的兼容性声明。

## 六、给使用者的快速决策

| 你的情况 | 建议动作 |
|---|---|
| 依赖栈里全是纯 Python 包 | 可以直接试 FT |
| 依赖栈有 1~2 个 C 扩展 | 查追踪站 → 试装 → 跑 `audit_deps.py` |
| 依赖栈有大量科学计算 C 扩展 | 先查追踪站，多数情况仍需等 |
| 有自己维护的 C 扩展 | 见 [C 扩展迁移三步法](../examples/c-extension-porting.md) |
| 要发布带 C 扩展的包 | 见 [abi3t 轮子发布](../examples/abi3t-wheels.md) |

## 相关文档

- 官方信源清单：[官方信源登记](official-sources.md)
- 选型判断：[选型决策指南](../concepts/10-decision-guide.md)
