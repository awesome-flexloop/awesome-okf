---
type: Reference
title: microsandbox 事实锚点索引（F-001 ~ F-066）
description: 66 条源码事实的编号、摘要与仓库相对路径锚点，按 13 个主题面分组，供全束逐条回源
tags: [microsandbox, anchor-index, F-001, 溯源, 事实]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/tree/791e45a37241fe8f51c895d2658150e79b5d1b78"
    title: microsandbox 本地只读检出（未钉 tag）
    distance: 1
---

# microsandbox 事实锚点索引（F-001 ~ F-066）

> **锚点口径**：锚点为**仓库相对路径**（文件级），不含行号；本束信源为工作检出快照而非固定 tag，行号会随上游提交漂移。摘要为极简表述，完整语义以原文为准。信源清单与风险说明见 [信源地图](01-source-map.md)。

## ① 定位、平台与启动口径（F-001 ~ F-007）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-001 | 定位为 local-first（本地优先）的 microVM 运行时，面向不可信负载，沙箱在本地而非远端运行 | `README.md`；`docs/getting-started/introduction.mdx` |
| F-002 | 每个沙箱拥有独立 Linux 内核、独立文件系统、独立网络边界 | `README.md` |
| F-003 | 无守护进程（no daemon），SDK 以子进程方式拉起 microVM | `README.md` |
| F-004 | 许可为 Apache 2.0 | `README.md` |
| F-005 | 上游自述为 beta 软件 | `README.md` |
| F-006 | 平台前提：macOS 需 Apple Silicon；Linux 需 KVM；Windows 需 WHP | `README.md` |
| F-007 | 「平均 <100 ms 启动」的脚注限定为 M1 机器上的 guest boot | `README.md`（页脚注） |

## ② 复用机制与网络/凭据边界（F-008 ~ F-011）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-008 | 提供 `msb fork`（运行态分叉）、`msb snap create --full`（完整快照）、`msb create --from-snapshot`（从快照新建） | `README.md` |
| F-009 | OCI 兼容，可用 Docker Hub、GHCR 与任意 registry 镜像 | `README.md` |
| F-010 | secrets 永不进入 VM（表述为「无法被利用的密钥」） | `README.md` |
| F-011 | 支持 detached 长期运行 | `README.md` |

## ③ 集成形态（F-012）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-012 | Agent 集成提供 Agent Skills 与 MCP server；六类目标负载为 AI Agent、用户提交代码、第三方插件、CI、开发环境、网页抓取 | `README.md`；`docs/getting-started/introduction.mdx` |

## ④ CLI 与 Sandboxfile（F-013 ~ F-015）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-013 | `msb` 子命令含 run/create/exec/fork/snap/ls/stop/start/rm/pull/image ls/image rm/ps/inspect/metrics | `README.md` |
| F-014 | Sandboxfile 为 YAML，字段含 `image`、`memory`（如 `64M`）、`network.allow`（域名白名单）、`scripts.<name>`（多行脚本）；以 `msb run --file Sandboxfile -- <script>` 调用 | `README.md` |
| F-015 | `msb --tree` 与 `msb --tree -CL <n>` 提供层级视图并控制层数 | `README.md` |

## ⑤ 五语言 SDK（F-016 ~ F-022）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-016 | 提供 TypeScript、Rust、Python、Go、Ruby 五种 SDK | `README.md`；`docs/getting-started/introduction.mdx` |
| F-017 | TS：`Sandbox.builder(...).image().cpus().memory().create()`；`await using` 释放；`output.stdout()` | `README.md` |
| F-018 | Python：`Sandbox.create(name, image=, cpus=, memory=)`；输出属性 `output.stdout_text` | `README.md` |
| F-019 | Go：先 `EnsureRuntime()`，再 `CreateSandbox` 配 `WithImage/WithCPUs/WithMemory`；`sb.Exec` + `out.Stdout()` | `README.md` |
| F-020 | Ruby：`Microsandbox::Sandbox.create` 与 `.create.with`；`network: {allowed_hosts, allowed_ports}`；`secrets: [{env, value, allowed_host}]` | `README.md` |
| F-021 | Rust：`Sandbox::builder`；`exec(cmd, ["-c", ...])`；`output.stdout()?` | `README.md` |
| F-022 | 首次 `create()` 需拉取镜像（较慢），后续复用缓存 | `README.md` |

## ⑥ 架构分层与 crate 地图（F-023 ~ F-026）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-023 | Project Map：`sdk/rust` 为公共 Rust SDK；`sdk/{python,node-ts,go,ruby}` 为四语言绑定；`crates/cli` 为 `msb`；`crates/runtime` 为 VM 运行时集成；另有 `docs/`、`examples/`、`packages/`、`packaging/{docker,winget}`、`scripts/{ci,smoke}`、子模块 `mcp/`、`skills/`、`vendor/libkrunfw` | `AGENTS.md` |
| F-024 | 共享内部 crate：`filesystem`/`image`/`network`/`db`/`migration`/`metrics`/`metrics-collector`/`protocol`/`utils`/`vsock`，另有 `crates/testing` | `AGENTS.md` |
| F-025 | `packages/{agent-client,control-client,protocol-client,microsandbox-types,protocol-fixtures}` 为 Rust + TypeScript 双实现 | `AGENTS.md` |
| F-026 | `crates/agentd` 为客机内 agent，以 musl 目标编译成 guest 二进制，构建入口 `just build-agentd` | `AGENTS.md` |

## ⑦ 受保护存储与信任边界（F-027 ~ F-030）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-027 | 仅 `sbx/guest-state/` 以 `/.msb` 暴露给客机 | `AGENTS.md`（Protected Sandbox Storage） |
| F-028 | 宿主 journal、checkpoint store、disk staging、launch credentials 必须位于 `guest-state` 子树之外 | `AGENTS.md` |
| F-029 | `guest-state` 视为不可信；宿主读取须有界，并拒绝符号链接与 reparse point | `AGENTS.md`（Host Path Handling） |
| F-030 | 受保护布局需补丁版 SDK/CLI 且 runtime 广告 `protected_guest_state`；禁止恢复不安全的 legacy fallback | `AGENTS.md` |

## ⑧ 协议形态冻结（F-031 ~ F-035）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-031 | 三条 wire 协议：客机 `agentd`、宿主 `control`、本地 `supervisor` | `AGENTS.md` |
| F-032 | framing / message type / flags / payload struct 的形状改动属 red-alert | `AGENTS.md`（Protocol Shape Freeze） |
| F-033 | 演进必须增量 + 抬 generation；禁止把跨切面状态塞进 `ExecRequest`/`Ready`/`GuestBootstrap` | `AGENTS.md` |
| F-034 | `v*-rc.*` 标签视为已发布契约 | `AGENTS.md` |
| F-035 | 形状由快照测试冻结：`crates/protocol/tests/schema_snapshot.rs` 与 `payload_schema_snapshot.rs` | `AGENTS.md` |

## ⑨ 双向兼容（F-036 ~ F-040）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-036 | 双向兼容目标：新 SDK 支持旧 `msb`，新 `msb` 支持旧 SDK | `AGENTS.md` |
| F-037 | 包版本 ≠ launch 协议版本，不得要求两者相等 | `AGENTS.md` |
| F-038 | 兼容地板为 v0.6.x（自 v0.6.0 起），v0.4.x / v0.5.x 排除 | `AGENTS.md` |
| F-039 | v0.6.9 ↔ v0.6.10 launch 不兼容为历史既定例外，不得顺手修复 | `AGENTS.md` |
| F-040 | 兼容审查 8 方向：新宿主对旧运行沙箱、新版本打开旧 `MSB_HOME`、读旧磁盘/快照/缓存、旧版本遇新状态（含显式拒绝降级）、制品跨版本、制品跨平台与架构、升级期混合版本互通、新 SDK 开旧 msb 与旧 SDK 开新 msb | `AGENTS.md`；`COMPATIBILITY.md` |

## ⑩ 协议版本化与 generation 8–13（F-041 ~ F-056）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-041 | 两条独立版本化协议：agent 协议（宿主 ↔ `agentd`）与 control 协议（宿主 ↔ runtime） | `crates/protocol/VERSIONING.md` |
| F-042 | 外层帧 `[length: u32 BE][id: u32 BE][flags: u8][envelope]`；length 不含 4 字节前缀；ID+flags 占 5 字节 | 同上 |
| F-043 | 普通帧上限 4,194,304 字节 | 同上 |
| F-044 | envelope 为 CBOR `{v: u8, t: text, p: bytes}`；relay 只按 id/flags 路由，不解 envelope | 同上 |
| F-045 | Rust agent 协议 generation = 13，新增 `core.exec.defaults.update` / `core.exec.defaults.updated`，需客机 `private_exec_defaults` 能力与宿主可选字段 `guest_exec_defaults` | 同上 |
| F-046 | TypeScript 独立客户端保留 generation 5 | 同上 |
| F-047 | control 协议 generation 1–2：gen1 冻结于 capabilities / 内存状态目标 / CPU 状态目标 / secret 更新；gen2 增 checkpoint、暂停恢复、根盘扩容、磁盘压缩 | 同上 |
| F-048 | gen 8：raw bulk body，`FLAG_BULK` 独占，不得与 lifecycle flags 组合 | 同上 |
| F-049 | gen 9：workload freeze/thaw + 完整帧传输边界 | 同上 |
| F-050 | gen 10：exec 确认 `core.exec.stdin.ack` / `core.exec.output.ack`；默认 128 次执行、64 KiB 输入、1 MiB 合计输出、16 KiB stdin/output 分块；`ExecRequest` 不得覆盖限额，限额经 `Ready.exec_limits` 广告 | 同上 |
| F-051 | gen 11：`core.resources.observe`；gen 12：`core.fs.read_file` / `core.fs.write_file`，`FLAG_SESSION_START`，256 KiB inline 上限，`Ready.fs_inline_max_bytes` | 同上 |
| F-052 | agent 协议 ID 用后即退役（relay 拒绝复用）；control 协议 ID 可复用 | 同上 |
| F-053 | 演进六规则：一个 generation 号；帧头形状永不变；优先增量抬代；新旧 kind 只增不删不重定义；发送前检查协商版本；新侧迁就旧格式 | 同上 |
| F-054 | control 端点按首字节分派：`0x00` → framed control hello（上限 4,096 字节），其它 → legacy JSON；`ControlConnection` 仅在 `control_protocols` 含 `cbor` 后走 framed | 同上 |
| F-055 | 验证命令：`cargo test -p microsandbox-protocol --locked --test schema_snapshot --test control_contract --test legacy_json_contract`；`npm --prefix packages run build/typecheck/test` | 同上 |
| F-056 | 夹具：`packages/protocol-fixtures/control-v1.json`（26 个 gen1 control 夹具）与 `packages/protocol-fixtures/agent-ts-v5/fixtures.json` | 同上 |

## ⑪ 工程规范与校验（F-057 ~ F-063）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-057 | 提交用 Conventional Commits 且签名（`git commit -S`），不得直接提交到 `main` | `AGENTS.md`（Commits / Branches） |
| F-058 | Rust 文件强制分节顺序 Constants → Types → Methods → Trait Implementations → Functions → Macros → Re-Exports → Tests，节间 100 短横线；Re-Exports 放在 Tests 之前以规避 `clippy::items_after_test_module` | `AGENTS.md`（Rust Layout And Style） |
| F-059 | 采用 `lib/lib.rs` + `bin/main.rs` 布局；`#![warn(missing_docs)]` | 同上 |
| F-060 | macOS 本地构建须执行 `codesign --entitlements msb-entitlements.plist --force -s - build/msb` | `AGENTS.md`（Development Build Notes） |
| F-061 | 校验命令：`cargo fmt --all -- --check`、`cargo clippy --workspace --all-targets -- -D warnings`、`cargo test --workspace`、`just build/build-msb/build-agentd/setup/install` | `AGENTS.md`（Validation） |
| F-062 | Python 用 `uv sync --group dev` + `uv run maturin develop --release` + `uv run pytest` + `ruff`；Node 用 `npm ci/build/test/typecheck`；Go 用 `go test -count=1 .` 与 `-tags "smoke microsandbox_ffi_path"` | 同上 |
| F-063 | 文档规范：SDK 参考页不用表格；示例折叠进 `<Accordion title="Example">`；Rust 示例顶部导入类型；迁移文档扩既有版本指南而非新开页 | `AGENTS.md`（Documentation And Examples） |

## ⑫ 组件来源与分发（F-064 ~ F-065）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-064 | README 致谢 libkrun 与 smoltcp；仓库含子模块 `vendor/libkrunfw` | `README.md`；`AGENTS.md` |
| F-065 | 六条安装渠道：curl 脚本、Windows `irm \| iex`、brew tap、`npm i -g microsandbox`、`uv tool install microsandbox`、`cargo install microsandbox` | `README.md` |

## ⑬ 已知未闭合案例（F-066）

| 编号 | 摘要 | 锚点 |
|---|---|---|
| F-066 | gen1 agent 实测可接受 raw filesystem stat，而能力引入表把文件系统门在 gen2；规范指出「引入表与单次 exec 成功都不证明全部历史文件系统工作流可用」 | `crates/protocol/VERSIONING.md` |

## 结论速览：五条洞察对应的事实簇

| 洞察 | 主要事实 | 落在哪篇 |
|---|---|---|
| I-1 启动预算平台相关 | F-006、F-007、F-008、F-022 | [01](../concepts/01-what-is-microsandbox.md)、[04](../concepts/04-snapshot-fork-and-lifecycle.md) |
| I-2 形状冻结 + 增量抬代 | F-031 ~ F-035、F-041 ~ F-056 | [03](../concepts/03-protocol-and-generations.md) |
| I-3 凭据权威留在宿主 | F-010、F-027 ~ F-030 | [05](../concepts/05-protected-storage-and-secrets.md) |
| I-4 无守护进程的成本转移 | F-003、F-011、F-023 | [02](../concepts/02-architecture-and-crates.md) |
| I-5 兼容按方向判 | F-036 ~ F-040、F-066 | [06](../concepts/06-sdk-surface-and-compatibility.md) |
