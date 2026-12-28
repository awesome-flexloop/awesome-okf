---
type: Concept
title: Bootstrap 与 Dotfiles
description: mise bootstrap 的声明式机器配置——能声明什么、25 步运行顺序、--only/--skip、幂等与重跑、dotfiles 跟踪与历史回滚、从仓库 bootstrap
tags: [mise, bootstrap, dotfiles, machine-setup, services, packages]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-bootstrap
    resource: https://mise.jdx.dev/bootstrap.html
    title: "Bootstrap"
  - id: mise-dotfiles
    resource: https://mise.jdx.dev/dotfiles.html
    title: "Dotfiles"
---

# Bootstrap 与 Dotfiles

`mise bootstrap` 把 mise 从「项目级环境」扩展到「**整台机器的声明式配置**」：系统包、系统文件、服务、Git 仓库、dotfiles、shell 激活、工具，以及一个收尾的 `bootstrap` 任务 [^mise-bootstrap]。它**永远不会自动套用**——只有你显式运行 `mise bootstrap` 或某部分的 `apply` 子命令（如 `mise bootstrap packages apply`）才会执行。

## 快速开始

```toml
# ~/.config/mise/config.toml（全局配置不需要信任）
[bootstrap.mise_shell_activate]
zsh = true

[tools]
node = "24"

[tasks.bootstrap]
run = "node --version"
```

```sh
mise bootstrap --dry-run   # 预览：列出每部分会改什么，打印但不执行 bootstrap 任务
mise bootstrap             # 应用
mise bootstrap status      # 查看状态
```

加上 `--yes` 可跳过确认提示；mise 改完 shell 启动文件后需要开新 shell。

```mermaid
flowchart LR
    A["settings → accounts → plugins<br/>files(pre-packages)"] --> B["packages<br/>apt sources + 包管理器"]
    B --> C["files → ssh → services → firewall → compose"]
    C --> D["repos → dotfiles → shell activate<br/>macos defaults / launchd / systemd / user"]
    D --> E["tools → dotfiles(requires_tools)<br/>插件包 → settings → 用户服务"]
    E --> F["tasks.bootstrap → final hook"]
```

## 能声明什么

| 配置 | 用途 |
|---|---|
| `[bootstrap.packages]` | 宿主包：apt、dnf、pacman、Homebrew、WinGet 等 |
| `[bootstrap.apt.sources]` / `[bootstrap.plugins]` | apt 仓库/PPA；给包管理器加源的插件 |
| `[bootstrap.users]` / `[bootstrap.groups]` | Linux/macOS 用户与组 |
| `[bootstrap.files]` / `[bootstrap.directories]` | 系统文件与目录（内容、属主、权限） |
| `[bootstrap.ssh]` | authorized_keys 与 `~/.ssh/config` Host 条目 |
| `[bootstrap.secrets]` | 供 files 模板与 dotfiles 模板读的密钥值（来自环境） |
| `[bootstrap.services]` | Linux/macOS/Windows 用户服务，以及既有 Linux 系统服务 |
| `[bootstrap.linux.firewall]` / `[bootstrap.macos.firewall]` | 防火墙策略 |
| `[bootstrap.compose]` | Docker Compose 项目 |
| `[bootstrap.repos]` | Git 仓库（在 dotfiles 之前克隆） |
| `[dotfiles]` / `[dotfile_groups]` | dotfiles：原地跟踪、从源创建、编辑块或行；目录树分组 |
| `[bootstrap.mise_shell_activate]` / `[bootstrap.user]` | shell 启动文件里的激活块；登录 shell |
| `[bootstrap.settings.host]` / `.git` / `.macos` | 主机名与时区、全局 git 配置、macOS 偏好 |
| `[bootstrap.macos.launchd.*]` / `[bootstrap.linux.systemd.units]` | LaunchAgents/Daemons；systemd 用户单元 |
| `[bootstrap.repeat]` | 按主机 `vars` 计数「一项声明、按条目应用多次」（如每台 CI runner 一个 LaunchDaemon） |
| `[tools]` / `[bootstrap.tools]` | mise 管理的工具；以其它账户安装的工具 |
| `[bootstrap.hooks]` | 在运行中命名节点执行命令（`pre-packages`、`post-packages`、`final` 等） |
| `[tasks.bootstrap]` | 上面覆盖不到的收尾任务 |
| `[bootstrap.remote]` | SSH 主机，供 `mise bootstrap remote` 远程执行 |

## 25 步运行顺序（摘要）

官方表格给出 25 个步骤，每步有**部分名**（可用于 `--only` / `--skip`）和可选的 hooks：

1. `settings`（hostname/timezone）→ 2. `accounts` → 3. `plugins` → 4. `files`（`phase = "pre-packages"`）→ 5. `packages`（先 apt sources，再内置包管理器；hooks：`pre-packages`、`post-packages`）→ 6. `files`（其余）→ 7. `ssh` → 8. `services`（除 `requires_tools = true` 的用户服务）→ 9. `firewall` → 10. `compose` → 11. `repos` → 12. `dotfiles` → 13. `mise-shell-activate`（别名 `shell`）→ 14. `macos-defaults` → 15. `macos-launchd-agents` → 16. `macos-launchd-daemons` → 17. `linux-systemd-units` → 18. `user` → 19. `tools`（同 `mise install`，再装 `[bootstrap.tools]`）→ 20. `dotfiles`（`requires_tools = true`）→ 21. 插件包 → 22. `settings`（settings 插件 + git）→ 23. `services`（`requires_tools = true`）→ 24. `task`（`[tasks.bootstrap]`）→ 25. `final-hook`。

- 运行前先解析模板用到的 `[bootstrap.secrets]` 并渲染模板；缺值会在**任何改动之前**中止（但 `requires_tools = true` 的 dotfiles 在第 20 步才渲染，缺值时前面步骤已生效）。
- 步骤 20 与 23 即使在 `--skip tools` 时也会运行。

## 选择运行与重跑语义

```sh
mise bootstrap --only dotfiles,tools --dry-run
mise bootstrap --only dotfiles,tools
mise bootstrap --skip tools,task
```

- `--only` 与 `--skip` 不能混用；`--only services` 不会帮你装提供服务所需的包或单元文件。选部分时要连同依赖一起选。
- 常用开关：`--update`（快进全局配置 checkout、刷新包元数据、更新仓库）、`--upgrade`（在 pin/版本范围内升级包与工具）、`--self-update`（先自更新 mise 再跑）、`--force-dotfiles`、`--prune-dotfiles`、`--skip-dirty`、`--prompt-secrets`、`--prompt-vars`、`--save-env`、`-y/--yes`。
- **声明式部分会比较配置与机器现状，只改差异；hooks 与 `bootstrap` 任务每次都会运行**（所以要写成可重复执行）。一次运行是**序列而不是事务**：后面失败，前面的改动保留——修好再跑一次即可。
- **跳过继承条目**：在下层配置（如 `~/.config/mise/config.local.toml`）给某条目设 `skip = true`，可让这台机器忽略更高层配置声明的该条目（不安装、不创建、不删除；`state = "absent"` 才是删除）。

## 从仓库引导一台机器

```sh
mise bootstrap --from https://github.com/you/workstation.git   # 独立的 setup 项目
mise bootstrap --adopt you/mise-config                         # 克隆为全局配置（~/.config/mise 的 git checkout）
mise bootstrap --adopt you/setup                               # 来自 mise dot origin set 的 setup 仓库
```

## Dotfiles 与历史回滚

- `[dotfiles]` 支持三种模式：**track**（原地跟踪已有文件）、从源创建/模板化、按块或行编辑（如往 `.zshrc` 写激活块）。
- 只要至少有一个文件被跟踪、或历史已存在，每次**产生变更**的运行都会在变更前后记录检查点，可用 `mise dot undo` 撤销该次运行对跟踪文件的写入；`history.enabled = false` 可关闭记录。
- `mise dot add` / `mise dot edit` / `mise dot apply` 等子命令管理 dotfiles；`[dotfile_groups]` 把目录树分组，按机器选择应用哪些组。

## 什么时候用它 / 不用它

| 适合 | 不适合 |
|---|---|
| 个人/团队工作站的**可复现初始化**（新机器一条命令到位） | 需要事务性、强一致回滚的配置管理（那是 Ansible/NixOS 的领域） |
| CI runner、开发容器镜像的统一预配 | 大规模集群编排（可以配合 `bootstrap.remote` 做少量 SSH 目标） |
| 把「项目级 mise 配置」与「机器级 mise 配置」放在同一套心智模型里 | 不想让 mise 修改系统文件/服务的场景（只取 `[tools]` 即可） |

## 相关概念

- [配置系统](05-configuration.md)
- [安全与信任模型](09-security-and-trust.md)
- [AI Coding Agent 与 MCP](12-ai-agents-and-mcp.md)

[^mise-bootstrap]: Bootstrap，<https://mise.jdx.dev/bootstrap.html>；Dotfiles，<https://mise.jdx.dev/dotfiles.html>。