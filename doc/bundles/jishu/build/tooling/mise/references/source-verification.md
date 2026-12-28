---
type: Reference
title: 源码核验记录（上游快照 c65d662）
description: 基于 jdx/mise 上游快照 c65d662（2026-12-27）的静态源码核对——抽样复核 31 条台账事实的判定与证据位置，列出需细化的口径，以及快照中已文档化但本包尚未覆盖的主题
tags: [mise, references, verification, source-audit]
generated: { by: "agent:doubao-main", at: "2026-12-28T11:20:00+08:00" }
verified: { by: "process:source-static-review", at: "2026-12-28T11:20:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-repo-snapshot
    resource: https://github.com/jdx/mise/tree/c65d662d22f2cca0a6d08d3b4457ccaa196d68d1
    title: "jdx/mise 上游快照 c65d662（2026-12-27，Cargo 版本 2026.12.20）"
  - id: mise-docs
    resource: https://mise.jdx.dev/
    title: "mise 官方文档（与快照 docs/ 同源）"
---

# 源码核验记录（上游快照 c65d662）

> 用上游源码快照对 [事实台账](facts-and-verification.md) 做**静态抽样复核**：一条一条回到代码、`settings.toml` 默认值与同快照 `docs/` 页面找依据。结论是「代码和文档是否支持这个说法」，**不是**实机运行结果。

## 核验对象与方法

- **对象**：上游仓库 `jdx/mise` 快照 `c65d662d22f2cca0a6d08d3b4457ccaa196d68d1`（`main`，提交时间 2026-12-27，`Cargo.toml` 版本 `2026.12.20`）。快照含完整 Rust 源码（`src/`、`crates/`）、`settings.toml`（设置项定义、默认值与说明）与 `docs/`（`mise.jdx.dev` 的 VitePress 源文件）。
- **方法**：只读静态核对——把台账里的机制性描述对照到快照中的常量、函数、文档注释与 `docs/` 页面，逐条记下「仓库相对路径:行」。
- **边界**：**没有编译、没有运行**（制作环境既无 Rust 工具链也无 mise 二进制）。命令输出文案、实际时序等运行期表现仍以官方文档示例为准；本页只做源码层复核。
- **抽样**：从 F-001~F-072 中取 **31 条**可静态核对的机制类事实。GitHub 数字类（F-005）、registry 数量类（F-006）与第三方对比事实（F-063~F-072）不在本次范围。

| 判定 | 条数 | 含义 |
|---|---:|---|
| 一致 | 27 | 源码或快照内文档与台账描述一致 |
| 细化 | 3 | 主结论成立，口径需补充（F-013、F-044、F-046） |
| 修正 | 1 | 台账摘要与快照不符，已改（F-052） |
| 推翻 | 0 | — |

## 逐条核验结果

| 编号 | 判定 | 证据（上游快照内相对路径:行） | 说明 |
|---|---|---|---|
| F-012 | 一致 | `docs/configuration.md:120-127` | 合并表中的 `[tools]` 按工具整体替换（含选项），`[env]`/`[vars]`/`[settings]` 按变量/键合并 |
| F-013 | 细化 | `crates/mise-util/src/env.rs:275-292`；`docs/directories.md:106-124`；`docs/dev-tools/install-layout.md:1-44` | 默认布局仍是 `installs/<tool>/<version>`；另有**实验性 identity install layout**（需 `install_layout = "identity"` 或 `experimental = true`），真实目录为 `installs/<label>-<hash>/`，`installs/<tool>/<version>` 变成链接；Windows 默认安装存储为 `%LOCALAPPDATA%\mise\i`（比 `installs` 短 7 个字符，为 `MAX_PATH` 留余量） |
| F-014 | 一致 | `crates/mise-util/src/env.rs:216-231`、`:266-270` | `MISE_CONFIG_DIR`/`MISE_DATA_DIR`/`MISE_CACHE_DIR`/`MISE_STATE_DIR` 直接决定目录；系统配置默认 `/etc/mise` |
| F-016 | 一致 | `settings.toml:2534-2552` | `minimum_release_age` 的 `default_docs = "24h"`，默认对所有后端（除 excludes 列表）生效；未知发布日期的安装会告警 |
| F-018 | 一致 | `src/backend/mod.rs:48-103` | 后端模块清单里已无 `ubi`（只剩 `asset_matcher.rs`/`enablement.rs` 里的历史字符串） |
| F-024 | 一致 | `docs/environments/index.md:268-271`；`crates/mise-config/src/env.rs:165-188`、`:200-204` | `_.file` 按扩展名读 `.json`/`.yaml`/`.toml`，`find_up`/`required` 等选项在 `EnvDirectiveOptions` 中定义，`File` 指令独立枚举变体 |
| F-025 | 一致 | `crates/mise-config/src/env.rs:647-653`、`:165-168` | 注释明言 `python.venv` 无论写在哪个位置都最后应用（tools 阶段指令）；`tools = true` 是 `EnvDirectiveOptions` 的默认 `false` 字段 |
| F-027 | 一致 | `src/config/filenames.rs:444-448` | 注释给出同目录优先级：`mise.toml` < `mise.{env}.toml` < `mise.local.toml` < `mise.{env}.local.toml`，全局配置目录同序 |
| F-028 | 一致 | `crates/mise-util/src/env.rs:266-270`；`docs/configuration.md:52-58` | 系统配置默认 `/etc/mise`（`MISE_SYSTEM_CONFIG_DIR` / 旧名 `MISE_SYSTEM_DIR` 可覆盖），加载顺序与覆盖文件 `config.override.toml` 与台账一致 |
| F-030 | 一致 | `src/config/filenames.rs:179`、`:281-285` | 注释明言 `.miserc.toml` 在「任何信任判定之前」生效，且不参与信任判定 |
| F-032 | 一致 | `docs/tasks/architecture.md:15-20`、`:40`、`:45-57`、`:76-79` | `depends` 并行、列表顺序无关；`depends_post` 在主任务之后且主任务失败也运行；run steps 串行、`{ tasks = [...] }` 步内并行 |
| F-033 | 一致 | `settings.toml:5156-5161` | `task.run_auto_install` 默认 `true`（`auto_install = false` 时无效） |
| F-035 | 一致 | `src/task/task_executor.rs:669`；`docs/tasks/caching.md:48-81` | 输出文案 `sources up-to-date, skipping` 在源码中存在；配置自动加入 sources、`outputs = []` 永不跳过均在文档中 |
| F-036 | 一致 | `src/task/task_executor.rs:580` | 注释：接收 secrets 的任务永不作为产物缓存 |
| F-038 | 一致 | `src/config/monorepo.rs:855-857` | 常量 `MONOREPO_LOCKFILE_WARN_AT = "2026.12.0"`、`MONOREPO_LOCKFILE_DEFAULT_AT = "2027.6.0"` |
| F-040 | 一致 | `settings.toml:4125-4152` | `shims.untrusted_config` 默认 `"error"`，可选 `"skip"`（告警、略过未信任文件、用其余配置继续），`global_only = true` |
| F-041 | 一致 | `src/config/config_file/mise_toml/load.rs:397-485` | 免信任判定只接受 `min_version`、无 `secrets` 的 `[tasks]`、纯版本字符串/数组的 `[tools]`（排除内联选项键、`path:`、可指未发布提交的版本、自建 forge 的 `spm:` 键）；含模板语法、被用户忽略的配置一律不豁免 |
| F-043 | 一致 | `docs/cli/trust.md:24-26`；`src/config/config_file/typed_consent.rs:436`；`src/daemons/glue_tests.rs:262` | `mise run` / 任务简写 / `install` / `exec` / `watch` / `daemons start|restart|register` 隐式信任其活动配置；提示文案 `trusted … because you ran a mise command there` 在源码中 |
| F-044 | 细化 | `settings.toml:3891-3919`；`src/config/settings.rs:1351-1362` | 安全模式既可用 `MISE_SAFE=1`，也可用全局/系统级 `[settings] safe = true`（两者等价、`global_only`）；拒绝与忽略的范围比台账原文更长，见下节「安全模式」 |
| F-045 | 一致 | `crates/mise-settings/src/paranoid.rs:13-26`；`src/config/config_file/mod.rs:1087` | `paranoid` 有 4 个独立分类 `config`/`env_files`/`plugins`/`provenance`；`paranoid.config` 时不按「目录已信任」放行 |
| F-046 | 细化 | `settings.toml:3921-3975`；`docs/sandboxing.md:19-31` | 默认关闭成立（`sandbox.deny_*` 默认 `false`）；Linux（Landlock + seccomp）与 macOS（Seatbelt）才真正强制；**Windows 只过滤环境变量并告警，文件与网络限制不生效** |
| F-047 | 一致 | `docs/dev-tools/mise-lock.md:8`、`:17`、`:65` | 锁文件记录版本、下载 URL 与后端能提供的校验和；`mise lock` 锁的是当前 config root 的工具 |
| F-048 | 一致 | `docs/dev-tools/mise-lock.md:36` | 「A locked install is not an offline install」——锁定安装不等于离线安装 |
| F-049 | 一致 | `settings.toml:2401-2424` | `lockfile` 三态：`true` 创建并维护；未设置只读写已存在的；`false` 忽略且与 `locked = true` 冲突 |
| F-052 | 修正 | `docs/bootstrap.md:125-167` | 25 步完整顺序见下节；台账原来的压缩摘要「packages → files → repos …」把前 6 步的次序写错了 |
| F-054 | 一致 | `src/cli/bootstrap.rs:283-294`、`:327-332` | `--only` 与 `--skip` 互为 `conflicts`，文档注释也写明不能混用 |
| F-055 | 一致 | `docs/dotfiles/history.md:338-346` | `mise dot undo` 恢复上次变更并产生新检查点，历史保留 |
| F-057 | 一致 | `src/cli/status.rs:27-45` | 注释：`mise status` 只列出环境变量的**名字**与来源文件，值由 `mise env` 打印；`--json` 是同一摘要的 JSON 形式 |
| F-058 | 一致 | `src/cli/skills/sync.rs:35-101`；`src/cli/skills/agents_md.rs:1-30` | `mise skills sync --global` 与 `--agents-md` 均存在；`--agents-md` 向 `AGENTS.md`（仅有 `CLAUDE.md` 时用它，否则新建 `AGENTS.md`）追加提示行 |
| F-059 | 一致 | `src/cli/mcp.rs:34-49`、`:420-423` | resources `mise://tools`（`?include_inactive=true`）/`tasks`/`env`/`config`；tools `list_commands`/`run_task`/`install_tool`；stdio 传输 |
| F-060 | 一致 | `src/cli/mcp.rs:40-49` | 注释明言 env 资源含真实值（含 secrets）；`run_task` 与 `install_tool` 拒绝未信任项目 |

> 未纳入本次抽样的事实：F-001~F-011（定位、安装、版本请求语法等多为文案与产品事实）、F-015、F-017、F-019~F-023、F-026、F-029、F-031、F-034、F-037、F-039、F-042、F-050、F-051、F-053、F-056、F-061、F-062、F-005/F-006 及 F-063~F-072（第三方）。

## 三处口径细化（已回写正文与台账）

### 安全模式（F-044）：不止一条「拒绝任务」的开关

`settings.toml:3899-3912` 给出完整清单，「安全模式」同时是全局级设置 `safe`（`settings.toml:3891-3919`，`global_only = true`，环境变量 `MISE_SAFE`）：

- **报错拒绝**：模板 `exec()`、`read_file()`、`get_env()`；任务；`postinstall`、`install_env`、spm `install_command` 三个工具选项；asdf 插件脚本；S3 请求；插件安装；mise secrets；`mise daemons`。
- **跳过**：hooks（等同 `--no-hooks`）。
- **忽略**：项目级 `[env]`、`[shell_alias]`、`[settings]`（只保留会**延长**等待的 `minimum_release_age`）、缩短等待的工具选项、`[deps]`、lazy 工具、`path:` 版本、读不安全的 include、`[skills]`、`[bootstrap]`、`[dotfiles]`。
- **隔离**：项目模板看到空 `env`；项目 `api_url`/下载 URL 指向的主机拿不到 forge token 与 netrc 凭据；项目的 `[tool_alias]` 不能改写全局配置已声明的工具后端。
- **仍可用**：全局与系统配置照常生效；核心工具、`aqua:`、`github:`、`pypi:`、`npm:` 等走 HTTP API 的版本解析与 `mise.lock` 更新照常工作。

源码侧还有配套记录：`src/config/trust.rs:101-163` 记录「项目配置声明过的工具」并在安全模式下去掉其凭据。概念 [09 安全与信任](../concepts/09-security-and-trust.md) 的安全模式一节已据此扩写。

### 沙箱（F-046）：Windows 是「半支持」

- 默认关闭：`sandbox.deny_all`、`deny_env`、`deny_net`、`deny_read`、`deny_write` 均默认 `false`（`settings.toml:3921-3975`）。
- 平台差异（`docs/sandboxing.md:19-31`）：Linux 用 Landlock + seccomp（写限制需 6.2、Unix socket 限制需 7.1）；macOS 用 Seatbelt（`sandbox-exec`）；**Windows 上 mise 只过滤环境变量，并告警「文件、网络等限制不生效」，然后照常运行命令**。
- `--allow-net=<host>` 在 Linux/macOS 直接报错不支持，在 Windows 告警后不带网络限制运行。

因此「沙箱仅 Linux / macOS」应读作「**强制力只在 Linux/macOS**」，而不是「Windows 上不存在沙箱参数」。

### 安装目录（F-013）：默认布局不变，新增可选的 identity 布局

- 默认仍为 `installs/<tool>/<version>`，Windows 默认把**安装存储**放到 `%LOCALAPPDATA%\mise\i`（`crates/mise-util/src/env.rs:275-292`）。
- 可选的实验性 identity install layout（`docs/dev-tools/install-layout.md`）把真实目录命名为 `installs/<label>-<hash>/`（由后端、版本、平台与安装选项算出），原有 `installs/<tool>/<version>` 保留为指向它的链接；需 `install_layout = "identity"`（或 `experimental = true`，Windows 上后者即可）开启。
- `MISE_INSTALL_STORE_DIR` 可以改安装存储位置，但指向 `installs/` 内部的值会被忽略（`crates/mise-util/src/env.rs:280-292`）。

## 25 步 bootstrap 的准确顺序（F-052 修正）

`docs/bootstrap.md:141-167` 的表格（部分名可直接用于 `--only` / `--skip`）：

1. `settings`（hostname/timezone）→ 2. `accounts` → 3. `plugins` → 4. `files`（`phase = "pre-packages"`）→ 5. `packages`（apt sources + 内置包管理器；hooks `pre-packages`/`post-packages`）→ 6. `files`（其余）→ 7. `ssh` → 8. `services`（不含 `requires_tools = true`）→ 9. `firewall` → 10. `compose` → 11. `repos`（hooks `pre-repos`/`post-repos`）→ 12. `dotfiles`（hooks `pre-dotfiles`/`post-dotfiles`）→ 13. `mise-shell-activate`（别名 `shell`）→ 14. `macos-defaults` → 15. `macos-launchd-agents` → 16. `macos-launchd-daemons` → 17. `linux-systemd-units` → 18. `user` → 19. `tools` → 20. `dotfiles`（`requires_tools = true`）→ 21. `packages`（插件提供）→ 22. `settings`（settings 插件 + git）→ 23. `services`（`requires_tools = true`）→ 24. `task` → 25. `final-hook`。

## 源码快照已文档化、本包尚未覆盖的主题（候选补写）

快照的 `docs/` 目录比 [官方文档地图](official-docs-map.md) 列出的主条目更多（`dev-tools/` 25 页、`tasks/` 25 页、`bootstrap/` 27 页、`dotfiles/` 11 页、`learn/` 15 页等）。以下主题在快照内有正式文档页或设置项，但本包正文尚未展开：

| 主题 | 快照内位置 | 一句话 | 与本包的关系 |
|---|---|---|---|
| 项目依赖 `[deps]` / `mise deps`（实验） | `docs/dev-tools/deps.md:1-12` | 当 lockfile 变化或产物缺失时运行包管理器安装（`node_modules`、venv 等） | 补上「锁文件不管应用依赖」（F-048）之后的另一半故事 |
| OCI 镜像（实验） | `docs/dev-tools/mise-oci.md:1-12` | `mise oci build/run/push` 按每个工具一层构建并运行/推送容器镜像 | 与 [CI 与 Docker 示例](../examples/ci-and-docker.md) 直接相关 |
| 语言服务器 | `docs/lsp.md:1-12` | `mise lsp` 为配置文件提供诊断、补全、悬停、格式化与任务跳转 | 补 [08 激活与 Shell](../concepts/08-activation-and-shims.md) 的编辑器侧 |
| `lockfile_mode` 设置 | `settings.toml:2475` | 锁文件写入模式：`generate`（按当前请求重建，默认）或 `merge`（逐条合并） | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) 未提 |
| identity install layout（实验） | `docs/dev-tools/install-layout.md:1-44` | 见上节「安装目录」 | [02 Dev Tools](../concepts/02-dev-tools.md) |
| tool stubs | `docs/dev-tools/tool-stubs.md:1-12` | 提交一个可执行占位文件，首次运行时由 mise 安装并执行对应工具 | [02 Dev Tools](../concepts/02-dev-tools.md) / [08](../concepts/08-activation-and-shims.md) |
| 更新分组与发布年龄 | `docs/dev-tools/update-groups.md:1-10` | 控制哪些更新进同一个 PR、等待多久 | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) 的升级 PR 实验特性 |
| 校验已安装工具 | `docs/dev-tools/verify-tools.md:1-12` | 校验恢复的缓存与已安装工具是否匹配锁文件产物 | [10 锁文件](../concepts/10-lockfile-and-upgrade.md) |
| 在另一 Git 提交上跑任务 | `docs/tasks/revisions.md:1-12` | `mise run --at REV` 不改工作区跑指定提交的任务 | [07 任务进阶](../concepts/07-task-advanced.md) |
| 任务资源锁 | `docs/tasks/resource-locks.md:1-12` | `lock` 字段让共享数据库/端口的任务限流并发 | [07 任务进阶](../concepts/07-task-advanced.md) |
| OpenTelemetry（实验） | `docs/tasks/opentelemetry.md:1-12` | `mise run` 导出 OTLP trace 与任务日志 | [07 任务进阶](../concepts/07-task-advanced.md) / [12](../concepts/12-ai-agents-and-mcp.md) |

> 这些主题在快照内均标注为正式文档页或 experimental 设置；本包正文是否补写由后续迭代决定，本轮只登记线索，不改写既有概念。

## 局限与后续

- 本页为**静态**核验：不证明运行时输出文案、错误码、并发时序与源码一致；要实机验证需要先有 Rust 工具链或 mise 二进制。
- 源码快照会过期：`c65d662` 之后上游提交与日历版本会继续变化，复核时请以最新 `main` 的 `settings.toml`、`docs/` 与对应源码行为准。
- 本次核验未改动 [事实台账](facts-and-verification.md) 的编号；F-013、F-044、F-046、F-052 的描述已按上表细化/修正。

## 相关文档

- [事实台账与核验边界](facts-and-verification.md)
- [信源索引](index.md)
- [官方文档地图](official-docs-map.md)
- [CLI 命令速查表](cli-cheatsheet.md)