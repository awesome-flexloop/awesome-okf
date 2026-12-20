---
type: Example
title: "迁移 OpenClaw/Hermes 到专家并启用托管专家"
description: "用 octop migrate openclaw|hermes 把既有助手的 models/files/skills/mcp/channels 迁入一个专家（含 --dry-run/--skip/--overwrite），并说明托管专家、Agent MCP 网关与 octop doctor db 的日常用法。"
tags: [octop, migrate, openclaw, hermes, managed-agent, agent-mcp, doctor, 1.0.3]
generated: { by: "reference_agent/trae-cn", at: 2026-12-20T10:00:00+08:00 }
verified: { by: "process:grep-v", at: 2026-12-20T10:00:00+08:00 }
status: stable
stale_after: 2027-12-20
sources:
  - id: managed
    resource: /concepts/26-managed-experts-migration.md
    title: 托管专家、Agent MCP 与迁移
  - id: facts
    resource: /spec/facts.md
    title: Octop 源码事实清单 F-647~F-659
---

# 迁移 OpenClaw/Hermes 到专家并启用托管专家

本示例依据 `src/octop/cli/commands/migrate.py`、`src/octop/infra/migration/`、`src/octop/infra/agents/managed.py` 与 CHANGELOG 1.0.3b5~b8。

## 1. 迁移命令

`octop migrate` 有两个子命令：`openclaw`（源 `~/.openclaw`）与 `hermes`（源 `~/.hermes`）（F-654）。

```bash
# 先预演：不写任何内容
octop migrate openclaw --dry-run

# 正式迁移到指定专家（省略 --agent 时按 CLI 默认/提示解析）
octop migrate openclaw --agent my-expert

# 从自定义目录迁移 Hermes，并跳过 channels 与 mcp
octop migrate hermes --from /path/to/.hermes --skip channels --skip mcp

# 覆盖已有工作区文件、技能与默认模型
octop migrate openclaw --agent my-expert --overwrite
```

选项语义（F-654）：

| 选项 | 说明 |
|---|---|
| `--from` | 源主目录，默认自动探测 |
| `--agent` | 迁入的专家 ID |
| `--user` | 迁移后连接器的归属用户 |
| `--skip` | 跳过一类内容，可重复；取值 `models`/`files`/`skills`/`mcp`/`channels` |
| `--overwrite` | 替换已有工作区文件、技能与默认模型 |
| `--dry-run` | 只显示将发生什么，不写入 |

迁移分段固定为 5 类：`_SECTIONS = ("models", "files", "skills", "mcp", "channels")`（F-654）。实现位于 `src/octop/infra/migration/`（apply、common、hermes、openclaw、plan、relaxed_json，F-655）。CHANGELOG 1.0.3b5 说明：已存在的内容不会被覆盖，通道默认不启用（F-704）。

## 2. 托管专家

托管专家把一轮对话交给绑定的编程智能体（如 CodeBuddy/OpenCode），由它读代码、改文件、跑测试与提交；Octop 保留会话管理，并注入知识库、插件、连接器与定时任务（F-702 引用 `docs/release-1.0.3_CN.md`）。

源码要点（F-647）：

- 专家 `kind` 为 `"managed"`（`MANAGED_KIND`，:17）。
- 默认后端 `{"type": "filesystem", "root_dir": "/", "virtual_mode": True}`（:19-23）。
- `managed_project_root(runner)`、`managed_skill_dir(runner)`、`managed_subagent_dir(runner)`（:90-99）决定 runner 的目录约定；`link_managed_skill_packages`（:153）把技能包链接到 runner 技能目录。
- `seed_managed_workspace`（:223）在创建时填充种子工作区；`preserve_managed_config`（:272）在编辑时保留托管配置。

CHANGELOG 1.0.3b7 说明托管专家可选会话模式，并能使用连接器、知识库、专家回调和已启用的插件（F-703）。

## 3. 外部程序通过 Agent MCP 调用专家

`agent_mcp` 协议暴露 3 个工具（F-648）：`list_octop_experts`、`call_octop_expert`、`resume_octop_expert`；serverInfo name 为 `octop-agent-mcp-gateway`。服务端约束（F-649）：单条消息 ≤ 100000 字符、最多 16 个决策、每个决策消息 ≤ 100000 字符、决策类型 approve/edit/reject/respond。HTTP 面（F-650）：`POST /api/mcp/agents`、`GET /api/mcp/agents`（事件流）、`DELETE /api/mcp/agents`（204）。

调用流程示意：

1. 调用方以 MCP 协议向 `POST /api/mcp/agents` 发送 JSON-RPC，先 `list_octop_experts` 找到目标专家。
2. `call_octop_expert` 发起对话；若返回需要审批（HITL），调用方在 16 个决策上限内用 `resume_octop_expert` 提交 approve/edit/reject/respond。
3. 用 `DELETE` 关闭会话。

## 4. 数据库自检

`octop doctor db` 用于离线诊断与修复 SQLite 数据库（F-656、F-678）：

```bash
octop doctor db            # 检查
octop doctor db --full     # 完整检查
octop doctor db --fix      # 修复
octop doctor db --reset --yes   # 重置（危险操作，需显式确认）
```

## 5. 排障

| 现象 | 处理 |
|---|---|
| 迁移后看不到通道 | 默认不启用通道；到通道页手动启用 |
| 迁移覆盖了已有技能/模型 | 去掉 `--overwrite`；先用 `--dry-run` 确认计划 |
| 迁移后连接器归属不对 | 用 `--user` 指定归属用户 |
| 专家回复仍由原生 Harness 驱动 | 确认专家 `kind` 为 `managed` 且绑定了 runner（F-647） |
| `octop_api` 写调用未执行 | 写操作需经过工具审批（F-651） |

## 相关文档

- [26 托管专家、Agent MCP 与迁移](../concepts/26-managed-experts-migration.md)
- [12 Agent 运行时内部](../concepts/12-agent-runtime-internals.md)（v1.0.2b5 基线）
- [30 1.0.3 接口面变更](../concepts/30-v103-surface-changes.md)
