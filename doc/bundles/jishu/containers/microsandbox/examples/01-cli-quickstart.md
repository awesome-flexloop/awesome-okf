---
type: Example
title: CLI 快速上手
description: 从安装到 fork/snapshot 复用的一条完整 msb 命令序列，含首次拉镜像的预期耗时说明
tags: [microsandbox, msb, CLI, fork, snapshot, 示例]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/README.md"
    title: 仓库 README（CLI 一节）
    distance: 1
---

# CLI 快速上手

> **前置条件**：macOS（Apple Silicon）／ Linux（KVM）／ Windows（WHP）三者之一，否则命令会在启动虚拟机阶段失败。（F-006）
>
> **执行状态**：本篇命令取自官方 README，**未在本工作区实跑**（Windows 无 WHP），故不附输出。

## 一、安装：六条渠道

任选其一即可，最终产物都是同一个 `msb` 可执行文件：（F-065）

| 平台/生态 | 命令 |
|---|---|
| macOS / Linux | `curl -fsSL https://install.microsandbox.dev \| sh` |
| Windows | `irm https://install.microsandbox.dev/windows \| iex` |
| Homebrew | `brew tap` 安装（README 给出 tap 路径） |
| Node | `npm i -g microsandbox` |
| Python | `uv tool install microsandbox` |
| Rust | `cargo install microsandbox` |

## 二、跑第一条命令

```bash
msb run --image alpine:latest -- echo "hello from microvm"
```

要点：

- `--` 之后是**在沙箱内**执行的命令，不是宿主命令。
- 镜像来自 OCI registry，首次使用会拉取，**首次较慢，后续复用缓存**。（F-009、F-022）

## 三、创建、执行、停止、删除

```bash
# 创建一台常驻沙箱（不执行命令）
msb create --name demo --image alpine:latest

# 在既有沙箱内执行
msb exec demo -- sh -c "uname -a && cat /etc/os-release"

# 查看沙箱与进程
msb ls
msb ps
msb inspect demo
msb metrics demo

# 停止（保留）与删除（回收）
msb stop demo
msb start demo
msb rm demo
```

四个命令的语义边界要分清：（F-013）

| 命令 | 保留沙箱 | 保留状态 |
|---|---|---|
| `msb stop` | 是 | 是（可 `start`） |
| `msb start` | 是 | 继续既有状态 |
| `msb rm` | 否 | 否 |

## 四、建立结构认知：层级视图

```bash
msb --tree
msb --tree -CL 2
```

`--tree` 以树形展示沙箱及其内部结构，`-CL` 控制展开层数。（F-015）

沙箱数量上升后，`--tree -CL 1` 比逐台 `inspect` 更快定位「哪台在跑、哪台是空的」。

## 五、复用：fork 与 snapshot

这是 microsandbox 相对「一次性容器」最有价值的用法。（F-008）

```bash
# 1) 先创建一台并预热（装依赖、下载数据…）
msb create --name base --image ubuntu:24.04
msb exec base -- sh -c "apt-get update && apt-get install -y curl"

# 2a) 从运行态分叉出并行副本
msb fork base --name worker-1
msb fork base --name worker-2

# 2b) 或把当前状态固化为完整快照，供以后反复起
msb snap create --full --name warm-apt
msb create --from-snapshot warm-apt --name later-1
```

选择标准：

| 需求 | 用哪个 | 理由 |
|---|---|---|
| 同一时刻开 N 份并行副本 | `msb fork` | 复制运行态，跳过 boot 与初始化 |
| 跨时间段复用同一基线 | `msb snap create --full` | 静态基线，可长期保存 |
| 从基线起一台新沙箱 | `msb create --from-snapshot` | 新建，不是把旧沙箱复活 |

## 六、镜像管理

```bash
msb pull alpine:latest
msb image ls
msb image rm alpine:latest
```

镜像在宿主侧缓存，`msb image rm` 只影响本地缓存，不影响 registry。（F-013）

## 七、常见误判与对应动作

| 现象 | 常见误判 | 正确动作 |
|---|---|---|
| 首次 `run` 很慢 | 「启动慢」 | 先确认是否在拉镜像；`msb image ls` 看是否有缓存（F-022） |
| 命令在启动虚拟机阶段失败 | 「代码/命令写错」 | 先核平台前提：KVM / WHP / Apple Silicon（F-006） |
| `stop` 之后数据还在 | 「stop 应该清空」 | `stop` 保留状态，清空用 `rm`（F-013） |
| `create --from-snapshot` 后旧沙箱没变化 | 「快照恢复」 | 这是新建一台，旧沙箱不受影响（F-008） |

## 八、这篇示例覆盖不到的部分

- **真实性能数字**：本篇不提供任何实测耗时，原因是未在合格平台运行（见文首声明）。
- **网络策略与密钥注入**：需要 Sandboxfile 或 SDK 表达，见 [02 Sandboxfile 与五语言 SDK](02-sdk-and-sandboxfile.md)。
- **协议层行为**：CLI 背后的帧格式与 generation 协商见 [03 三条 wire 协议](../concepts/03-protocol-and-generations.md)。
