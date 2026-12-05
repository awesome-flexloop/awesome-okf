---
okf_version: "0.2"
type: group
title: "🐍 Python 语言核心"
description: "Python 解释器与语言运行时——所有 Python 生态知识的底层基础"
---

# 🐍 Python 语言核心

本组存放 Python 语言本身的核心架构知识。理解 CPython 的对象模型、内存管理和执行机制，是深入理解所有 Python 生态项目的基础。

## 学习路径

| 顺序 | 知识包 | 一句话简介 |
|------|--------|-----------|
| 1 | [cpython](cpython/index.md) | CPython 解释器核心架构——对象模型、引用计数、GC、字节码执行、编译器管线、模块导入系统 |
| 2 | [stdlib](stdlib/index.md) | Python 3.14 标准库新特性——t-strings、延迟注解、zstd、`concurrent.interpreters` 等 |
| 3 | [free-threading](free-threading/index.md) | free-threading（no-GIL）系统教程——PEP 703 四组机制、线程安全语义、运行时开关、`abi3t` 打包、路线争议与选型决策 |

> **推荐组合**：先读 `cpython` 建立对象模型与引用计数的底子，再读 `free-threading`，能直接看懂 BRC 与 QSBR 为什么必须那样设计；只想做技术选型的话可跳过前两者，直接读 `free-threading/concepts/10-decision-guide.md`。

```{toctree}
:hidden:
:maxdepth: 7

cpython/index
stdlib/index
free-threading/index
```
