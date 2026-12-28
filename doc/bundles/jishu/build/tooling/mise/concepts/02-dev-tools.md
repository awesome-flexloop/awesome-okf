---
type: Concept
title: Dev Tools 工具管理
description: mise 的 [tools] 声明与版本管理完整命令面——版本请求语法、install/use/ls/outdated/upgrade/unuse/prune、自动更新与锁文件衔接
tags: [mise, dev-tools, tools, versions, upgrade, version-request]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-devtools
    resource: https://mise.jdx.dev/dev-tools/
    title: "Dev tools"
  - id: mise-versions
    resource: https://mise.jdx.dev/dev-tools/versions.html
    title: "Version requests"
---

# Dev Tools 工具管理

## 工具是如何被选中的（四步模型）

官方把工具解析拆成一条清晰的流水线 [^mise-devtools]：

1. **读配置**：从当前目录逐级向上读到全局配置（`~/.config/mise/config.toml`），越近的文件优先级越高（见 [配置系统](05-configuration.md)）。
2. **查 registry**：短名（如 `node`）经 registry 映射到一个 [backend](03-backends.md)，由 backend 负责列版本与安装。
3. **解析版本请求**：如 `24`、`latest`、`lts`；已安装的匹配版本会优先复用，`mise.lock` 可以把结果固定下来。
4. **注入 `PATH`**：把选中版本放进当前命令、任务或 shell 的 `PATH`。`mise exec` 与 `mise run` 会自动先装缺失工具。

```mermaid
flowchart LR
    A["mise.toml<br/>[tools] node = 24"] --> B["Registry<br/>node → core:node"]
    B --> C["Backend<br/>列版本 / 安装"]
    A --> D["版本请求解析<br/>24 → 24.x.y"]
    C --> D
    D --> E["installs/node/24.x.y<br/>复用已安装版本"]
    E --> F["PATH / shims / exec / run"]
```

每个版本只装一份，位于 `~/.local/share/mise/installs/<tool>/<version>/`，所有选它的项目共用这一份（Windows 在 `%LOCALAPPDATA%\mise`，见 [目录布局](#目录布局)）。

## 声明语法：`[tools]`

```toml
[tools]
node = "24"                              # 字符串：版本请求
python = ["3.13", "3.12"]                # 数组：多版本（前者优先）
rust = "stable"                          # 别名 / 渠道
"cargo:cargo-nextest" = "0.9"            # 指定 backend 前缀
"github:BurntSushi/ripgrep" = "15"       # github 后端
"npm:prettier" = "3"                     # npm 后端
terraform = { version = "1.9", auto_update = true }   # 表：带选项
```

带选项的表可以放：`version`、`postinstall`、`auto_update`、`minimum_release_age`、`os`/`arch` 平台条件、`lazy` 等（完整列表见 [Tool options](https://mise.jdx.dev/dev-tools/tool-options.html)）。

> **注意**：`[tools]` 的合并是**按工具名整体替换**——最近文件的 `node` 条目会替换父目录的整个 `node` 条目（包括选项），但不会影响其他工具。

## 版本请求语法

| 写法 | 含义 |
|---|---|
| `latest` | 最新稳定版 |
| `24` / `24.11` | 系列/前缀匹配的最新版 |
| `24.11.1` | 精确版本 |
| `lts` | 长期支持版本线（工具支持时） |
| `prefix:24` | 显式前缀匹配 |
| `sub:24.1` | 子串匹配（mise 独有） |
| `path:/abs/path` | 把现成目录当作该工具的版本（不安装） |
| `ref:main` / `rev:<sha>` / `tag:v1` / `branch:dev` | Git 引用版本（`ref:`/`rev:` 需要信任） |
| `mise latest node` | 查询最新版；`mise ls-remote node` 列出所有可安装版本 |

> `prefix:`、`sub:`、带 backend 前缀的请求是 **mise-only** 写法，不能写进给 asdf 用户共用的 `.tool-versions`。

## 日常命令面

| 目标 | 命令 |
|---|---|
| 加/改项目工具版本（会安装并写 `mise.toml`） | `mise use node@24` |
| 固定解析后的精确版本 | `mise use --pin node@24` |
| 写入个人全局默认 | `mise use --global node@24` |
| 只安装、不改配置 | `mise install`（`mise install node@24` 安装指定版本） |
| 一次跑某版本 | `mise exec node@24 -- node --version` |
| 看当前目录生效版本与来源 | `mise ls --current`（`mise ls --json` 给脚本） |
| 看可安装版本 / 最新版 | `mise ls-remote node` / `mise latest node` |
| 看命令指向 | `mise which node` / `mise where node` |
| 看有没有新版 | `mise outdated`（`--bump` 对比全局最新） |
| 升级（不改请求） | `mise upgrade node`（`--bump` 升级并改写请求） |
| 移除配置里的请求 | `mise unuse node` |
| 删除已安装版本 | `mise uninstall node@22`（`--all` 删该工具全部） |
| 清理不再被任何配置需要的版本 | `mise prune`（先 `--dry-run` 或 `mise ls --prunable`） |
| 全局安装（系统目录） | `mise install --system` |

### `mise install` 的常用开关

- `--include-task-tools`：把任务自己声明的工具也安装（不运行任务），用于预热 CI/容器/离线缓存。
- `--include-lazy`：连标记 `lazy = true` 的工具也安装。
- `--locked`：严格按 `mise.lock` 安装，拒绝漂移（CI 必备，见 [锁文件](10-lockfile-and-upgrade.md)）。
- `--monorepo`：安装 monorepo 中各 `config_roots` 的工具并集。

### `mise upgrade` 与自动更新

```sh
mise upgrade --dry-run        # 预览
mise upgrade --interactive    # 交互挑选
mise upgrade --bump --no-global   # 只 bump 项目配置
mise outdated                 # 先看谁有新版本
```

- `mise upgrade` 只在当前请求范围内升级（`node = "24"` 升到最新 24.x，不改请求）。
- `--bump` 升级到最新并**改写请求**（`24` → `26`），精度保持一致。
- **自动更新**（`auto_update`）：只能写在**全局配置**里的工具条目上；shim 或 `mise exec` 启动工具时若距上次检查超过间隔，先升级再运行；激活的 shell 则在提示符出现时后台更新。精确版本不更新；CI、离线或 `locked = true` 时不更新。
- **最小发布年龄**：`minimum_release_age` 默认 **24h**（对所有有默认缺省的后端），所以自动更新通常在发布后 **24–48h** 才可见。
- **升级 PR**：实验性的 `mise upgrade --bump --pr [--deps]` 可替代 Renovate/Dependabot 开更新 PR（带 `--deps` 时还会顺带刷新 Cargo/npm/uv lockfile）。

### 删除工具的语义差异

| 命令 | 改配置 | 删已安装版本 |
|---|---|---|
| `mise unuse node` | 移除请求 | 删除不再被任何已跟踪配置需要的版本 |
| `mise uninstall node@22` | 不改 | 删该版本（`--all` 删全部） |
| `mise prune` | 不改 | 删所有不再被任何配置/工具存根需要的版本 |

`mise` 用 `~/.local/state/mise/tracked-configs` 与 `tracked-stubs` 记住「哪些配置需要哪些版本」；仍在运行的进程所用的版本不会被 `prune` 删掉。

## 自动安装机制

配置里的工具缺失时，mise 可以在某些场景（如 shim 被调用、`mise exec`、命令未找到处理器、`mise run`）自动安装——由 `auto_install` 设置控制（设为 `false` 关闭前四类），`auto_install_disable_tools` 可按工具排除。`lazy = true` 的工具首次使用时才安装。

## 目录布局

| 用途 | Linux | macOS | Windows | 覆盖变量 |
|---|---|---|---|---|
| 全局配置 | `~/.config/mise` | `~/.config/mise` | `%USERPROFILE%\.config\mise` | `MISE_CONFIG_DIR` |
| 缓存（可重建） | `~/.cache/mise` | `~/Library/Caches/mise` | `%TEMP%\mise` | `MISE_CACHE_DIR` |
| 本地状态 | `~/.local/state/mise` | `~/.local/state/mise` | `%USERPROFILE%\.local\state\mise` | `MISE_STATE_DIR` |
| 已安装工具/插件/shims | `~/.local/share/mise` | `~/.local/share/mise` | `%LOCALAPPDATA%\mise` | `MISE_DATA_DIR` |
| 系统配置 | `/etc/mise` | `/etc/mise` | `\etc\mise` | `MISE_SYSTEM_CONFIG_DIR` |

- 已安装版本在 `installs/<tool>/<version>/`；Windows 的安装目录放在 `%LOCALAPPDATA%\mise\i\`（短路径，给 260 字符路径上限留余量）。
- 这些目录变量要在**启动 mise 的环境**（shell 启动文件 / CI job）里设置，**不要写进 `[env]`**：mise 在读取 `mise.toml` 之前就要决定目录。
- 不要把 asdf 和 mise 指向同一个 data 目录：两者布局相似但不互相协调。
- 不要把 `MISE_CACHE_DIR` 指到配置或工具目录：清缓存会清掉里面的一切。

## 相关概念

- [后端与 Registry](03-backends.md)
- [配置系统](05-configuration.md)
- [锁文件、可复现与升级](10-lockfile-and-upgrade.md)
- [CLI 命令速查表](../references/cli-cheatsheet.md)

[^mise-devtools]: Dev tools，<https://mise.jdx.dev/dev-tools/>。
[^mise-versions]: Version requests，<https://mise.jdx.dev/dev-tools/versions.html>。