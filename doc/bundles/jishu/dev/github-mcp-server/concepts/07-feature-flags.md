---
type: Concept
title: 特性标志与 Insiders
description: 17 个允许标志与 3 个 Insiders 标志、解析顺序、CSV 输出、Skills 扩展、MCP Apps 与实验性文件下载
tags: [github-mcp-server, feature-flags, insiders, skills, mcp-apps]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 07 特性标志与 Insiders

## 两组独立集合

`pkg/github/feature_flags.go` 定义 `AllowedFeatureFlags`（17 个用户可经 `--features`、`GITHUB_FEATURES`、`X-MCP-Features` 或 `?features=` 开启的标志）与 `InsidersFeatureFlags`（3 个：`csv_output`、`issue_dependencies`、`skills`）[^F056]。两组刻意独立：只在允许集内的标志需显式 opt-in；insiders 展开不二次校验允许集，可触达服务端控制的内部标志 [^F057]。

`insiders` 是元标志，启动时展开为具体标志；此后所有代码路径只依赖具体标志，`pkg/github` 禁止直接读取 `InsidersMode`，由 `TestGitHubPackageDoesNotReadInsidersMode` 守护测试强制 [^F057]。解析顺序为：用户输入 → 允许集过滤（未知静默丢弃）→ Insiders 并集 → 仅远程的服务端 feature manager 回退 [^F057]。

## 有代表性的标志

| 标志 | 作用 | 默认/Insiders |
|---|---|---|
| `csv_output` | 默认工具集中 `list_` 开头工具改返回 CSV | Insiders 自动开启 [^F058] |
| `skills` | 以 MCP Skills 目录替代 server instructions | Insiders 自动开启 [^F050] |
| `issue_dependencies` | 暴露 `issue_dependency_read` / `issue_dependency_write` | Insiders 自动开启 [^F056] |
| `mcp_apps_disable_form_deferral` | 保留 MCP Apps 结果视图，写工具直接执行不先弹表单 | 显式 opt-in [^F055] |
| `files_extension` | 草稿 `io.modelcontextprotocol/files` 匿名 raw 下载 | 显式 opt-in，Insiders 不开 [^F059] |
| `disable_embedded_resources` | `get_file_contents` 文本/图片改为普通 MCP 内容块 | 显式 opt-in [^F060] |
| `search_code_retry_408` | 对 HTTP 408 重试一次，延迟 100 ms | 显式 opt-in [^F061] |

## CSV、Skills 与 MCP Apps

`csv_output` 仅影响默认工具集且名称以 `list_` 开头的工具；嵌套对象展开为 `user.login` 形式，数组用 `;` 拼接单元格，`body` 归一化为空白以减少上下文；`pageInfo.*` 与 `totalCount` 等元数据以 `#` 前缀行置于 CSV 行前 [^F058]。该标志改变响应形态，依赖 JSON 列表的客户端应避免启用 [^F058]。

`skills` 与 MCP Apps 是当前"工具面收拢"的两条主线：前者用 18 个按连接工具过滤的工作流技能替代静态 server instructions [^F050] [^F051]；后者默认启用，通过 `_meta.ui` 向声明 `io.modelcontextprotocol/ui` 能力的客户端提供 `get_me`、`issue_write`、`create_pull_request`、`update_pull_request` 的富表单与结果视图 [^F054]。

`files_extension` 要求 MCP `2026-07-28` 及之后且客户端在每次调用声明下载能力；仅对 github.com 公开仓库返回 commit-pinned 匿名 raw URL，私有仓库、企业版与无能力客户端维持原行为，且拒绝重定向、不支持上传与认证私有下载 [^F059]。

[^F050]: `docs/feature-flags.md`「MCP skills」；`docs/insiders-features.md`「Skills instead of server instructions」。
[^F051]: `README.md`「MCP Skills」自动块与 `pkg/skills/catalog/skills/`。
[^F054]: `docs/server-configuration.md`「MCP Apps」。
[^F055]: `docs/server-configuration.md`「MCP Apps」`mcp_apps_disable_form_deferral`。
[^F056]: `pkg/github/feature_flags.go` `AllowedFeatureFlags`（17 项）与 `InsidersFeatureFlags`（3 项）；`docs/insiders-features.md`。
[^F057]: `docs/insiders-features.md`「How feature flags are resolved」；`pkg/github/feature_flags.go` `ResolveFeatureFlags`。
[^F058]: `docs/insiders-features.md`「CSV output for list tools」。
[^F059]: `docs/feature-flags.md`「Experimental file downloads」。
[^F060]: `docs/feature-flags.md`「`get_file_contents` without embedded resources」。
[^F061]: `docs/feature-flags.md`「`search_code` timeout retry」。
