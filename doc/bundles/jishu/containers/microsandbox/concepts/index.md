---
type: toctree
title: microsandbox 核心概念
---

# 核心概念

本束概念文档按「定位 → 结构 → 契约 → 状态 → 信任 → 接口 → 规范」七段组织，共 7 篇，全部事实锚定 F-001 ~ F-066。

| 文档 | 内容 |
|---|---|
| [01 定位与边界](01-what-is-microsandbox.md) | 产品定位、六类负载、平台前提、启动口径脚注（F-001 ~ F-007、F-011、F-012） |
| [02 架构分层与 crate 地图](02-architecture-and-crates.md) | `sdk/`、`crates/`、`packages/` 三根与客户机 agent 的职责分界（F-023 ~ F-026、F-064、F-065） |
| [03 三条 wire 协议与 generation 演进](03-protocol-and-generations.md) | 帧格式、generation 8–13、六条演进规则、control 端点分派（F-031 ~ F-056） |
| [04 快照、分叉与生命周期](04-snapshot-fork-and-lifecycle.md) | fork / snapshot / detached 运行与命令面（F-008、F-013、F-015、F-022） |
| [05 受保护存储与凭据收敛](05-protected-storage-and-secrets.md) | `sbx/guest-state/` → `/.msb` 单点导出、secrets 永不入 VM（F-009 ~ F-010、F-027 ~ F-030） |
| [06 SDK 面与双向兼容](06-sdk-surface-and-compatibility.md) | 五语言 SDK、兼容地板 v0.6.x、8 方向复核清单（F-016 ~ F-022、F-036 ~ F-040） |
| [07 工程规范与校验门](07-engineering-conventions.md) | 提交规范、Rust 分节顺序、构建签名、六类校验命令（F-057 ~ F-063） |

```{toctree}
:caption: 核心概念
:maxdepth: 2

01-what-is-microsandbox
02-architecture-and-crates
03-protocol-and-generations
04-snapshot-fork-and-lifecycle
05-protected-storage-and-secrets
06-sdk-surface-and-compatibility
07-engineering-conventions
```
