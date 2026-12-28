---
type: Reference
title: 事实台账与核验边界
description: mise 知识包中关键事实的编号台账（F-001 起）、来源页与核验状态，以及未实机验证项、时效与平台差异说明
tags: [mise, references, facts, verification, provenance]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 事实台账与核验边界

## 核验方式与边界

- **已核验（官方事实 F-001~F-062）**：mise 本体的事实来自 mise 官方文档站 `mise.jdx.dev` 与 GitHub 仓库 `jdx/mise` README（采集于 2026-12-28），多页面交叉核对；版本号/命令/设置名以官方页面原文为准。
- **源码静态复核（2026-12-28）**：以 `jdx/mise` 上游快照 `c65d662`（2026-12-27，Cargo 版本 `2026.12.20`）为对象，抽样核对 31 条机制类事实：27 条一致、3 条细化（F-013、F-044、F-046，已回写本表）、1 条台账摘要修正（F-052）；未发现被推翻的事实。逐条证据位置与未覆盖主题清单见 [源码核验记录](source-verification.md)。
- **第三方对比事实（F-063~F-072）**：仅用于 [13 生态对比](../concepts/13-ecosystem-and-comparison.md) 的竞品对比，来自第三方评测/目录页 S-25~S-32（采集于 2026-12-28，见 [信源索引](index.md)）；**非官方口径**，各项目能力变化快，引用前请回查其官方文档。
- **未实机验证**：制作环境（Windows）**既未安装 mise 也无 Rust 工具链**，未编译、未运行任何 mise 命令；所有命令示例与输出（如 `[build] sources up-to-date, skipping`）摘自官方文档示例，实际输出可能随版本略有差异。源码静态复核只回答「代码与文档是否支持该说法」，不代表运行结果。
- **动态事实**：GitHub 数字、registry 工具数量、版本号为 2026-12-28 快照；mise 采用日历版本、发布频繁，细节以最新官方文档为准。
- **实验性特性**：文档标注 `(experimental)` 的特性（`upgrade --pr`、任务矩阵、远端执行/缓存、内置 shell、`nix:`/`spinel:` 后端、`ci` 等）接口可能变化，文中均已标注。

## 事实台账

| 编号 | 事实 | 来源页 | 见 |
|---|---|---|---|
| F-001 | mise 读作 "meez"，是 mise-en-place（备料到位）的缩写 | GitHub README | [00](../concepts/00-introduction.md) |
| F-002 | 定位："dev tools, env vars, and tasks in one CLI"；三块能力互相独立 | GitHub README / 首页 | [00](../concepts/00-introduction.md) |
| F-003 | 原名 rtx，从 v2024.1.0（2024-01）起更名 mise | GitHub Releases | [00](../concepts/00-introduction.md) |
| F-004 | 作者 Jeff Dickey（jdx）；MIT 协议；Rust 实现 | GitHub 仓库 | [00](../concepts/00-introduction.md) |
| F-005 | 截至 2026-12-28：约 37.5k stars、1.6k forks、约 11,919 次提交 | GitHub 仓库 | [00](../concepts/00-introduction.md) |
| F-006 | registry 覆盖 1,000+ 工具；`mise backends ls` 列出支持的后端 | 首页 / Backends | [03](../concepts/03-backends.md) |
| F-007 | 安装：`curl -fsSL https://mise.run \| sh`；Windows：`irm https://mise.run/powershell \| iex`、`winget install jdx.mise` | GitHub README / Installing | [00](../concepts/00-introduction.md) |
| F-008 | 快速上手六步：`mise exec` 试用 → `mise use` → `mise set` → `mise tasks add` → `mise run` → shell 激活 | Getting started / README | [01](../concepts/01-quickstart.md) |
| F-009 | `mise exec node@24 -- node --version` 可不改 shell 试用指定版本 | Getting started | [01](../concepts/01-quickstart.md) |
| F-010 | 工具解析四步：读配置 → registry 映射后端 → 版本解析 → 注入 PATH；`mise exec`/`mise run` 自动装缺失工具 | Dev tools | [02](../concepts/02-dev-tools.md) |
| F-011 | 版本请求语法含 `latest`、前缀 `24`、`lts`、`prefix:`、`sub:`、`path:`、`ref:`/`rev:`/`tag:`/`branch:` | Version requests | [02](../concepts/02-dev-tools.md) |
| F-012 | `[tools]` 按工具名整体替换；`[env]`/`[vars]`/`[settings]` 按变量/键合并 | mise.toml reference | [05](../concepts/05-configuration.md) |
| F-013 | 已安装版本默认位于 `installs/<tool>/<version>/`；Windows 默认把安装存储放在短路径 `%LOCALAPPDATA%\mise\i\`（为 260 字符限制留余量）；另有实验性 identity install layout（真实目录 `installs/<label>-<hash>/`，`installs/<tool>/<version>` 变为链接） | Directories / install-layout | [02](../concepts/02-dev-tools.md) |
| F-014 | 四类目录可用 `MISE_CONFIG_DIR`/`MISE_CACHE_DIR`/`MISE_STATE_DIR`/`MISE_DATA_DIR` 覆盖；须在启动 mise 的环境设置，勿写进 `[env]` | Directories | [02](../concepts/02-dev-tools.md) |
| F-015 | 自动更新 `auto_update` 只能写在全局配置的工具条目；CI/离线/`locked = true` 时不更新 | Dev tools | [02](../concepts/02-dev-tools.md) |
| F-016 | `minimum_release_age` 默认 24h，对新发布生效窗口常为 24–48h | Security | [09](../concepts/09-security-and-trust.md) |
| F-017 | `mise unuse` 移除请求并删不再使用的版本；`mise uninstall` 不改配置只删版本；`mise prune` 清理未被跟踪配置需要的版本 | CLI 参考 | [02](../concepts/02-dev-tools.md) |
| F-018 | `ubi:` 后端已移除，用 `github:` / `gitlab:` / `http:` 替代 | Backends | [03](../concepts/03-backends.md) |
| F-019 | 后端优先级：packslip > aqua > github/gitlab/forgejo > http/s3 > conda > 语言包后端 > 插件（vfox/asdf） | Backends | [03](../concepts/03-backends.md) |
| F-020 | 短名后端解析顺序：`MISE_BACKENDS_<TOOL>` > `[tool_alias]` > `[plugins]` > `mise.lock` > 已装插件 > registry 列表 | Backends | [03](../concepts/03-backends.md) |
| F-021 | `disable_backends` 禁用后端；`enable_backends` 白名单；空列表=全部允许 | Backends | [03](../concepts/03-backends.md) |
| F-022 | asdf 后端需要 Bash/Unix，Windows 不可用；asdf 与 mise 不应共用 data 目录 | Backends / asdf | [03](../concepts/03-backends.md) |
| F-023 | 可用 `mise use --path .tool-versions --pin node@24` 让 asdf 同事继续用 `.tool-versions` | asdf 迁移 | [03](../concepts/03-backends.md) |
| F-024 | `_.file` 支持 `.json/.yaml/.toml` 与 dotenv；文件不存在会静默跳过；支持 glob 与 `find_up` | Environments | [04](../concepts/04-environments.md) |
| F-025 | `_.python.venv` 总是最后求值；`tools = true` 的指令延后到工具加载后求值 | Environments | [04](../concepts/04-environments.md) |
| F-026 | `[env]` 里写 `PATH` 会被 exec/env/激活忽略，必须用 `_.path` | Environments | [04](../concepts/04-environments.md) |
| F-027 | 优先级：`mise.local.toml` > `mise.toml`；环境文件 `mise.<env>.local.toml` > `mise.local.toml` > `mise.<env>.toml` > `mise.toml`；项目 > 父目录 > 全局 | Environments | [04](../concepts/04-environments.md) |
| F-028 | 配置加载：系统 `/etc/mise` → 全局 `~/.config/mise` → 根到当前目录逐级 → 全局覆盖 `config.override.toml`（压过一切） | mise.toml reference | [05](../concepts/05-configuration.md) |
| F-029 | `[settings]` 在未信任的项目配置中被忽略 | Security / config | [05](../concepts/05-configuration.md) |
| F-030 | `.miserc.toml` 永远不需要信任；项目级只能追加环境，不能删改全局/系统环境 | mise.toml reference | [05](../concepts/05-configuration.md) |
| F-031 | conf.d 加载顺序：单文件片段（字母序）→ 文件夹片段（字母序）→ 目录自己的 config.toml | mise.toml reference | [05](../concepts/05-configuration.md) |
| F-032 | 任务：`depends` 可并行、顺序不保证；run steps 串行；`depends_post` 在主任务之后 | Task architecture | [06](../concepts/06-tasks.md) |
| F-033 | 任务 `tools`/`env` 自动注入；`mise run` 无需激活 shell；缺失工具默认先安装（`task.run_auto_install` 可关） | Tasks | [06](../concepts/06-tasks.md) |
| F-034 | 任务参数用 usage spec，支持校验、`--help` 与补全 | Task arguments | [06](../concepts/06-tasks.md) |
| F-035 | 新鲜度检查（稳定）：sources/outputs 全满足才跳过；配置文件自动加入 sources；`outputs = []` 永不跳过；`--force` 强制 | Task caching | [07](../concepts/07-task-advanced.md) |
| F-036 | 产物缓存（实验，`experimental = true`）：`cache = { enabled = true }` 需显式 outputs 或 `[]`；带 secrets 的任务永不缓存 | Task caching | [07](../concepts/07-task-advanced.md) |
| F-037 | monorepo：`monorepo_root = true`、`[monorepo] config_roots`（仅相对路径或单层 glob）；`//path:task`、`:task`、`//...:test` | Monorepo | [07](../concepts/07-task-advanced.md) |
| F-038 | monorepo 锁文件：`[monorepo] lockfile = true` 提到根；2026.12.0 起未设置会告警，2027.6.0 起默认根锁文件 | mise.lock | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-039 | 激活（`mise activate`）在提示符前用 `hook-env` 刷新 PATH/[env]；shims 每次调用按调用目录解析 | Shims / Shell setup | [08](../concepts/08-activation-and-shims.md) |
| F-040 | shim 只给被调用工具及其子进程注入 `[env]`；未信任配置时 shim 默认失败，`shims.untrusted_config = "skip"` 改为跳过 | Shims | [08](../concepts/08-activation-and-shims.md) |
| F-041 | 配置信任默认开启；只含 `min_version`/纯版本 `[tools]`/无 secrets 的 `[tasks]` 的配置免信任；含模板、工具选项、`[env]`、hooks、settings 等需信任 | Security | [09](../concepts/09-security-and-trust.md) |
| F-042 | 终端里手敲普通 mise 命令会隐式信任目录并打印提示；激活 shell 跳过并警告、从不询问 | Security / 信任 | [09](../concepts/09-security-and-trust.md) |
| F-043 | `mise run`、`mise <task>`、`mise install`、`mise exec`、`mise watch`、`daemons start/restart/register` 会隐式信任项目配置 | Security | [09](../concepts/09-security-and-trust.md) |
| F-044 | 安全模式经 `MISE_SAFE=1` 或全局级 `[settings] safe = true` 开启：报错拒绝任务、模板 `exec()`/`read_file()`/`get_env()`、插件安装、asdf 插件脚本、secrets、daemons 等；跳过 hooks；忽略项目级 `[env]`/`[shell_alias]`/`[settings]`/`[deps]`/`[skills]`/`[bootstrap]`/`[dotfiles]` 等；HTTP 版本解析与 `mise.lock` 更新仍可用 | Security / `safe` 设置 | [09](../concepts/09-security-and-trust.md) |
| F-045 | 默认信任绑定路径而非内容；`paranoid = ["config"]` 要求内容变化后重新批准（`.miserc.toml` 除外） | Security | [09](../concepts/09-security-and-trust.md) |
| F-046 | 沙箱默认关闭（`sandbox.deny_*` 默认 `false`）；Linux（Landlock + seccomp）与 macOS（Seatbelt）才强制实施，Windows 仅过滤环境变量并告警后照常运行（文件/网络限制不生效）；只约束通过 mise 运行的任务/命令，不沙箱 mise 自身 | Security / sandboxing | [09](../concepts/09-security-and-trust.md) |
| F-047 | `mise lock` 写 `mise.lock`（版本+URL+校验和）；`mise install --locked` 严格安装；锁文件只锁当前 config root | mise.lock | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-048 | 锁定安装 ≠ 离线安装；`mise.lock` 只管工具不管应用依赖 | mise.lock | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-049 | `lockfile` 设置三态：`true` 自动创建并维护；未设置只维护已有；`false` 关闭（与 `locked = true` 冲突） | mise.lock | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-050 | `mise lock --bump` 不改 `mise.toml`；精确 pin 保持不变；`--json` 输出变化对象 | mise.lock | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-051 | `mise upgrade --bump --pr [--deps]`（实验）可替代 Renovate/Dependabot 的部分角色 | mise.lock / upgrade-prs | [10](../concepts/10-lockfile-and-upgrade.md) |
| F-052 | `mise bootstrap` 25 步运行顺序：`settings` → `accounts` → `plugins` → `files`(pre-packages) → `packages` → `files` → `ssh` → `services` → `firewall` → `compose` → `repos` → `dotfiles` → `mise-shell-activate` → macOS defaults/launchd(14–16) → `linux-systemd-units` → `user` → `tools` → `dotfiles`(requires_tools) → `packages`(插件) → `settings` → `services`(requires_tools) → `task` → `final-hook` | Bootstrap | [11](../concepts/11-bootstrap-and-dotfiles.md) |
| F-053 | bootstrap 声明式部分只改差异；hooks 与 `bootstrap` 任务每次都运行；一次运行非事务 | Bootstrap | [11](../concepts/11-bootstrap-and-dotfiles.md) |
| F-054 | `--only` 与 `--skip` 不能混用；`--only dotfiles,tools` 等按部分名选 | Bootstrap | [11](../concepts/11-bootstrap-and-dotfiles.md) |
| F-055 | dotfiles 历史检查点支持 `mise dot undo` 撤销上次变更 | Dotfiles | [11](../concepts/11-bootstrap-and-dotfiles.md) |
| F-056 | Claude Code：`SessionStart` hook 向 `$CLAUDE_ENV_FILE` 写入 `eval "$(mise hook-env -s bash)"`，每条 Bash 命令前刷新 | Coding agents | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-057 | `mise status --json` 从不打印环境变量值；未信任配置只列出不加载不询问 | Agents / status | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-058 | 内置 Skill：`mise skills sync --global`；`--agents-md` 写入 AGENTS.md/CLAUDE.md 提示；文档有 `.md` 镜像与 `llms.txt` | Coding agents | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-059 | `mise mcp`：resources `mise://tools`/`tasks`/`env`/`config`；tools `list_commands`/`run_task`/`install_tool`；stdio 不监听端口 | MCP | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-060 | MCP 不会替用户信任项目；未信任时拒绝；`MISE_SAFE=1` 可安全列资源但 `run_task` 失败；`mise://env` 可能含 secret | MCP | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-061 | 沙箱预配链：`mise install --locked --include-lazy && mise doctor --json && mise doctor project --json`（monorepo 加 `--monorepo`） | Coding agents | [12](../concepts/12-ai-agents-and-mcp.md) |
| F-062 | 文档示例版本为 `mise 2026.12.9`；日历版本发布频繁 | 文档站 CLI 示例 | 全篇 |
| F-063 | proto（moonrepo，Rust，MIT）：多语言版本管理器，`.prototools` 配置，WASM 插件，800+ 工具 | 第三方 S-28/S-29 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-064 | proto 可从 `package.json`/`.nvmrc`/`go.mod` 等原生生态文件推断版本；moon 内部用 proto 管理工具链 | 第三方 S-29 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-065 | vfox：Go 实现、Lua 插件、强 Windows 支持、shim-less shell hook 注入 | 第三方 S-25 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-066 | hermit（Cash App，Go，Apache-2.0）：`hermit init` 生成 `bin/` 与 `activate-hermit`，HCL 清单，面向 Linux/macOS | 第三方 S-30 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-067 | devbox / devenv / flox 均为基于 Nix 的开发环境管理器（配置即代码、可复现、部分支持容器/服务） | 第三方 S-26/S-27 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-068 | pkgx（原 tea，Max Howell）：单二进制「运行任意工具」，`pkgx node@20 app.js` 免全局安装；Windows 原生支持为实验性/受限 | 第三方 S-31 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-069 | aqua（Go）：声明式管理预编译 CLI/基础设施工具，与 GitHub Actions 集成强 | 第三方 S-25 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-070 | asdf：`.tool-versions` + 社区 500+ 插件；shim 引入每次调用解析开销；无原生 Windows | 第三方 S-25/S-32 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-071 | 第三方评测将 mise 定位为跨平台运行时/开发环境管理（Linux/macOS/Windows，配置即代码） | 第三方 S-26 | [13](../concepts/13-ecosystem-and-comparison.md) |
| F-072 | 第三方对比指出 direnv 常与 asdf 搭配，mise 的 `[env]` 可覆盖 direnv 的多数场景 | 第三方 S-27/S-32 | [13](../concepts/13-ecosystem-and-comparison.md) |

## 本包新增的解读性内容（非官方原话）

- [14 洞察与可迁移模式](../concepts/14-insights-and-patterns.md) 的 I-01~I-05 与 P-1~P-5 为作者基于官方事实的抽象，文中已标明「作者解读」。
- [13 生态对比](../concepts/13-ecosystem-and-comparison.md) 中的竞品事实（proto/vfox/hermit/devbox/devenv/flox/pkgx/aqua/asdf）来自第三方评测/目录页 S-25~S-32，已登记为 F-063~F-072，**非 mise 官方对比文档原文**（官方只提供 asdf 对比页）；「单能力相邻工具」「选型速查」为作者归纳。

## 相关文档

- [信源索引](index.md)
- [源码核验记录（上游快照 c65d662）](source-verification.md)
- [官方文档地图](official-docs-map.md)
- [CLI 命令速查表](cli-cheatsheet.md)