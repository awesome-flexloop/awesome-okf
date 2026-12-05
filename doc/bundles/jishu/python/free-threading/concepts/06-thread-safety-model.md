---
type: Concept
title: Python 层线程安全模型——什么保证、什么不保证
description: free-threading 下内置类型的保证边界、四类不安全操作、以及从 GIL 依赖代码迁移的判断准则
tags: [free-threading, thread-safety, 语义, 迁移]
status: stable
generated: { by: agent/lobsterai-lead, at: "2026-12-05T09:22:00+08:00" }
sources:
  - id: howto315
    resource: https://docs.python.org/3.15/howto/free-threading-python.html
    title: Python support for free threading（3.15 文档）
  - id: threadsafety
    resource: https://docs.python.org/3.15/library/threadsafety.html
    title: Thread safety guarantees（3.14 新增章节）
---

# Python 层线程安全模型——什么保证、什么不保证

## 官方定位：对齐而非超越

官方文档的原话是：free-threading 构建**力求在 Python 层提供与 GIL 构建相似的线程安全行为**。

这句话有两层含义：

1. GIL 下能跑对的代码，free-threading 下**大体**也能跑对（因为内置类型内部加了锁）；
2. GIL 下就**不保证**的东西，free-threading 下依然不保证——只是失败概率和失败形态变了。

理解第 2 点比第 1 点重要得多。

## 内置类型的三档保证

3.14 起官方新增了「线程安全性保证」文档章节，把内置容器的行为分成三档：

| 档位 | 含义 | 例子 |
|---|---|---|
| **保证安全** | 不会破坏内部结构，不会崩溃 | `list.append`、`dict[k]=v`、`set.add` |
| **保证不崩但结果不确定** | 内部一致，但语义上可能丢更新/读到旧值 | `len()` 与并发 append 同时进行 |
| **不保证** | 需要外部同步 | 迭代中并发修改、共享迭代器 |

典型的安全操作（free-threading 下）：

```python
lst = []
def appender():
    for i in range(1000):
        lst.append(i)          # 安全：内部加锁，长度与元素一致

threads = [threading.Thread(target=appender) for _ in range(4)]
```

`lst` 最终长度一定是 4000，但**元素的相对顺序不保证**。

## 四类明确不安全的操作

### 1. 共享迭代器

```python
it = iter(range(100))
def consume():
    for x in it:               # ⚠️ 多线程同时迭代同一个迭代器
        ...
```

官方表述：从多个线程并发访问同一迭代器**通常不安全**，可能产生重复元素或丢元素。这不是加锁能解决的——迭代器本身是有状态的。

### 2. 跨线程访问执行中的 frame

```python
frame = sys._getframe()
threading.Thread(target=lambda: frame.f_locals).start()   # ⚠️ 可能崩溃
```

官方明确：该 frame 正在另一线程执行时访问 `f_locals` 可能导致**解释器崩溃**。

### 3. 读-改-写复合操作

```python
counter = 0
def bump():
    global counter
    counter += 1               # ⚠️ 非原子：LOAD / ADD / STORE 三步
```

GIL 下这也不是原子的（线程可能在字节码边界被切换）。free-threading 下窗口更宽、更易触发。必须用 `threading.Lock` 或 `itertools.count` 等原子原语。

### 4. 依赖「构造即快照」的隐式原子性

PEP 703 明确保留了一个容易忽略的保证：`list(set_obj)` 这类构造会**原子地**复制集合内容（得到一个快照）。有代码依赖这个性质。类似地，`dict.copy()` 在锁保护下执行。

但反过来，`list.extend(py_generator)` 在生成器由 Python 实现时**不是原子的**——迭代过程中其他线程可以看到中间状态。

## 判断准则：三问法

面对一段现有代码，用三个问题判断它在 free-threading 下是否安全：

```mermaid
flowchart TD
    Q1{"是否共享可变状态<br/>（跨线程可见）?"}
    Q1 -->|"否"| Safe["安全：局部变量/线程私有"]
    Q1 -->|"是"| Q2{"是否只做单次容器操作<br/>（append/setitem/get）?"}
    Q2 -->|"是"| Safe2["安全：内部锁保护"]
    Q2 -->|"否"| Q3{"是否有显式同步<br/>（Lock/RLock/Queue）?"}
    Q3 -->|"是"| Safe3["安全：语义由你的锁决定"]
    Q3 -->|"否"| Bad["不安全：需要加锁或改为消息传递"]
```

三问法覆盖了 90% 的实战场景。剩下 10% 是 C 扩展与解释器内部假设，见 [C 扩展迁移](../examples/c-extension-porting.md)。

## 从「GIL 依赖」到「显式同步」的改造样例

### 样例一：计数器

```python
# 改造前：依赖 GIL 的错觉
class Counter:
    def __init__(self):
        self.n = 0
    def inc(self):
        self.n += 1

# 改造后：显式锁
import threading

class Counter:
    def __init__(self):
        self.n = 0
        self._lock = threading.Lock()
    def inc(self):
        with self._lock:
            self.n += 1
    @property
    def value(self):
        with self._lock:
            return self.n
```

### 样例二：惰性缓存

```python
# 改造前：双检锁在 Python 里很难写对
_cache = {}
def get(k):
    if k not in _cache:
        _cache[k] = compute(k)
    return _cache[k]

# 改造后：functools.lru_cache（内部线程安全）或显式锁
import functools

@functools.lru_cache(maxsize=None)
def get(k):
    return compute(k)
```

> `lru_cache` 在 free-threading 下是线程安全的（内部有锁），但要注意它可能重复计算——并发调用同一个未缓存的 key 时，两个线程可能都执行 `compute`。

### 样例三：生产者-消费者

```python
# 用 queue.Queue（线程安全）而不是自己维护 list
import queue, threading

q = queue.Queue(maxsize=100)

def producer():
    for item in source():
        q.put(item)

def consumer():
    while (item := q.get()) is not None:
        handle(item)
```

`queue.Queue` 的同步语义在两种构建下一致，是最省心的迁移路径。

## 行为差异清单（同一份代码，两种构建）

| 行为 | 默认构建 | free-threading 构建 |
|---|---|---|
| `threading.Thread` 启动时的 Context | 空 `Context()` | **继承**调用者的 Context 副本 |
| `warnings.catch_warnings` | 改全局过滤器列表 | 使用 context variable（`context_aware_warnings=true`） |
| `None` 的 `sys.getsizeof` | 16 字节 | 32 字节 |
| interned 字符串生命周期 | 可被回收 | 永生 |
| `gc.get_stats()` 分代数 | 3 | 1 |
| `__del__` 触发时机 | 计数归零即触发 | 可能延后到 eval breaker / GC |
| `sys._is_gil_enabled()` | 无此属性（3.12-）或始终 True | 反映真实状态 |

前两项最容易造成「同一份代码两种行为」的隐蔽 bug，尤其是依赖 contextvars 的异步/日志框架。

## 检查清单

- [ ] 所有跨线程共享的可变状态都有显式同步原语
- [ ] 没有依赖 `+=`、`if k not in d: d[k]=...` 这类复合操作
- [ ] 没有跨线程共享同一个迭代器 / 生成器 / 文件句柄
- [ ] 没有跨线程访问执行中的 frame、traceback 的 `f_locals`
- [ ] 资源释放用 `with` / `close()`，而非依赖 `__del__`
- [ ] 依赖 contextvars 的代码验证过线程继承行为
- [ ] 用 `pytest-run-parallel` 或 TSAN 做过并发测试

## 延伸阅读

- 容器层机制：[容器锁与临界区](04-container-locks.md)
- 如何跑并发测试：[纯 Python 并行实战](../examples/pure-python-parallel.md)
- 官方：[Thread safety guarantees](https://docs.python.org/3.15/library/threadsafety.html)
