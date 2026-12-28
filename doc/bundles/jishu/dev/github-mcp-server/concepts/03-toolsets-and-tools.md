---
type: Concept
title: 工具集、工具与技能
description: 23 个工具集、99 条本地工具条目、18 个工作流技能、25 条弃用别名与按连接工具过滤的技能目录
tags: [github-mcp-server, toolsets, tools, skills, aliases]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 03 工具集、工具与技能

## 工具面三层结构

1. **工具集（Toolset）**：`pkg/github/tools.go` 定义 `inventory.ToolsetMetadata`，字段含 `ID`、`Description`、`Default`、`Icon`。README 自动生成块列出 23 个本地工具集，例如 `context`（强烈推荐）、`actions`、`code_quality`、`code_security`、`copilot_automations`、`copilot_issue_intents`、`dependabot`、`discussions`、`gists`、`git`、`governance`、`issues`、`labels`、`notifications`、`orgs`、`projects`、`pull_requests`、`repos`、`secret_protection`、`security_advisories`、`stargazers`、`users`、`copilot` [^F021]。
2. **单个工具（Tool）**：README「Tools」自动块按 22 个主题分组列出 99 条本地工具条目；远程服务额外提供 `create_pull_request_with_copilot`、`get_copilot_space`、`list_copilot_spaces`、`github_support_docs_search` 4 个工具 [^F022] [^F005]。
3. **工作流技能（Skills）**：`pkg/skills/catalog/skills/` 下 18 个内置技能，每条 `SKILL.md` 写明 `USE FOR` 与 `NOT FOR` 边界，如 `codebase-exploration`、`issue-backlog-triage`、`pull-request-code-review`、`security-alert-triage`、`workflow-failure-triage` [^F051]。

工具集不仅包含工具，相关 MCP Resources 与 Prompts 也会一并纳入 [^F017]。工具图标使用 Primer Octicons，单个工具自动继承所属工具集图标；HTTP 模式以内容哈希 URL 提供，stdio 以 PNG data URI 提供 [^F021]。

## 默认、全量与裁剪

未指定 `--toolsets` 时使用 5 个默认工具集：`context`、`repos`、`issues`、`pull_requests`、`users` [^F016]。`all` 启用全部，`default,stargazers` 在默认上追加 [^F017]。`--tools` 可从其他工具集中增补单个工具；`--exclude-tools` 与 `--read-only` 属于更高优先级的收窄约束（见 [04 配置系统与优先级](04-configuration.md)）[^F017] [^F016]。

远程与本地对错误工具名的处理不同：`X-MCP-Toolsets` 对未知 toolset 静默忽略，`X-MCP-Tools` 对未知工具报错并阻止启动；本地 `--tools` 同样对未知名报错 [^F023] [^F017]。

## 技能目录如何被过滤

`--features=skills` 或 Insiders 模式会用 MCP Skills 扩展替换 server instructions；技能不是"给模型再塞一份提示词"，而是一组**按当前连接工具面过滤的工作流指南** [^F050]。过滤维度覆盖 toolsets、显式工具、排除、只读模式、特性变体与 token scope；所有 `RequiredTools` 必须可用，缺失可选工具则允许，任一必需工具缺失即隐藏该技能 [^F052]。

客户端通过 `skills/list`（分页）、`skills/get` 与 `resources/read` 读取 `skill://github.com/<name>/SKILL.md` 及附属文件；清单包含文件字节长度与 SHA-256 摘要 [^F053]。技能与工具权限分离：没有 `allowed-tools` 元数据，加载技能不授予任何工具权限 [^F052]。

## 兼容性与命名稳定

重命名工具时在 `pkg/github/deprecated_tool_aliases.go` 增加旧名→新名映射，服务器静默解析，本地 `X-MCP-Tools`/`--tools` 与远程配置均无需修改；快照中共有 25 条弃用映射（多来自 Actions 与 Projects 工具合并为 `actions_list`/`actions_get`/`actions_run_trigger` 与 `projects_list`/`projects_get`/`projects_write`）[^F063]。`pkg/inventory` 统一承担工具集元数据、别名解析、只读过滤、工具集/单工具/排除过滤、特性规则与 scope 过滤 [^F062]。

如何把工具集收拢成角色化工作流，见 [示例·按角色裁剪工具集与工作流技能](../examples/custom-toolset-workflow.md)。

[^F005]: `README.md`「Additional Tools in Remote GitHub MCP Server」。
[^F016]: `README.md`「default toolset」；`docs/server-configuration.md`。
[^F017]: `README.md`「Specifying Toolsets」「Specifying Individual Tools」「Tool Configuration」。
[^F021]: `pkg/github/tools.go` ToolsetMetadata 定义；`docs/toolsets-and-icons.md`。
[^F022]: `README.md`「Tools」自动块机械统计（99 条，22 个 `<summary>` 分组）。
[^F023]: `docs/remote-server.md`「Optional Headers」`X-MCP-Toolsets` 与 `X-MCP-Tools`。
[^F050]: `docs/feature-flags.md`「MCP skills」；`README.md`「MCP Skills」。
[^F051]: `README.md`「MCP Skills」自动块与 `pkg/skills/catalog/skills/` 目录。
[^F052]: `docs/feature-flags.md`「MCP skills」过滤与权限段。
[^F053]: `docs/feature-flags.md` 技能发现协议段。
[^F062]: `internal/ghmcp/server.go` `NewInventory` 链与 `pkg/inventory/`。
[^F063]: `docs/tool-renaming.md`「Current Deprecations」自动块（25 条映射）。
