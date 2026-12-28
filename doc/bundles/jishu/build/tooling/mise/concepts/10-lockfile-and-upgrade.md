---
type: Concept
title: 锁文件、可复现与升级
description: mise.lock 的生成与使用——mise lock / --locked / --bump / --check / --dry-run、环境与 monorepo 锁文件、升级 PR 与依赖更新
tags: [mise, lockfile, mise.lock, reproducibility, upgrade, ci]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-lock
    resource: https://mise.jdx.dev/dev-tools/mise-lock.html
    title: "Lockfile (mise.lock)"
---

# 锁文件、可复现与升级

`mise.toml` 里的版本通常是**请求**（`node = "24"`、`"latest"`），而不是精确版本。`mise.lock` 记录这些请求解析出的**精确版本、下载 URL 与校验和**（后端提供时），把它和 `mise.toml` 一起提交，每台机器与 CI 就会装到完全相同的工具 [^mise-lock]。

```sh
mise lock             # 解析配置工具，写 mise.lock（不安装任何东西）
mise install --locked # 严格按 mise.lock 安装
```

> `mise.lock` 只管**工具**，不管应用依赖——`package-lock.json`、`uv.lock` 等仍要保留。锁定安装也不等于离线安装：未缓存的下载与校验仍可能需要网络与 token。

## 怎么开启锁文件

| 设置 | 行为 |
|---|---|
| 配置里 `[settings] lockfile = true` | mise 创建锁文件并随安装/升级自动维护 |
| 未设置 | 已有锁文件会保持更新，但**不会新建**（`MISE_LOCKFILE=1` 同效） |
| `lockfile = false` | 该项目关闭锁文件；与 `locked = true` 同时用是错误 |

```toml
[settings]
lockfile = true
```

## 每个配置对应哪个锁文件

| 工具声明在 | 锁文件 | 是否提交 |
|---|---|---|
| `mise.toml` | `mise.lock` | ✅ |
| `mise.<env>.toml`（如 `mise.test.toml`） | `mise.<env>.lock` | ✅ |
| `mise.local.toml` | `mise.local.lock` | ❌（与 `mise.local.toml` 一起忽略） |
| `mise.<env>.local.toml` | `mise.<env>.local.lock` | ❌ |
| `~/.config/mise/config.toml`（全局） | 同目录 `mise.lock`，由 `mise lock --global` 创建 | 仅当全局配置入库 |
| monorepo 子项目（`[monorepo] lockfile = true`） | monorepo 根的同名锁文件 | ✅ |
| idiomatic 文件（如 `.nvmrc`） | 包含它的最近 `mise.toml` 的锁文件 | ✅ |
| `.tool-versions` | **无锁文件**（先迁移到 `mise.toml`） | — |

- **环境锁文件**只装它自己配置声明的工具，所以不设 `MISE_ENV` 的 CI 只依赖 `mise.lock`；在 `mise.dev.lock` 里 bump 不会让它们的缓存失效。
- **monorepo**：`[monorepo] lockfile = true` 把各子项目锁文件统一到根；从 2026.12.0 起，未设置且有 `mise*.lock` 的 monorepo 会告警，从 2027.6.0 起未设置的默认行为改为根锁文件。要兼容旧版 mise 可显式 `lockfile = false`。切换为 `true` 时下一次锁文件操作会把子项目锁文件合并进根并删除原文件（根条目冲突时胜出）。
- **本地锁文件**：`mise lock --local` 刷新 `mise.local.lock`。

## 更新锁版本的命令矩阵

| 目标 | 命令 |
|---|---|
| 改 `mise.toml` 请求并安装 | `mise use node@26` |
| 安装请求允许的最新版并更新 `mise.lock` | `mise upgrade node` |
| 只把 `mise.lock` 移到允许的最新版（不安装、不改 `mise.toml`） | `mise lock --bump`（可加工具名，如 `--bump node`） |
| 锁一个精确版本但保留前缀请求 | `mise lock node@24.11.0` |
| 严格按 `mise.lock` 安装 | `mise install --locked` |
| 只检查 `mise.lock` 是否最新（不改文件） | `mise lock --check` |
| 预览会改什么（含逐平台条目） | `mise lock --dry-run [--platform linux-x64,macos-arm64]` |

`mise lock --bump` 的要点：

- 精确 pin 会解析成自身并保持不动——要改写 `mise.toml` 里的 pin 用 `mise upgrade --bump`；
- 版本没变的工具**保留原锁定 URL 与校验和**（即使发布者后来重打包了同一版本，如 python-build-standalone）；想换新构建就删掉该条目再 `mise lock`；
- `--json` 输出每个锁定版本变化的工具对象（`name`/`backend`/`lockfile`/`old_versions`/`new_versions`），适合自动化。

自动化示例（在不受控分支上运行请开安全模式）：

```sh
MISE_SAFE=1 mise lock --bump --dry-run --json
```

## 哪些命令会更新锁文件

- `mise use node@24`：改 `mise.toml`，也更新 `mise.lock`（是否会**新建**取决于 `lockfile` 设置）；
- `mise install`：不改 `mise.toml`，更新已有锁文件；
- `mise upgrade`：按请求升级并更新锁文件；`--bump` 还会改写请求；`mise upgrade --interactive` 交互选择；
- `mise lock --bump`：只动锁文件；
- 锁文件只锁**当前 config root** 的工具（包括任务在 `tools`、继承模板、include 的任务文件里声明的工具——mise 会读这些定义但不执行任务/hooks/安装器）。全局/系统配置用 `mise lock --global`。

## 升级 PR（实验）

```sh
mise settings experimental=true
mise generate github-action --upgrade-pr --write
mise upgrade --bump --pr            # 打开更新 PR
mise upgrade --bump --pr --deps     # 同时刷新 Cargo / npm / uv 的 lockfile 范围
```

`mise upgrade --pr` 会：升级工具、按 `mise lock` 的方式跨平台重锁（更新 URL、校验和、provenance、sidecars）、开 GitHub PR。默认行为包括：工具一个 PR、每个检测到的依赖提供者各一个 PR；支持发布年龄过滤的提供者默认 hold 7 天；破坏性包更新拆成单独 PR。可在 `mise.toml` 的 `[upgrade_prs]` 自定义分组、发布年龄、auto-merge、提交信息与验证任务——目标是替代 Renovate / Dependabot 在 mise 项目里的角色。

> 官方建议：接受更新前读 lockfile diff、演练回滚（见 [Review lockfile](https://mise.jdx.dev/dev-tools/review-lock.html)），提交前跑项目自己的检查。

## 与 CI 的配合

```sh
# 安装与校验
mise install --locked
mise lock --check
```

- CI 中想缓存工具：缓存 `installs/` 目录（以及独立安装存储目录），不要缓存整个 data 目录。
- 沙箱/CI 预配链：`mise install --locked --include-lazy && mise doctor --json && mise doctor project --json`。
- 安装任务专属工具（不运行任务）：`mise install --locked --include-task-tools`；但注意即使带 `--locked`，任务专属工具可能没有对应锁条目，不要把该选项当作「把必需工具都声明在 `[tools]`」的替代。

## 相关概念

- [Dev Tools 工具管理](02-dev-tools.md)
- [安全与信任模型](09-security-and-trust.md)
- [CI 与 Docker 落地](../examples/ci-and-docker.md)

[^mise-lock]: Lockfile (mise.lock)，<https://mise.jdx.dev/dev-tools/mise-lock.html>。