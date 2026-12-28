---
type: Example
title: 按角色裁剪工具集与工作流技能
description: 为不同 Agent 角色配置 toolsets、skills 与 feature flags，让技能目录随工具面自动收敛
tags: [github-mcp-server, example, toolsets, skills, feature-flags]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 按角色裁剪工具集与工作流技能

## 目标

同一个 `github/github-mcp-server` 二进制，按角色暴露不同工具面，并用工作流技能替代静态长指令。

## 角色 A：代码探索者（只读 + 技能）

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="<read-only-token>"
github-mcp-server stdio \
  --toolsets=context,repos,issues,pull_requests \
  --read-only \
  --features=skills
```

`--features=skills` 启用 `io.modelcontextprotocol/skills` 并省略 server instructions；客户端通过 `skills/list` 分页发现、`skills/get` 解析，读取 `skill://github.com/<name>/SKILL.md` 及其附属文件（清单带字节长度与 SHA-256 摘要）[^F050] [^F053]。

技能目录会按当前连接面自动过滤：`codebase-exploration`、`repository-discovery`、`repository-health-review` 等所需核心工具齐备时可见；`pull-request-authoring`、`repository-content-changes` 等写工作流在 `--read-only` 下被隐藏 [^F051] [^F052]。即使加载了某个技能，也不会隐式获得额外工具权限 [^F052]。

## 角色 B：PR 评审者（含表单交互）

```bash
github-mcp-server stdio \
  --toolsets=context,repos,pull_requests \
  --features=skills,get_files_raw_patch,mcp_apps_disable_form_deferral
```

- `get_files_raw_patch` 让 `pull_request_read` 的 `get_files` 避免把大 patch 塞进 JSON 转义文本：文本块 0 为省略 `patch` 的文件元数据数组，后续块为 `File: "<filename>"\n<patch>`；现代协议的 `structuredContent` 仍含完整 patch [^F056]。
- `mcp_apps_disable_form_deferral` 保留 MCP Apps 结果视图，但让写工具直接执行而不先弹表单 [^F055]。
- 若客户端要求 JSON 列表响应，可避免 `csv_output`；否则在 Insiders 模式下 `list_` 工具会自动改返回 CSV [^F058]。

## 角色 C：维护者（自定义工具 + 排除高危）

```bash
github-mcp-server stdio \
  --toolsets=context,repos,issues,pull_requests,actions \
  --tools=get_gist \
  --exclude-tools=delete_repository \
  --oauth-scopes=repo,read:org
```

`--tools` 与 toolsets 叠加，`--exclude-tools` 始终压制 inclusion，`--oauth-scopes` 同时收窄令牌授权与可见工具面 [^F017] [^F036]。该组合下的技能目录也会随 `exclude` 与 scope 过滤继续收敛 [^F052]。

## 验证清单

1. 请求 `tools/list`，按角色核对工具数与写工具是否缺席。
2. 请求 `skills/list`，确认只出现该角色可执行的工作流。
3. 检查日志是否有 `failed to fetch token scopes` 告警；若有，scope 过滤处于 fail-open 状态，需复核 [^F033]。

[^F017]: `README.md`「Specifying Individual Tools」「Tool Configuration」。
[^F033]: `docs/scope-filtering.md`「Graceful Degradation」。
[^F036]: `docs/oauth-login.md`「Scope filtering」。
[^F050]: `docs/feature-flags.md`「MCP skills」。
[^F051]: `README.md`「MCP Skills」自动块与 `pkg/skills/catalog/skills/`。
[^F052]: `docs/feature-flags.md`「MCP skills」过滤与权限段。
[^F053]: `docs/feature-flags.md` 技能发现协议段。
[^F055]: `docs/server-configuration.md`「MCP Apps」。
[^F056]: `pkg/github/feature_flags.go` `AllowedFeatureFlags`；`docs/feature-flags.md`「Raw pull request file patches」。
[^F058]: `docs/insiders-features.md`「CSV output for list tools」。
