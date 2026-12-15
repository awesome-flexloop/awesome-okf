---
type: toctree
title: microsandbox 示例
---

# 示例

两篇示例分别覆盖「命令行视角」与「SDK / 声明式配置视角」。所有代码取自源码仓库的官方文档（README 与 `docs/`），并逐段标注对应事实编号。

> **执行状态声明**：本工作区为 Windows 环境且不具备 WHP 条件，`msb` 无法真实拉起 microVM，因此两篇示例的代码**均未在本环境实跑**，也未附执行输出。示例的定位是「读懂接口形状与调用顺序」，不是可直接粘贴的验证记录。任何「实测」结论请以支持 KVM / WHP / Apple Silicon 的环境为准（F-006）。

| 文档 | 内容 | 事实区间 |
|---|---|---|
| [01 CLI 快速上手](01-cli-quickstart.md) | 六条安装渠道、`run/create/exec/fork/snap/tree` 的完整序列、镜像与清理 | F-013 ~ F-015、F-022、F-065 |
| [02 Sandboxfile 与五语言 SDK](02-sdk-and-sandboxfile.md) | YAML 声明式沙箱、TS/Rust/Python/Go/Ruby 最小片段与差异对照 | F-014、F-016 ~ F-022 |

```{toctree}
:caption: 示例
:maxdepth: 2

01-cli-quickstart
02-sdk-and-sandboxfile
```
