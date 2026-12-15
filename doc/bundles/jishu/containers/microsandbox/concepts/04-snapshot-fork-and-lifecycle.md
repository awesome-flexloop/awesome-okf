---
type: Concept
title: 快照、分叉与生命周期
description: msb 命令面、Fork 与 Snapshot 的语义差别、镜像拉取与缓存、detached 长期运行的适用边界
tags: [microsandbox, msb, fork, snapshot, 生命周期, OCI, 镜像缓存]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/README.md"
    title: 仓库 README（CLI 与 Sandboxfile 示例）
    distance: 1
  - id: S2
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/docs/getting-started/introduction.mdx"
    title: 官方入门文档
    distance: 1
---

# 快照、分叉与生命周期

> **一句话结论**：microsandbox 把「启动一台 microVM」这件事拆成「创建」「运行」「复用」三段，并用 fork 与 snapshot 两个机制分别承担「从运行态再复制一份」与「从某个状态重新起一份」。

本篇覆盖 **F-008、F-009、F-011、F-013、F-015、F-022**。

## 一、命令面全景

`msb` 的子命令可以按生命周期分四组：（F-013）

| 组 | 命令 | 作用 |
|---|---|---|
| 创建与运行 | `msb run`、`msb create`、`msb exec` | 跑一次性命令 / 建常驻沙箱 / 在既有沙箱内执行 |
| 复用 | `msb fork`、`msb snap create`、`msb create --from-snapshot` | 从运行态分叉 / 打快照 / 从快照起 |
| 观察 | `msb ls`、`msb ps`、`msb inspect`、`msb metrics` | 列表、进程、详情、指标 |
| 生命周期 | `msb stop`、`msb start`、`msb rm` | 停止、重启、删除 |
| 镜像 | `msb pull`、`msb image ls`、`msb image rm` | 拉取与本地镜像管理 |

`msb --tree` 与 `msb --tree -CL 2` 提供层级视图（`-CL` 控制层数），适合在沙箱数量较多时建立结构认知，而不是逐台 `inspect`。（F-015）

## 二、fork 与 snapshot 的语义差别

两个机制经常被混为一谈，但它们在「复制什么」上不同：（F-008）

| 机制 | 命令 | 起点 | 典型用途 |
|---|---|---|---|
| **Fork** | `msb fork` | 一台**正在运行**的沙箱 | 从已预热的环境并行开出 N 份，跳过冷启动与初始化 |
| **完整快照** | `msb snap create --full` | 当前状态落盘为完整快照 | 把「装好依赖的环境」固化，供后续反复起 |
| **从快照创建** | `msb create --from-snapshot` | 一份既有快照 | 冷启动的替代路径 |

判断标准很实用：**要在「同一时刻」开出多份并行副本，用 fork；要跨时间复用同一份基线，用 snapshot**。前者消耗的是运行态复制成本，后者消耗的是存储与恢复成本。

这也解释了第 01 篇的结论——降低平均启动成本的主手段不是让冷启动更快，而是**把冷启动次数压到最低**：预热一次，之后全用 fork / snapshot。

## 三、镜像来源与首次成本

沙箱的根文件系统来自 OCI 镜像：（F-009）

- 兼容 Docker Hub、GHCR 与任意标准 registry，即「类 Docker 工作流」——已有镜像不必重建。
- 首次 `create()` 需要拉取镜像，官方明确说明**首次较慢，后续复用缓存**。（F-022）

由此得到一条排障口径：**首次创建慢是预期行为，不是性能缺陷**。要区分「拉镜像慢」与「启动慢」，需要在镜像已在本地缓存后重测。

## 四、长期运行与 detached

沙箱支持 detached 长期运行：（F-011）

适用场景是「沙箱寿命长于一次命令」的用法：常驻开发环境、长期抓取任务、需要多轮 `exec` 的有状态会话。

但要注意它的语义边界：

1. **detached 不等于守护化运维**。运行时没有 daemon（F-003），不存在一个独立进程持续监控沙箱健康；沙箱的存活依赖宿主侧状态记录与实际进程。
2. **detached 不等于自动回收**。清理需要显式 `msb rm`；进程异常终止后的残留状态需要靠 `msb ls` 发现。
3. **detached 与「快照可恢复」是两件事**。fork 得到的是运行态副本，快照得到的是可重建的静态基线；不要把「能 fork」理解为「能恢复历史状态」。

## 五、生命周期中的三条常见误判

| 误判 | 实际语义 | 依据 |
|---|---|---|
| 「创建完就在跑」 | `create` 与 `start`/`run` 分离，创建后可用于后续 `exec`，但一次性任务应走 `run` | F-013 |
| 「stop 之后状态就没了」 | `stop` 与 `rm` 分离，停止保留沙箱，删除才回收 | F-013 |
| 「有快照就能热恢复」 | `create --from-snapshot` 是**新建**一台，不是把旧沙箱复活 | F-008 |

## 六、洞察

**I-1（续）启动成本的正确摊薄方式是复用，不是加速。**

- **现象**：仓库同时提供 fork、完整快照、从快照创建三种复用路径（F-008），而冷启动数字只有一个平台相关的单一指标（F-007）。
- **根因**：microVM 的固定成本（guest boot + agent 握手 + 根盘就绪）无法通过优化单点消除，只能通过**降低发生次数**摊薄；fork 把「boot」替换为「复制运行态」，snapshot 把「boot + 初始化」替换为「恢复镜像」。
- **影响**：在需要 N 份同构环境的场景（并行评测、批量抓取、多分支 CI），冷启动总成本为 O(N × boot)，而 fork 方案约为 O(boot + N × copy)；两者随 N 增长的斜率不同，N 越大差距越大。
- **建议**：把「预热一次 → fork 多份」作为默认批处理范式；把「完整快照」用于跨批次复用；并在容量规划时分别测量三类耗时（拉镜像、冷启动、fork），而不是只测一个「启动时间」。

## 七、小结

三句话：**fork 走运行态、snapshot 走基线**；**首次创建慢是拉镜像，不是启动慢**；**detached 只是寿命长，不带来运维能力**。
