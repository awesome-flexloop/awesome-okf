---
type: Concept
title: "托管专家、Agent MCP 与迁移：把编码代理收编为专家"
description: "Octop 1.0.3 托管专家（MANAGED_KIND=managed、filesystem 根 /、技能包链接）、Agent MCP 网关（3 工具/100000 字符/16 决策）、octop_api 进程内身份调用、按轮文件检查点、Git 面板与 openclaw/hermes 迁移。"
tags: [octop, managed-agent, agent-mcp, octop-api, migration, git, checkpoints, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-647~F-659、F-679、F-702~F-704（v1.0.3b12）
  - id: map
    resource: /references/source-v103-map.md
    title: Octop v1.0.3b12 源码地图 §6 托管专家/迁移
---

# 托管专家、Agent MCP 与迁移：把编码代理收编为专家

1.0.3 系列把原先独立的 ACP 出站能力收敛为一类专家——**托管专家（managed agent）**，同时补齐外部程序调用专家的 MCP 网关、专家以用户身份调用本机 API 的工具、按轮文件检查点与 Git 面板，以及从 OpenClaw/Hermes 的一次性迁移命令。

## 托管专家

`src/octop/infra/agents/managed.py` docstring 逐字 "Managed agents: an ACP runner addressed like any other expert."（F-647）。关键定义：

| 项 | 值/位置 |
|---|---|
| `MANAGED_KIND` | `"managed"`（:17） |
| `MANAGED_BACKEND` | `{"type": "filesystem", "root_dir": "/", "virtual_mode": True}`（:19-23） |
| `_SEED_DIR` | 同目录下 `managed_seed`（:15） |
| `is_managed_agent(row)` | :26 |
| `apply_managed_backend(config)` | :37 |
| `pin_managed_runtime(config, *, previous=None)` | :42 |
| `require_managed_fields(config)` | :57 |
| `managed_default_workspace(agent_id)` | :69 |
| `managed_project_root(runner)` / `managed_skill_dir(runner)` / `managed_subagent_dir(runner)` | :90-99 |
| `link_managed_skill_packages(...)` | :153 |
| `managed_template_payload()` | :209 |
| `seed_managed_workspace(...)` | :223 |
| `preserve_managed_config(config, previous)` | :272 |

官方发布说明解释：原生专家每轮由 Octop Harness 驱动；托管专家把 Harness 托管给后端绑定的编程智能体（如 CodeBuddy/OpenCode），由它读代码、改文件、跑测试、提交；Octop 保留会话管理，并向该智能体注入知识库、插件、连接器与定时任务，需要授权的操作推送到对话（F-702 引用 `docs/release-1.0.3_CN.md`）。技能包对托管专家表现为链接到 runner 的技能目录（`link_managed_skill_packages`，:153）。

CHANGELOG 1.0.3b6 记载新增托管专家（如 OpenCode）；1.0.3b7 记载托管专家可选会话模式，并能使用连接器、知识库、专家回调和已启用的插件（F-702、F-703）。

## Agent MCP 网关

外部程序通过 MCP JSON-RPC 调用 Octop 专家：

- `src/octop/infra/agent_mcp/protocol.py:28` 的 `TOOLS` 实测 3 个：`list_octop_experts`（:30）、`call_octop_expert`（:35）、`resume_octop_expert`（:52）；serverInfo name 字面 `octop-agent-mcp-gateway`（:108）（F-648）。
- `src/octop/infra/agent_mcp/service.py` 定义 `MCP_CHANNEL_ID = "octop-agent-mcp"`（:25）、`_MAX_MESSAGE_CHARS = 100_000`（:26）、`_MAX_DECISIONS = 16`（:27）、`_MAX_DECISION_MESSAGE_CHARS = 100_000`（:28）、`_DECISION_TYPES = frozenset({"approve","edit","reject","respond"})`（:29），类 `AgentMcpGatewayService`（:32）（F-649）。
- 路由 `src/octop/api/routers/agent_mcp.py`：裸 `APIRouter()`（:18），POST `/mcp/agents`（:33）、GET `/mcp/agents`（:68，事件流）、DELETE `/mcp/agents` 204（:89）（F-650）；挂载到 `/api`，tag `agent-mcp`（F-671）。

## octop_api：以对话用户身份调用本机 API

`src/octop/infra/agents/octop_api.py` docstring 声明：`octop_api` 工具以当前对话用户身份调用 Octop HTTP API；身份来自 `configurable.octop_api_user` 与 `configurable.agent_id`，每次调用铸造短时 `agent` token 并进程内发往运行中的 app，token 不进入模型上下文，也不涉及端口或 TLS；读调用自由执行，写调用走工具审批（F-651）。

常量：`TOOL_NAME = "octop_api"`（:35）、`_TIMEOUT_SECONDS = 60.0`（:37）、`_MAX_RESPONSE_CHARS = 20_000`（:38）、`_METHODS = ("GET","POST","PUT","PATCH","DELETE")`（:39）；函数 `bind_loopback_app`（:60）、`octop_api_turn_scope`（:67）、`is_write_call`（:88）、`build_octop_api_tool`（:326）（F-651）。CHANGELOG 1.0.3b9 记载「专家可以代表已确认的对话用户调用本机 API，写入需经过工具审批」（F-679）。

## 按轮文件检查点与 Git 面板

`src/octop/infra/agents/file_checkpoints.py` docstring 声明：harness 在写点捕获前后快照，gateway 在轮末经 `HarnessAgent.pop_file_changes` 排空，存于 `{workspace}/.octop/file_checkpoints/{thread}/{message}.json`，共享工作区对所有节点可见；读取兼容旧 `OCTOP_HOME/file_checkpoints` 布局（F-652）。常量 `_MAX_LCS_CELLS = 400_000`（:32）、`_CHECKPOINT_DIRNAME = "file_checkpoints"`（:33）；函数 `save_checkpoints`（:95）、`delete_thread_checkpoints`（:115）、`delete_agent_checkpoints`（:127）、`latest_message_id`（:141）、`load_turn_state`（:196）、`load_checkpoints`（:214）、`mark_turn_reverted`（:227）、`turn_diff`（:245）、`line_change_stat`（:263）、`turn_summary`（:315）（F-652）。CHANGELOG 1.0.3b9 记载工作区按轮保存文件快照、团队写入可回退（F-679）。

`src/octop/infra/git/repo.py` docstring 声明 git 查询与操作经 workspace 执行目标（宿主子进程或 harness backend 的 `execute`），读查询固定 `--no-optional-locks -c core.fsmonitor=`，避免仓库自身配置经后台刷新执行辅助脚本（F-653）。主要常量：`_READ_ONLY_ARGS`（:19）、状态/差异/日志/写/推送/历史超时 60/30/30/60/180/60 秒（:20-25）、状态/差异/日志/历史/推送字节上限 8MiB/2MiB/1MiB/4MiB/2MiB（:26-30）、`_LOG_MAX_LIMIT = 200`（:33）。`src/octop/infra/git/` 共 5 个 .py：__init__、binary、message、repo、target（F-653）。

## 迁移命令：openclaw / hermes

`src/octop/cli/commands/migrate.py` docstring 逐字 "octop migrate — bring an OpenClaw or Hermes Agent setup into an Octop expert."（F-654）。结构：

- `_SECTIONS = ("models", "files", "skills", "mcp", "channels")`（:16）。
- group `migrate`（:20）；子命令 `openclaw`（:52，源 `~/.openclaw`）与 `hermes`（:63，源 `~/.hermes`）。
- 公共选项 `--from`、`--agent`、`--user`、`--skip`（可重复 Choice 5 段）、`--overwrite`、`--dry-run`（:26-50）。
- 实现位于 `src/octop/infra/migration/`（7 个 .py：__init__、apply、common、hermes、openclaw、plan、relaxed_json）（F-655）。

CHANGELOG 1.0.3b5 记载：迁移模型供应商、人格与记忆文件、技能、MCP 服务器和通道到一个专家，支持 `--dry-run`，已存在内容不覆盖，通道默认不启用（F-704）。

## 辅助 CLI 与扩展入口

- `octop doctor db`：`cli/commands/doctor/` 包，`db.py` 提供 `database(full, target_path, fix, reset, yes)`（:66）、`_check_databases`（:76）、`_fix_databases`（:117）（F-656）；CHANGELOG 1.0.3b8 记载用于诊断和修复 SQLite 数据库（F-678）。
- 服务端扩展：`infra/extensions.py` 定义入口组 `octop.extensions`（:37），可选钩子 `on_startup`/`on_shutdown`/`configure_app`/`public_paths`，`PublicPaths` dataclass（:40）（F-659）。

## 相关文档

- [05 ACP 双向集成](05-acp-protocol.md)（v0.9.25 基线）
- [12 Agent 运行时内部](12-agent-runtime-internals.md)（v1.0.2b5 基线）
- [迁移实战示例](../examples/migrate-openclaw-hermes.md)
- [30 API/CLI/迁移版本变更](30-v103-surface-changes.md)
