---
type: Example
title: 安装、验证与基准测量——从零到可复现的数字
description: 完整走通 free-threaded Python 的安装、状态验证、单线程开销测量与多线程扩展性测量
tags: [free-threading, 安装, 基准, pyperformance, 实操]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:34:00+08:00" }
sources:
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading
  - id: installing
    resource: https://py-free-threading.github.io/installing-cpython/
    title: Installing a Free-Threaded Python
  - id: pyperformance
    resource: https://github.com/python/pyperformance
    title: pyperformance 基准套件
---

# 安装、验证与基准测量——从零到可复现的数字

## 目标

走完五步，得到三个可复现的数字：构建类型、单线程开销、多线程加速比。

## 第一步：获取 FT 解释器

### Windows

1. 从 <https://www.python.org/downloads/> 下载安装器；
2. 在安装选项中勾选 **free-threaded binaries**（独立组件）；
3. 安装后可执行文件为 `python3.15t.exe`（或 `pythont.exe`）。

### macOS

3.15 起官方二进制**默认安装 free-threading 支持**，无需额外勾选。可执行文件带 `t` 后缀。

### Linux（源码构建）

```bash
sudo apt install build-essential pkg-config libssl-dev zlib1g-dev
curl -O https://www.python.org/ftp/python/3.15.2/Python-3.15.2.tgz
tar xf Python-3.15.2.tgz && cd Python-3.15.2
./configure --disable-gil --enable-optimizations --prefix="$HOME/.local/py315t"
make -j"$(nproc)"
make altinstall
```

> `--enable-optimizations` 会跑 PGO 训练，耗时 10~20 分钟但值得——不开启的基准数据不可比。

### 校验安装

```bash
$HOME/.local/py315t/bin/python3.15t -VV
# 期望输出含: free-threading build
```

## 第二步：三层状态验证

```python
"""verify_ft.py"""
import sys, sysconfig

def check():
    result = {}
    result["build_supports_ft"] = sysconfig.get_config_var("Py_GIL_DISABLED") == 1
    result["version_tag"] = "free-threading build" in sys.version
    result["gil_enabled_now"] = (
        sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else None
    )
    for k, v in result.items():
        print(f"{k:22s} = {v}")
    if result["build_supports_ft"] and result["gil_enabled_now"] is False:
        print("→ 真正的无 GIL 运行")
    elif result["build_supports_ft"]:
        print("→ 构建支持 FT，但此刻 GIL 开启（可能是 C 扩展导致）")
    else:
        print("→ 默认构建，FT 不可用")
    return result

if __name__ == "__main__":
    check()
```

预期输出（理想的 FT 环境）：

```console
build_supports_ft      = True
version_tag            = True
gil_enabled_now        = False
→ 真正的无 GIL 运行
```

## 第三步：排查 GIL 回退

最常见的坑：装了 FT，但某个依赖偷偷把 GIL 打开了。

```python
"""find_gil_switch.py —— 逐模块导入，定位罪魁"""
import importlib, sys

mods = sys.argv[1:] or [
    "numpy", "pandas", "scipy", "matplotlib", "torch",
    "cryptography", "lxml", "pydantic_core", "yaml",
]

for m in mods:
    try:
        importlib.import_module(m)
    except Exception as exc:
        print(f"{m:20s} 导入失败: {type(exc).__name__}: {exc}")
        continue
    state = sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else True
    flag = "GIL 已启用 ⚠️" if state else "无 GIL ✅"
    print(f"{m:20s} {flag}")
```

用法：

```bash
python3.15t find_gil_switch.py            # 用默认列表
python3.15t find_gil_switch.py numpy torch # 指定模块
```

一旦某个模块把 GIL 打开了，后续模块都显示「已启用」——第一个翻转的就是元凶。

## 第四步：单线程开销测量

### 简易版（自己写）

```python
"""bench_single.py"""
import time, sysconfig

def refcount_heavy(n=3_000_000):
    """引用计数密集：FT 的重灾区"""
    total = 0
    for i in range(n):
        total += i
    return total

def alloc_heavy(n=500_000):
    """小对象分配密集"""
    d = {}
    for i in range(n):
        d[i] = (i, f"s{i}")
    return len(d)

def call_heavy(n=1_000_000):
    """函数调用密集"""
    def inner(x):
        return x + 1
    v = 0
    for _ in range(n):
        v = inner(v)
    return v

def best_of(fn, *args, repeat=5):
    return min(
        (lambda: (lambda t0: (fn(*args), time.perf_counter() - t0)[1])(time.perf_counter()))()
        for _ in range(repeat)
    )

if __name__ == "__main__":
    tag = "FT" if sysconfig.get_config_var("Py_GIL_DISABLED") == 1 else "GIL"
    for name, fn in (
        ("refcount_heavy", refcount_heavy),
        ("alloc_heavy", alloc_heavy),
        ("call_heavy", call_heavy),
    ):
        print(f"{tag}\t{name}\t{best_of(fn):.4f}s")
```

对比运行：

```bash
python3.15  bench_single.py > gil.txt
python3.15t bench_single.py > ft.txt
paste gil.txt ft.txt
```

### 专业版（pyperformance）

```bash
python -m pip install pyperformance
pyperformance run -o gil.json          # 默认构建
python3.15t -m pip install pyperformance
python3.15t -m pyperformance run -o ft.json

pyperformance compare gil.json ft.json
```

`compare` 输出的是**每个基准的相对变化**，比平均值有意义得多——重点看哪些 case 掉得最狠，那通常就是你真实负载的形状。

## 第五步：多线程扩展性测量

```python
"""bench_scaling.py"""
import os, sys, sysconfig, threading, time

def pure_python_work(n):
    s = 0
    for i in range(n):
        s += i * i
    return s

def run_threads(k, n=1_500_000):
    t0 = time.perf_counter()
    threads = [
        threading.Thread(target=pure_python_work, args=(n,))
        for _ in range(k)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - t0

if __name__ == "__main__":
    tag = "FT" if sysconfig.get_config_var("Py_GIL_DISABLED") == 1 else "GIL"
    base = min(run_threads(1) for _ in range(3))
    print(f"[{tag}] 1 线程基线: {base:.3f}s")
    for k in (2, 4, 8):
        if k > (os.cpu_count() or 8):
            continue
        t = min(run_threads(k) for _ in range(3))
        print(f"[{tag}] {k} 线程: {t:.3f}s  加速比 {base / t:.2f}x")
```

典型结果对照：

| 构建 | 1 线程 | 4 线程 | 8 线程 |
|---|---|---|---|
| GIL | 1.00x | ~1.00x | ~1.00x |
| FT（理想分片） | 1.00x | ~3.5x | ~6.5x |
| FT（共享热点） | 1.00x | ~0.8x | ~0.5x |

最后一行的意义：**加速比小于 1 是真实存在的**，原因是线程争用同一批引用计数与对象锁。

## 环境记录模板

跑完基准请记录以下信息，否则数字不可比：

```yaml
python_build: 3.15.2t (--disable-gil --enable-optimizations)
platform: linux x86_64 / macOS arm64 / windows amd64
cpu: 8 cores
ram: 16 GiB
gil_enabled: false
deps: numpy 2.x (cp315t), pandas 3.x (cp315t)
benchmark: pyperformance 1.13
date: 2026-12-05
```

## 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| `python3.15t: command not found` | 安装未包含 FT 组件 | 重装并勾选 |
| `pyperformance compare` 全项 +50% | 对比时一个构建没开优化 | 两个构建都用 `--enable-optimizations` |
| 加速比恒为 1.0 | GIL 被依赖打开 | 跑 `find_gil_switch.py` |
| 加速比 < 1.0 | 共享热点争用 | 改分片策略，见 [并行实战](pure-python-parallel.md) |
| 内存涨 2 倍 | 默认预期是 +15~20%；2 倍说明有泄漏或 intern 滥用 | 检查 `sys.intern` 调用点 |

## 延伸阅读

- 理论解释：[代价、限制与真实开销](../concepts/09-costs-limits.md)
- 并行代码怎么写：[纯 Python 并行实战](pure-python-parallel.md)
