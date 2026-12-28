---
type: Example
title: CI 与 Docker 落地示例
description: 在 GitHub Actions 与 Dockerfile 中使用 mise 的推荐姿势——jdx/mise-action、mise install --locked、缓存、任务执行、doctor 校验与常见坑
tags: [mise, example, ci, github-actions, docker, locked, cache]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# CI 与 Docker 落地示例

覆盖概念：[Dev Tools](../concepts/02-dev-tools.md) · [锁文件](../concepts/10-lockfile-and-upgrade.md) · [激活与垫片](../concepts/08-activation-and-shims.md) · [安全与信任](../concepts/09-security-and-trust.md)

## 原则

1. **CI 不依赖 `~/.zshrc`**：用 `mise install --locked` + `mise run`/`mise exec --`，或由 action 完成激活。
2. **锁文件是 CI 的契约**：`mise.toml` + `mise.lock` 一起提交；`mise install --locked` 拒绝版本漂移。
3. **缓存 `installs` 目录**，不要缓存整个 data 目录（插件、shims 是派生物的混合体）；缓存键包含操作系统与 lockfile 哈希。
4. **CI 中默认信任项目配置**（官方行为说明），不需要交互式 `mise trust`；不想让项目配置执行代码就设 `MISE_SAFE=1`。

```mermaid
flowchart LR
    A["checkout"] --> B["setup mise<br/>jdx/mise-action"]
    B --> C["cache installs/<tool>/<ver><br/>key: os + hash(mise.lock)"]
    C --> D["mise install --locked"]
    D --> E["mise run ci<br/>或 mise exec -- <cmd>"]
    E --> F["mise lock --check<br/>（可选）"]
```

## GitHub Actions（推荐：`jdx/mise-action`）

```yaml
name: ci
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: jdx/mise-action@v2
        with:
          version: latest          # 或者固定一个 mise 版本
          install: true            # 等价于随后执行 mise install（支持 --locked 用下面的 run 步骤控制）
          cache: true              # 缓存 mise 的安装目录

      - name: Install exact tools from lockfile
        run: mise install --locked

      - name: Run project tasks
        run: |
          mise run lint
          mise run test
          mise run build

      - name: Verify lockfile is up to date
        run: mise lock --check
```

> `jdx/mise-action` 的 `install`、`cache`、`version` 等输入以该 action 的 README 为准；不确定时用下面「手动安装」写法，行为最透明。
>
> **注意**：`mise install --locked` 要求 `mise.lock` 已存在（`mise lock` 生成并提交）；`mise lock --check` 应在干净检出上运行。

## GitHub Actions（手动、零第三方 action）

```yaml
      - name: Install mise
        run: |
          curl -fsSL https://mise.run | sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"

      - name: Cache mise installs
        uses: actions/cache@v4
        with:
          path: ~/.local/share/mise/installs
          key: mise-${{ runner.os }}-${{ hashFiles('mise.lock', 'mise.toml') }}
          restore-keys: mise-${{ runner.os }}-

      - name: Install tools
        run: mise install --locked

      - name: Test
        run: mise run test
```

## GitLab CI / 其他 CI

```yaml
test:
  image: ubuntu:24.04
  variables:
    MISE_DATA_DIR: "$CI_PROJECT_DIR/.mise-data"   # 方便放进 CI 缓存
  cache:
    key: mise-$CI_COMMIT_REF_SLUG
    paths:
      - .mise-data/installs
  before_script:
    - apt-get update && apt-get install -y curl git
    - curl -fsSL https://mise.run | sh
    - export PATH="$HOME/.local/bin:$PATH"
  script:
    - mise install --locked
    - mise run ci
```

## 预热：安装任务自己的工具

`mise install` 默认不安装**任务专属工具**（任务 `tools` 字段里的）。需要预热或做离线镜像时：

```sh
mise install --locked --include-task-tools
```

同时也要注意：即使加了 `--locked`，任务专属工具可能没有对应锁条目；把真正必需的运行时声明在 `[tools]` 里更稳妥。

## Dockerfile 模板

```dockerfile
FROM ubuntu:24.04
ARG MISE_VERSION=latest
ENV DEBIAN_FRONTEND=noninteractive
ENV PATH="/root/.local/bin:${PATH}"

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl git ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# 1) 安装 mise 本体（固定版本时用 https://mise.jdx.dev/installing-mise.html 的方式）
RUN curl -fsSL https://mise.run | sh

WORKDIR /app

# 2) 先只复制清单，利用 Docker 层缓存安装工具
COPY mise.toml mise.lock ./
RUN mise trust && mise install --locked

# 3) 再复制源码并执行构建任务
COPY . .
RUN mise run build
```

要点：

- 先复制清单再复制源码，`mise install --locked` 的层可复用；
- 镜像内不需要 shell 激活：用 `mise run` / `mise exec --`；需要交互或 IDE 场景时 `mise activate` 后进入 shell；
- `mise install --locked` 是「严格版本」不是「离线」：镜像构建需要网络（或你自己准备离线缓存/mirror）；
- 镜像构建环境里 `mise trust` 只需对项目配置做一次（CI 里可能自动信任，但 Docker 构建不要依赖交互提示）。

## 缓存时的清理

- `mise prune` 是面向「本机跟踪配置」的清理，**不要在 CI 里对共享缓存跑**；需要判断哪些可以删除时先 `mise ls --prunable --json` 看清单。
- 用 `mise ls --current --json` 可以输出当前选中的版本与来源，便于在 CI 日志里留痕。

## 常见坑

| 症状 | 原因/对策 |
|---|---|
| `mise: command not found` | `~/.local/bin` 未进 PATH（手动安装时加 `$GITHUB_PATH`） |
| `mise install --locked` 失败：`mise.lock` 不存在 | 先 `mise lock` 并提交 |
| 版本和本地不一致 | lockfile 没提交/没更新；`mise lock --check` 验证 |
| 任务里调用的工具找不到 | 任务专属 `tools` 未安装：`mise install --include-task-tools`，或把工具写进 `[tools]` |
| 慢 | 没缓存 `installs/`；或每次 CI 都重装；用缓存键带 `hashFiles('mise.lock')` |
| 机器人/自动化在不受控分支跑 mise | 设 `MISE_SAFE=1`（安全模式下任务与模板 `exec()` 被拒，HTTP 版本解析仍可用） |

## 相关示例

- [多语言项目一键环境](polyglot-project.md)
- [AI Coding Agent 接入](coding-agent-setup.md)