---
type: Reference
title: mise CLI 命令速查表
description: 按场景分组的 mise 常用命令与关键参数速查——安装、tools、env、tasks、配置、诊断、锁文件、bootstrap、MCP
tags: [mise, references, cli, cheatsheet]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# mise CLI 命令速查表

> 采集日期 2026-12-28，以官方文档为准；完整子命令见 `https://mise.jdx.dev/cli/<command>.md` 与 `mise <cmd> --help`。

## 安装与版本

| 命令 | 说明 |
|---|---|
| `curl -fsSL https://mise.run \| sh` | macOS/Linux 安装 |
| `irm https://mise.run/powershell \| iex` | Windows PowerShell 安装 |
| `mise --version` | 查看版本（日历版本，如 `2026.12.9`） |
| `mise self-update` | 自更新 |
| `mise doctor` / `mise doctor --json` | 体检 / JSON 诊断 |
| `mise doctor project --json` | 运行项目声明的检查 |

## Dev tools

| 命令 | 说明 |
|---|---|
| `mise use node@24` | 安装并写入当前项目 `mise.toml` |
| `mise use --global node@24` | 写入全局配置 |
| `mise use --pin node@24` | 写解析后的精确版本 |
| `mise use --path .tool-versions --pin node@24` | 写指定文件（如 asdf 兼容文件） |
| `mise install` | 安装当前配置声明的工具 |
| `mise install --locked` | 严格按 `mise.lock` 安装 |
| `mise install --include-task-tools` | 连任务专属工具一起装 |
| `mise install --include-lazy` | 连 `lazy = true` 工具一起装 |
| `mise install --monorepo` | 安装 monorepo 各 config root 的工具并集 |
| `mise install --system` | 安装到系统目录 |
| `mise exec -- <cmd>` / `mise x -- <cmd>` | 用当前项目工具/环境执行命令 |
| `mise exec node@24 -- node -v` | 临时用某版本执行 |
| `mise ls` / `mise ls --current` / `mise ls --json` | 列出工具 / 只看当前目录生效 / JSON |
| `mise ls-remote node` | 列出可安装版本 |
| `mise latest node` | 最新版 |
| `mise outdated` / `mise outdated --bump` | 看可升级项 |
| `mise upgrade node` | 在当前请求范围内升级 |
| `mise upgrade --bump` | 升级并改写请求 |
| `mise upgrade --interactive` | 交互式选择升级 |
| `mise upgrade --dry-run` | 预览升级 |
| `mise upgrade --bump --pr [--deps]` | 开升级 PR（实验） |
| `mise unuse node` | 从配置移除请求 |
| `mise uninstall node@22` / `--all` | 删已安装版本 |
| `mise prune` / `mise ls --prunable --json` | 清理 / 列出可清理项 |
| `mise which node` / `mise where node` | 命令指向 / 安装目录 |
| `mise tool ripgrep --backend` | 查看实际后端 |
| `mise registry ripgrep` | 查看 registry 后端顺序 |
| `mise backends ls` | 查看支持的后端 |
| `mise backends switch` | 把锁条目切到 registry 当前后端 |

## 环境变量

| 命令 | 说明 |
|---|---|
| `mise set NODE_ENV=development` | 写入当前项目 `[env]` |
| `mise set NODE_ENV` | 读值 |
| `mise set` | 列出变量、值与来源 |
| `mise set -E staging FOO=bar` | 写入 `mise.staging.toml` |
| `mise set -g FOO=bar` | 写入全局配置 |
| `mise unset NODE_ENV` | 删除变量 |
| `mise env` / `mise env --json` / `mise env --dotenv` | 打印解析后的环境 |
| `mise en` | 新开一个带当前环境的 shell（不随 cd 更新） |

## Tasks

| 命令 | 说明 |
|---|---|
| `mise run <task>` | 运行任务（自动带工具与环境；缺失工具会先装） |
| `mise run --force <task>` | 强制重跑（连同依赖） |
| `mise run --dry-run <task>` | 预览 |
| `mise run --task-cache off <task>` | 当次关闭产物缓存 |
| `mise tasks ls` | 列出任务 |
| `mise tasks --all` | 列出 monorepo 全部任务 |
| `mise tasks info <task>` | 任务定义与依赖 |
| `mise tasks add hello -- node -e "..."` | 快捷创建任务 |
| `mise watch <task>` | 文件变化时重跑 |
| `mise //projects/frontend:build` | 运行 monorepo 路径任务 |
| `mise :build` | 运行当前项目的任务 |
| `mise '//...:test'` | 运行所有项目的 test |

## 配置与上下文

| 命令 | 说明 |
|---|---|
| `mise config` / `mise config ls` | 列出加载的配置（低 → 高优先级） |
| `mise config get <key>` / `mise config set <key> <value>` | 读写配置 |
| `mise trust` / `mise trust --show` / `mise untrust <file>` | 信任 / 查看 / 撤销 |
| `mise status` / `mise status --json` | 项目概览（工具/任务/环境变量名/锁文件） |
| `mise settings` / `mise settings set <k=v>` | 查看/修改设置 |
| `mise generate config --tool-versions <file> [--dry-run]` | 从 `.tool-versions` 生成配置 |
| `mise generate github-action --upgrade-pr --write` | 生成升级 PR 的 GitHub Action（实验） |

## 锁文件

| 命令 | 说明 |
|---|---|
| `mise lock` | 生成/更新 `mise.lock`（不安装） |
| `mise lock --bump [node]` | 锁到请求允许的最新版（不改 `mise.toml`） |
| `mise lock --check` | 检查锁文件是否最新 |
| `mise lock --dry-run [--platform linux-x64,macos-arm64]` | 预览 |
| `mise lock --global` | 锁全局/系统配置工具 |
| `mise lock --local` | 刷新 `mise.local.lock` |
| `mise lock node@24.11.0` | 锁精确版本（保留前缀请求） |

## 激活与 shims

| 命令 | 说明 |
|---|---|
| `eval "$(mise activate bash)"` | bash 激活（zsh/fish 等见 Shell setup） |
| `eval "$(mise hook-env -s bash)"` | 手动刷新当前 shell 的工具/环境（激活底层机制） |
| `mise reshim` | 重建 shims |
| `mise hook-env --help` | hook-env 选项 |

## Bootstrap / Dotfiles / Skills / MCP

| 命令 | 说明 |
|---|---|
| `mise bootstrap --dry-run` / `mise bootstrap` / `mise bootstrap status` | 机器配置预览 / 应用 / 状态 |
| `mise bootstrap --only dotfiles,tools` / `--skip tools,task` | 选择部分运行 |
| `mise bootstrap --from <repo>` / `--adopt <repo>` | 从仓库引导 / 接管全局配置仓库 |
| `mise dot ...` / `mise dot undo` | dotfiles 管理 / 撤销上次变更 |
| `mise skills ls` / `mise skills sync --global` / `--agents-md` | 内置 Skill 与 AGENTS.md 提示 |
| `mise mcp` / `mise --cd <dir> mcp` | 启动 MCP 服务器（stdio） |

## 环境变量（常用）

| 变量 | 作用 |
|---|---|
| `MISE_ENV` / `-E <env>` | 选择配置环境 |
| `MISE_SAFE=1` | 安全模式（拒绝任务、模板 exec、插件安装，跳过 hooks 与 `_.source`） |
| `MISE_DEBUG=1` | 调试输出 |
| `MISE_NO_HOOKS=1` | 禁用 hooks |
| `MISE_TASK_CACHE=off` | 关闭产物缓存 |
| `MISE_LOCKFILE=1` | 同「未设置 lockfile 设置」：维护但不新建锁文件 |
| `MISE_CONFIG_DIR` / `_CACHE_DIR` / `_STATE_DIR` / `_DATA_DIR` | 覆盖四类目录（须在启动 mise 的环境设置） |
| `MISE_BACKENDS_<TOOL>` | 覆盖某短名的后端 |
| `MISE_QUIET` / `MISE_VERBOSE` | 输出级别（以官方 CLI 文档为准） |

## 相关文档

- [官方文档地图](official-docs-map.md)
- [事实台账与核验边界](facts-and-verification.md)
- [概念：02 Dev Tools](../concepts/02-dev-tools.md) · [06 任务](../concepts/06-tasks.md) · [09 安全](../concepts/09-security-and-trust.md)