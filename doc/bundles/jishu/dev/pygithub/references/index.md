---
okf_version: "0.2"
type: Reference
title: "PyGithub 信源与速查索引"
description: "事实台账、源码地图与常量/认证/异常速查表导航"
---

# 信源与速查

本目录登记本包的事实依据与速查工具，全部信源指向公开上游仓库 `https://github.com/PyGithub/PyGithub` 的快照 `c46b502`（2026-12-09）。

* [事实台账与核验边界](facts-and-verification.md) — F-001~F-080 编号事实、来源定位、V 门对抗审查 6 条与未实机验证说明。
* [上游文档与源码地图](source-map.md) — `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`doc/`、`github/`、`async/`、`tests/` 阅读入口。
* [常量、认证与异常速查](cheatsheet.md) — 默认常量、认证决策表、异常映射、分页与异步迁移六条。

> 本包为只读静态核对产物，未安装依赖、未执行测试、未发起 GitHub 远程请求；引用数字须连同快照哈希与统计口径一起引用。

```{toctree}
:hidden:
:maxdepth: 7

facts-and-verification
source-map
cheatsheet
```
