---
type: Concept
title: 安全与信任模型
description: mise 的安全控制全景——配置信任与隐式信任、安全模式、paranoid 模式、下载校验、最小发布年龄、沙箱、secrets 与威胁模型边界
tags: [mise, security, trust, safe-mode, paranoid, verification, sandboxing, secrets]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-security
    resource: https://mise.jdx.dev/security.html
    title: "Security overview"
  - id: mise-trust
    resource: https://mise.jdx.dev/cli/trust.html
    title: "mise trust"
---

# 安全与信任模型

mise 的安全设计围绕一句话展开：**项目配置能执行代码**。模板可调 `exec()`，`[env]` 指令能跑命令或改 `PATH`，`[hooks]` 在进入目录/安装工具时执行命令，工具选项 `postinstall` 也会跑脚本。因此，一个刚从网上 clone 的仓库里的 `mise.toml` 不应该在你没点头之前就能执行任何东西 [^mise-security]。

## 风险 → 控制 → 默认值

| 风险 | 控制 | 默认 |
|---|---|---|
| 进入目录或在该目录运行 mise 时，仓库配置直接执行代码 | **配置信任（configuration trust）** | **开启** |
| 自动化流程需要读别人写的配置 | **安全模式（`MISE_SAFE=1` 或 `[settings] safe = true`）** | 关闭 |
| 已信任的配置事后被改（如 AI Agent 改了工作区） | **paranoid 模式**（`paranoid = ["config"]`） | 关闭 |
| 下载被篡改或替换 | **下载校验**（后端与上游支持时） | 开启（条件性） |
| 新发布的版本本身是恶意的 | **最小发布年龄（minimum release age）** | **24 小时**（默认所有后端） |
| 任务/命令读写或访问了不该访问的东西 | **沙箱（sandboxing）** | 关闭；Linux / macOS 强制实施，Windows 仅过滤环境变量 |
| Secret 出现在 shell、日志或不需要它的进程里 | **Secrets 机制**（opt-in） | 需显式启用 |

## 配置信任（configuration trust）

### 哪些配置「免信任」加载

一份 `mise.toml` 在**不含模板语法**（`{{`、`{%`、`{#`）且只包含以下内容时无需信任：

- `min_version`
- `[tools]` 条目，且值只是版本字符串或字符串数组：**没有工具选项表**（`"tool[opt=value]"`）、没有需要信任的特殊版本写法（`path:`、`ref:`、`rev:`）、没有指向非 github.com/gitlab.com 主机的 `spm:` 名字、没有走 http(s) 从非 github/gitlab/bitbucket 拉取的 `npm:`/`pypi:` Git/压缩包地址
- `[tasks]`（只要任务没有声明 `secrets`）

其他任何内容都需要信任：工具选项表、`[env]`、`[hooks]`、`[settings]`、`[tool_alias]`、`include`。**未信任配置里的 `[settings]` 会被忽略**，这样仓库不能在你信任前改镜像、构建命令等。`.tool-versions`、idiomatic 文件（`.nvmrc` 等）、任务文件同理——含模板语法、工具选项、敏感版本写法或任务 `secrets` 时需信任。

> 这是很巧妙的设计：**只选版本的配置天然安全**，可以直接加载；一旦涉及「执行能力」，就进入信任门槛。

### 信任什么时候发生

| 情境 | 行为 |
|---|---|
| 你在**终端里手敲** `mise ls`/`mise env` 等普通命令（stdin/stdout/stderr 都是终端、非 paranoid、非 shim/补全/未找到处理器） | **自动信任**该目录，并打印 `mise trusted <dir> because you ran a mise command there. Undo with mise untrust <file>.` |
| 非终端（脚本、编辑器扩展、`$(mise env)` 被捕获） | 不能询问 → 报错 `Config files in <path> are not trusted` |
| stdin/stderr 是终端 | 询问 `mise config files in <dir> are not trusted. Trust them?`（Yes / No / All；No 会加入忽略列表） |
| 激活的 shell（进入未信任项目） | **从不询问**：跳过并警告 `<path> is not trusted, run mise trust to enable it`，其余可信配置照常生效 |
| 命令补全 | 从不询问，任务名补全失败 |
| shim | 无法询问则失败；`shims.untrusted_config = "skip"` 时警告并跳过 |

**隐式信任（implicit trust）**：某些命令本身就是「决定运行这个项目代码」的动作——`mise run`、`mise <task>` 简写、`mise install`、`mise exec`、`mise watch`、`mise daemons start/restart/register`——它们加载的项目配置会被**自动信任并记录**（CI 中默认信任项目配置）。而 `--help`、`--dry-run`、误打的 `mise <不存在的任务>` 不记录信任。`mise use` / `mise set` 写一个配置文件时也会信任**被写的那个文件**，但不信任同项目其它文件。

### 撤销与查看

```sh
mise trust                 # 信任当前项目
mise trust --show          # 列出从当前目录向上的信任状态
mise untrust <file>        # 撤销信任
mise trust --ignore / --unignore
```

## 安全模式（safe mode）

```sh
MISE_SAFE=1 mise lock --bump --json
# 等价：在全局/系统配置里写 [settings] safe = true（仅全局级生效）
```

适合「自动化只需读项目配置」的场景（如机器人给自己不控制的 PR bump `mise.lock`）。项目配置无需信任即可加载，但**所有能执行代码或改变环境的部分都被拿掉**：

- **报错拒绝**：模板 `exec()`、`read_file()`、`get_env()`；任务；`postinstall`、`install_env`、spm `install_command` 三个工具选项；asdf 插件脚本；S3 请求；插件安装；mise secrets；`mise daemons`。
- **跳过**：hooks（等同 `--no-hooks`）。
- **忽略**：项目级 `[env]`、`[shell_alias]`、`[settings]`（只保留会**延长**等待的 `minimum_release_age`）、缩短等待的工具选项、`[deps]`、lazy 工具、`path:` 版本、读不安全的 include、`[skills]`、`[bootstrap]`、`[dotfiles]`。
- **凭据隔离**：项目模板看到空 `env`；项目 `api_url` 或下载 URL 指向的主机拿不到 forge token 与 netrc 凭据；项目的 `[tool_alias]` 不能改写全局配置已声明的工具后端。
- **仍然可用**：全局与系统配置照常生效；核心工具、`aqua:`、`github:`、`pypi:`、`npm:` 等走 HTTP API 的版本解析与 `mise.lock` 更新照常工作。
- **MCP 场景**：`mise://env` 不返回项目值，`run_task` 失败（见 [12 AI Agent 与 MCP](12-ai-agents-and-mcp.md)）。

## paranoid 模式：专治「信任后又被改」

**默认信任绑定的是配置的路径，不是内容**：你信任了一个项目的 `mise.toml` 后，它被改动（包括被工作区里的 AI Coding Agent 改写）仍然保留信任。下一次 `cd` 进这个项目，新的 `[hooks]`/`[env]` 就会通过 `mise activate` 在**沙箱之外**执行。

对策：在运行 AI Agent 的项目里开 `paranoid = ["config"]`——每次配置内容变化都需要重新批准（`.miserc.toml` 除外）。注意：`trusted_config_paths` 覆盖的路径仍按路径信任，需先把对应条目移除。

## 下载校验与最小发布年龄

- **下载校验**：不同后端、不同工具的支持程度不同——packslip 校验发布清单签名与每个产物摘要；aqua 应用其 registry 声明的 checksum、cosign、SLSA 或 attestation 校验；其他后端按上游提供的证据校验。用 `mise tool <name>` 查看某工具用了哪个后端。
- **最小发布年龄**：默认 **24h**（所有有默认的后端），新发布 24 小时后才可安装；配合自动更新的轮询间隔，实际生效通常是发布后 24–48h。可按工具覆盖：`minimum_release_age = "3d"`。后端不能报告发布日期的不会被拦截，安装时 mise 会告警。
- **验证下载不等于发布者可信**：校验只回答「和上游发布者给出的证据一致」，不回答「这个发布者或软件安全」。

## 沙箱、secrets 与威胁模型边界

- **沙箱**默认关闭（`sandbox.deny_*` 均默认 `false`），且只约束**你通过 mise 运行的任务/命令**，**不沙箱 mise 自己**（配置求值、安装工具、运行 hooks 时）。平台差异：Linux（Landlock + seccomp）与 macOS（Seatbelt）才真正强制；**Windows 上只过滤环境变量并告警，文件与网络限制不生效，命令仍会照常运行**。`--allow-net=<host>` 在 Linux/macOS 直接报错不支持。
- **secrets**：`[secrets.*]` 只在项目配置生效；声明了 `secrets` 的任务不会被缓存，也不会被 hooks / MCP 的某些路径自动运行；`redact = true` 让值在任务输出与 CI 日志中打码。
- 官方威胁模型把「已信任的配置」与「你选择安装的工具」视为**信任边界之外**——它们本来就能以你的权限做任何事。不可信项目/工具请放在隔离环境（无敏感文件与凭证）里运行。

## 给 AI Agent 使用时的安全清单

1. 在让 Agent 改配置的项目里开 `paranoid = ["config"]`。
2. Agent 读未信任项目时，MCP server 配 `"env": { "MISE_SAFE": "1" }`（或先 `mise trust`）。
3. 让 Agent 先跑 `mise status` 了解项目声明了什么（它**不打印环境变量值**，也能安全列出未信任配置）。
4. 沙箱预配链：`mise install --locked --include-lazy && mise doctor --json && mise doctor project --json`（详见 [12 AI Agent](12-ai-agents-and-mcp.md)）。

## 相关概念

- [配置系统](05-configuration.md)
- [AI Coding Agent 与 MCP](12-ai-agents-and-mcp.md)
- [锁文件、可复现与升级](10-lockfile-and-upgrade.md)
- [源码核验记录](../references/source-verification.md)（本篇信任/安全模式/沙箱口径已对照上游快照 `c65d662` 静态复核）

[^mise-security]: Security overview，<https://mise.jdx.dev/security.html>。