---
type: Index
title: argcomplete 信源登记索引
description: 3 份信源的入口：官方文档、源码快照、公开 API 与协议变量速查。
tags: [argcomplete, references, index]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
status: stable
---

# 信源登记索引

| 文档 | 登记内容 | 可复核项 |
|---|---|---|
| [官方文档登记](official-documentation.md) | 官网地址、构建来源、页面结构、关键结论出处 | URL、访问日期、对应仓库文件 |
| [源码快照登记](source-snapshot.md) | 快照路径、文件清单与字节数、版本坐标、未覆盖范围 | 逐文件字节数、打包元数据 |
| [公开 API 与协议变量速查](api-surface.md) | 导出符号、`__call__` 参数、环境变量与格式 | 模块导入行与读取点行号 |

信源使用规则：

1. 面向用户的用法以官方文档为准；
2. 实现细节以源码快照为准，两者冲突时以快照代码为准并在页面中登记差异；
3. 本 bundle 不引用浮动分支，任何「最新版本」表述都不作为事实。

```{toctree}
:hidden:
:maxdepth: 2

official-documentation
source-snapshot
api-surface
```
