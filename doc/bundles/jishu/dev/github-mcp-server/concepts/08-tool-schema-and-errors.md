---
type: Concept
title: 类型化 Schema、错误与测试
description: 2026-07-28 协议版本分水岭、typed tool schema 推断、错误上下文传递与 toolsnaps 快照测试
tags: [github-mcp-server, schema, errors, testing, protocol]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 08 类型化 Schema、错误与测试

## 协议版本分水岭：`2026-07-28`

`outputSchema` 与 `structuredContent` 仅在协商的 MCP 协议版本为受支持版本 `2026-07-28` 或更新时暴露；更旧、未知或省略的版本保留原始文本响应，**未知版本不会仅因字符串排序大于 `2026-07-28` 就被当作支持** [^F065]。同一规则适用于 typed 与 untyped 工具，也适用于 `Mcp-Param-*` 头校验与 `io.modelcontextprotocol/files` 扩展 [^F065] [^F066] [^F059]。

这种"显式白名单版本"设计让服务端可以在不破坏旧客户端的前提下演进输出结构：现代客户端拿到与 `structuredContent` 等价的紧凑 DTO 文本，旧客户端则获得逐字节不变的 legacy 文本 [^F065]。

## 类型化工具注册

`pkg/inventory` 通过 `NewTool[In, Out]`（`NewToolWithSchemaOptions`）使用具体 Go 输入/输出类型与 MCP Go SDK 的 `mcp.AddTool` 路径；缺失的 schema 由库存层推断，缓存不可变 schema，并在处理器运行前按缓存输入 schema 校验参数 [^F064]。输入推断解包一层指针，输出指针保留可空 schema；`SchemaEnum.Path` 以点号路径与 `items` 定位枚举，`ValidationInputSchema` 可在声明 schema 之外提供运行时更宽松的校验契约，`Preflight` 在类型解码前处理原始参数与依赖 [^F064]。

默认值在解码前由运行时输入 schema 应用；若某字段省略必须保持省略，可用 `CloneSchemaWithoutDefaults` 派生运行时 schema [^F064]。可用性与授权守卫先于 preflight、归一化与输入校验执行 [^F064]。

## 错误处理双通道

`pkg/errors` 定义 `GitHubAPIError`（REST）与 `GitHubGraphQLError`（GraphQL），工具通过 `NewGitHubAPIErrorResponse` / `NewGitHubGraphQLErrorResponse` 返回 MCP 错误响应，同时把详细错误存入请求 context 供中间件以 `errors.Is` 检查 [^F073]。这一设计绕开了 mcp-go 在请求处理各环节不传递 context 的限制，使远端部署能观测限流、认证失败、404/500 等错误而不在日志中暴露 PII [^F073]。

错误按性质分两类：用户可操作错误（认证失败、限流、404）走失败工具调用；开发者错误（JSON 序列化失败、内部逻辑错误）作为 Go error 向上冒泡 [^F073]。处理器主动返回的结构化状态（如 `issue_write` 在 MCP App 表单待提交时返回 `IsError: true` 与 `status: "awaiting_user_submission"`）与普通 API 错误严格区分，且普通错误不会暴露 SDK 生成的零值 `structuredContent` [^F073]。

## 测试与快照守护

单元测试与 `_test.go` 同目录，倾向内部测试包（不带 `_test` 后缀），使用 testify 断言，`MockHTTPClientWithHandlers` 模拟 REST、`githubv4mock` 模拟 GraphQL [^F074]。每个工具的 JSON schema 由 `toolsnaps` 快照至 `__toolsnaps__/*.snap`；有意修改工具 schema 时用 `UPDATE_TOOLSNAPS=true go test ./...` 更新，在 CI 中缺失快照直接失败 [^F074]。`e2e/` 另存端到端测试，修改全局状态的工具（如标记全部通知已读）以单元测试为主以免副作用 [^F074]。

[^F059]: `docs/feature-flags.md`「Experimental file downloads」。
[^F064]: `docs/typed-tool-schemas.md` 全文。
[^F065]: `docs/error-handling.md`「Typed Tool Results」；`docs/typed-tool-schemas.md` 协议版本段；`README.md`「Tools」开头。
[^F066]: `docs/streamable-http.md`「MCP parameter headers」。
[^F073]: `docs/error-handling.md` 全文。
[^F074]: `docs/testing.md` 全文。
