---
type: Reference
title: 事实台账与核验边界
description: GitHub MCP Server 知识包 F-001~F-080 编号事实台账、来源定位、V 门对抗审查与勘误、未实机验证说明
tags: [github-mcp-server, references, facts, verification, provenance]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 事实台账与核验边界

## 核验方式与边界

- **已核验（官方事实 F-001~F-080）**：全部来自 `github/github-mcp-server` 上游快照 `abadc77`（`main`，2026-12-24）的 `README.md`、`docs/`、`server.json`、`go.mod` 与 Go 源码的只读静态核对，采集于 2026-12-28；来源列标注文件与章节，可逐条回查。
- **未实机验证**：制作环境**未编译 Go 项目、未启动 `stdio` 或 `http` 服务、未调用 GitHub 远程端点**；所有命令、HTTP 头与配置示例摘自官方文档，运行期输出可能随服务器版本变化。静态核对只回答「代码与文档是否支持该说法」，不代表运行结果。
- **动态统计**：工具集（23）、本地工具条目（99）、工具主题分组（22）、内置技能（18）、允许特性标志（17）、Insiders 标志（3）、弃用别名（25）、安装指南（14）均为 `abadc77` 快照的机械统计；Insiders、feature flags 与远程服务端会在运行期增减实际工具面。
- **口径冲突**：F-078 登记治理文档与当前认证能力的差异，本包以 README、认证文档与源码为准。
- **编号纪律**：编号只增不重排，新增事实一律追加末尾；正文引用前须回读台账核对语义。

## 事实台账（F-001~F-080）

| 编号 | 事实 | 来源 | 见 |
|---|---|---|---|
| F-001 | GitHub MCP Server 连接 AI 工具与 GitHub 平台，支持仓库与代码、Issue、PR、Actions 与安全告警操作 | README「Use Cases」 | [00](../concepts/00-introduction.md) |
| F-002 | 上游仓库 `github/github-mcp-server`，Go 1.27.4，MIT，模块路径 `github.com/github/github-mcp-server/v2` | `go.mod`、`README.md`「License」 | [00](../concepts/00-introduction.md) |
| F-003 | 上游快照 `abadc77`（`main`，2026-12-24），778 文件，约 12 MB，浅克隆 `--depth 1` | 本地只读快照实测 | [00](../concepts/00-introduction.md) |
| F-004 | 存在本地（Local）与远程（Remote）两种形态；远程 URL 为 `https://api.githubcopilot.com/mcp/`，以本仓为库构建 | README 双形态章节、`docs/remote-server.md` | [00](../concepts/00-introduction.md) |
| F-005 | 远程额外提供 `create_pull_request_with_copilot`、`get_copilot_space`、`list_copilot_spaces`、`github_support_docs_search` 4 个工具 | README「Additional Tools in Remote GitHub MCP Server」 | [00](../concepts/00-introduction.md) · [03](../concepts/03-toolsets-and-tools.md) |
| F-006 | `server.json` 声明 OCI 包 `ghcr.io/github/github-mcp-server:${VERSION}`（stdio）与 streamable-http 远程端点，预置回调端口 8085 与可选 PAT 注入 | `server.json` | [00](../concepts/00-introduction.md) |
| F-007 | CLI 由 Cobra/Viper 驱动，`GITHUB_` 环境变量前缀、`-`→`_` 替换；PAT 最小 scope 示例含 `repo`、`read:packages`、`read:org` | `cmd/github-mcp-server/main.go` `initConfig()`、README「Token Security Best Practices」 | [01](../concepts/01-quickstart.md) · [02](../concepts/02-authentication.md) · [04](../concepts/04-configuration.md) |
| F-008 | 入口 `cmd/github-mcp-server/main.go` 注册 `stdio` 与 `http` 子命令；`stdio` 组装 `ghmcp.StdioServerConfig` 调用 `ghmcp.RunStdioServer` | `cmd/github-mcp-server/main.go` `stdioCmd.RunE` | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-009 | `http` 子命令组装 `ghhttp.ServerConfig` 调用 `ghhttp.RunHTTPServer`，`--port` 默认 8082 | `cmd/github-mcp-server/main.go` `httpCmd.RunE` | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) · [06](../concepts/06-transports.md) |
| F-010 | 版本元数据解析顺序：显式 release → 显式 source revision → 内嵌 VCS → 已安装主模块版本；无可用则 `dev` 且 stderr 警告 | README「Build from source」 | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-011 | STDIO User-Agent 为 `github-mcp-server/<version>`，括号内保留上游客户端名/版本并转义控制字符、引号、反斜杠与括号 | README「Build from source」 | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-012 | 核心依赖含 `modelcontextprotocol/go-sdk v1.9.1`、`google/go-github/v92`、`shurcooL/githubv4`、`go-chi/chi/v5`、`spf13/cobra`、`viper` | `go.mod` `require` | [00](../concepts/00-introduction.md) |
| F-013 | 构造 REST（go-github v92）、GraphQL（githubv4）、Raw 三类客户端，并解析 REST/Upload/GraphQL/Raw 四类 URL | `internal/ghmcp/server.go` `createGitHubClients` | [00](../concepts/00-introduction.md) |
| F-014 | `BearerAuthTransport` 以 `AllowedHosts` 约束令牌，跨主机重定向不携带凭据 | `internal/ghmcp/server.go` `AllowedHosts` | [00](../concepts/00-introduction.md) |
| F-015 | 本地 stdio REST 客户端启用 `ETagTransport` 条件请求缓存（304 复用）；Raw 客户端不缓存大文件体 | `internal/ghmcp/server.go` `ETagTransport` 注释 | [00](../concepts/00-introduction.md) |
| F-016 | 默认工具集 5 个：`context`、`repos`、`issues`、`pull_requests`、`users`；`--read-only` 仅提供只读工具 | README「default toolset」「Read-Only Mode」 | [01](../concepts/01-quickstart.md) · [03](../concepts/03-toolsets-and-tools.md) · [04](../concepts/04-configuration.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-017 | `--toolsets`/`GITHUB_TOOLSETS` 与 `--tools`/`GITHUB_TOOLS` 支持 CLI 与环境变量，CLI 优先；toolsets 含相关 Resources 与 Prompts | README「Tool Configuration」 | [01](../concepts/01-quickstart.md) · [03](../concepts/03-toolsets-and-tools.md) · [04](../concepts/04-configuration.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-018 | `--tools` 与 toolsets 可叠加；工具名须精确匹配，未知名导致本地服务启动失败 | README「Specifying Individual Tools」「Important Notes」 | [04](../concepts/04-configuration.md) |
| F-019 | 排除工具优先级高于 toolsets 与 `--tools`，列出的工具始终被排除 | `docs/server-configuration.md`「How Configuration Works」 | [04](../concepts/04-configuration.md) |
| F-020 | 只读模式优先级高于其他配置，禁用写工具，即使显式请求 | README「Important Notes」、`docs/server-configuration.md` | [04](../concepts/04-configuration.md) |
| F-021 | README 自动块列出 23 个本地 toolset；元数据字段为 `ID`/`Description`/`Default`/`Icon`，工具继承工具集 Octicon 图标 | README「Available Toolsets」、`pkg/github/tools.go`、`docs/toolsets-and-icons.md` | [03](../concepts/03-toolsets-and-tools.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-022 | README「Tools」自动块按 22 个主题分组列出 99 条本地工具条目 | README 自动块机械统计 | [03](../concepts/03-toolsets-and-tools.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-023 | 远程 `X-MCP-Toolsets` 对未知 toolset 静默忽略，`X-MCP-Tools` 对未知工具报错并阻止启动 | `docs/remote-server.md`「Optional Headers」 | [03](../concepts/03-toolsets-and-tools.md) |
| F-024 | 远程 URL 路径模式：`/`、`/readonly`、`/insiders`、`/x/{toolset}`、`/x/all` 及 `/readonly`、`/insiders` 组合 | `docs/remote-server.md`「URL Path Parameters」 | [01](../concepts/01-quickstart.md) · [04](../concepts/04-configuration.md) |
| F-025 | `X-MCP-Readonly`/`X-MCP-Lockdown`/`X-MCP-Insiders` 的假值为空、`false`、`f`、`no`、`n`、`0`、`off`，其余为真 | `docs/remote-server.md`「Optional Headers」 | [01](../concepts/01-quickstart.md) · [04](../concepts/04-configuration.md) |
| F-026 | `X-MCP-Features` 与 `?features=` 从不合并；头存在即优先，即使为空或全为未知标志；响应按头 vary | `docs/feature-flags.md`「Enabling a flag」 | [04](../concepts/04-configuration.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-027 | PAT、GitHub App 认证、OAuth 登录三者互斥；同时配置报错；三者皆无则报 `authentication required` | `cmd/github-mcp-server/main.go` `stdioCmd.RunE` | [02](../concepts/02-authentication.md) |
| F-028 | 静态 PAT 优先于 OAuth；设置 PAT 时跳过 OAuth 流程 | `docs/oauth-login.md`「Configuration reference」 | [01](../concepts/01-quickstart.md) · [02](../concepts/02-authentication.md) |
| F-029 | Classic PAT（`ghp_`）启动时 HEAD `/user` 读 `X-OAuth-Scopes` 并隐藏缺权限工具；细粒度 PAT 不做此筛选 | `docs/scope-filtering.md`「How It Works」 | [02](../concepts/02-authentication.md) · [05](../concepts/05-scope-and-security.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-030 | 作用域包含关系：`repo` 含 `public_repo`/`security_events`；`admin:org` 含 `write:org` 含 `read:org`；`project` 含 `read:project` | `docs/scope-filtering.md`「Scope Hierarchy」 | [05](../concepts/05-scope-and-security.md) |
| F-031 | 仅需 `repo`/`public_repo` 的只读工具始终可见；GitHub API 不返回 `public_repo` 头 | `docs/scope-filtering.md`「Public Repository Access」 | [05](../concepts/05-scope-and-security.md) |
| F-032 | 细粒度 PAT（`github_pat_`）、GitHub App 安装令牌（`ghs_`）、服务器到服务器令牌跳过工具筛选，由 API 强制权限 | `docs/scope-filtering.md`「PAT vs OAuth Authentication」等节 | [02](../concepts/02-authentication.md) · [05](../concepts/05-scope-and-security.md) |
| F-033 | 范围探测失败（网络/限流）记录 WARN 并继续不筛选 | `docs/scope-filtering.md`「Graceful Degradation」 | [05](../concepts/05-scope-and-security.md) |
| F-034 | 远程 OAuth 使用按需 scope challenge：返回 403 + `WWW-Authenticate`，用户补授权后继续；每个工具有可见性检查与按参数调用检查 | `docs/scope-filtering.md`「Scope Checks」「OAuth Scope Challenges」 | [05](../concepts/05-scope-and-security.md) |
| F-035 | 本地 stdio OAuth 采用 PKCE 授权码流程，官方构建内置 github.com 应用凭据；token 与 refresh token 仅存内存 | `docs/oauth-login.md`「How it works」 | [02](../concepts/02-authentication.md) |
| F-036 | 授权 URL 通道优先级：自动打开浏览器 → URL elicitation → 首个工具响应消息；本地 `--oauth-scopes` 同时收窄令牌与工具清单 | `docs/oauth-login.md`「How it works」「Scope filtering」 | [02](../concepts/02-authentication.md) · [05](../concepts/05-scope-and-security.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-037 | Docker OAuth 需固定端口 8085 且仅发布到 `127.0.0.1:8085:8085`；端口被占直接报错而不降级到设备码流程 | `docs/oauth-login.md`「Running in Docker」 | [02](../concepts/02-authentication.md) |
| F-038 | 无浏览器或可用回调时降级为 GitHub device-code 流程，轮询授权完成 | `docs/oauth-login.md`「Headless and device-code fallback」 | [02](../concepts/02-authentication.md) |
| F-039 | 内置 OAuth 应用仅注册于 github.com；GHES/`ghe.com` 需自带 `--oauth-client-id`；随机端口注册 `http://localhost/callback`，Docker 固定端口注册 `http://localhost:8085/callback` | `docs/oauth-login.md`「Bring your own app」「GitHub Enterprise Server and ghe.com」「Building from source」 | [02](../concepts/02-authentication.md) |
| F-040 | `--gh-host`/`GITHUB_HOST` 设置 GHES（`https://` 前缀）或 `https://<sub>.ghe.com`；非 HTTPS 主机被拒绝，loopback 例外 | README「GitHub Enterprise Server and Enterprise Cloud with data residency」 | [02](../concepts/02-authentication.md) |
| F-041 | GitHub App 认证用 RSA PEM 签短期 JWT 换安装访问令牌并自动刷新；`--app-private-key-path` 优先于 `GITHUB_APP_PRIVATE_KEY` | `docs/github-app-auth.md`「Configuration」「Usage」 | [02](../concepts/02-authentication.md) |
| F-042 | GitHub App 认证无内联私钥 flag（避免 argv 暴露），仅支持 `stdio`，`http` 客户端需自带 `Authorization` 令牌 | `docs/github-app-auth.md` | [02](../concepts/02-authentication.md) |
| F-043 | Lockdown 过滤公共仓库中无 push 权限作者的内容，私有仓库不受影响；明确不是授权边界，不改变底层凭据能力 | README「Lockdown Mode」、`docs/server-configuration.md` | [05](../concepts/05-scope-and-security.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-044 | Lockdown 可信机器人例外为 `github-actions[bot]` 与 `copilot` | README「Lockdown Mode」、`pkg/lockdown/lockdown.go` | [05](../concepts/05-scope-and-security.md) |
| F-045 | Lockdown 下 `issue_read:get` 与 `pull_request_read:get`/`get_diff`/`get_files`/`get_commits` 报错；五类评论/审阅工具过滤内容 | README「Lockdown Mode」工具列表 | [05](../concepts/05-scope-and-security.md) |
| F-046 | `RepoAccessCache` 默认 TTL 20 分钟，按身份 SHA-256 摘要隔离缓存键；REST `GetPermissionLevel` 的 `admin`/`write` 视为有 push 权限 | `pkg/lockdown/lockdown.go` | [05](../concepts/05-scope-and-security.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-047 | HTTP 模式服务端 `--lockdown-mode` 为上限：`X-MCP-Lockdown` 只能启用或重复启用，不能放松服务端设定 | `docs/server-configuration.md`「Lockdown Mode」 | [04](../concepts/04-configuration.md) · [05](../concepts/05-scope-and-security.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-048 | `--repo-access-cache-ttl` 默认 5 分钟，可覆盖 lockdown 缓存 TTL，`0s` 禁用过期 | `cmd/github-mcp-server/main.go`、`pkg/lockdown/lockdown.go` `WithTTL` | [04](../concepts/04-configuration.md) |
| F-049 | 仅当 `cfg.LockdownMode` 为真时构造 `RepoAccessCache` | `internal/ghmcp/server.go` `createGitHubClients` | [04](../concepts/04-configuration.md) |
| F-050 | `--features=skills` 或 Insiders 以 `io.modelcontextprotocol/skills` 扩展替代 server instructions，默认关闭 | `docs/feature-flags.md`「MCP skills」、README「MCP Skills」 | [03](../concepts/03-toolsets-and-tools.md) · [07](../concepts/07-feature-flags.md) |
| F-051 | `pkg/skills/catalog/skills/` 共 18 个内置工作流技能，每条含 USE FOR / NOT FOR 边界 | `README.md`「MCP Skills」自动块与目录清单 | [03](../concepts/03-toolsets-and-tools.md) · [07](../concepts/07-feature-flags.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-052 | 技能目录按 toolsets、显式工具、排除、只读、特性与 token scope 过滤；必需工具齐备才可见；加载技能不授予工具权限 | `docs/feature-flags.md`「MCP skills」 | [03](../concepts/03-toolsets-and-tools.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-053 | 技能通过分页 `skills/list`、`skills/get` 与 `skill://github.com/<name>/SKILL.md` 发现；清单含字节长度与 SHA-256 摘要 | `docs/feature-flags.md`「MCP skills」 | [03](../concepts/03-toolsets-and-tools.md) |
| F-054 | MCP Apps 默认启用，经 `_meta.ui` 向声明 `io.modelcontextprotocol/ui` 的客户端提供 `get_me`、`issue_write`、`create_pull_request`、`update_pull_request` 结果视图 | `docs/server-configuration.md`「MCP Apps」 | [07](../concepts/07-feature-flags.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-055 | `mcp_apps_disable_form_deferral` 保留 MCP Apps 结果视图，使写工具直接执行而不先弹表单 | `docs/server-configuration.md`「MCP Apps」 | [07](../concepts/07-feature-flags.md) |
| F-056 | `AllowedFeatureFlags` 共 17 项用户可选；`InsidersFeatureFlags` 共 3 项（`csv_output`、`issue_dependencies`、`skills`）；`get_files_raw_patch` 改变 `pull_request_read:get_files` 输出形态 | `pkg/github/feature_flags.go`、`docs/feature-flags.md`「Raw pull request file patches」 | [07](../concepts/07-feature-flags.md) |
| F-057 | Insiders 是元标志，启动时展开为具体标志；`pkg/github` 禁止直接读 `InsidersMode`（`TestGitHubPackageDoesNotReadInsidersMode` 守卫）；解析顺序为允许集过滤→Insiders 并集→远程 feature manager 回退 | `docs/insiders-features.md`「How feature flags are resolved」、`pkg/github/feature_flags.go` | [07](../concepts/07-feature-flags.md) |
| F-058 | `csv_output` 使默认工具集中 `list_` 开头工具返回 CSV：嵌套点号展开、数组分号拼接、`body` 空白归一、元数据以 `#` 前缀；客户端可显式 opt-in | `docs/insiders-features.md`「CSV output for list tools」 | [07](../concepts/07-feature-flags.md) |
| F-059 | `files_extension` 使用草稿 `io.modelcontextprotocol/files`，要求 MCP `2026-07-28`+ 与逐调用下载能力；公开 github.com 仓返回 commit-pinned 匿名 raw URL，拒绝重定向 | `docs/feature-flags.md`「Experimental file downloads」 | [07](../concepts/07-feature-flags.md) · [08](../concepts/08-tool-schema-and-errors.md) |
| F-060 | `disable_embedded_resources` 让 `get_file_contents` 文本文件返回 `TextContent`、图片返回 `ImageContent`，其他二进制保持嵌入资源 | `docs/feature-flags.md`「`get_file_contents` without embedded resources」 | [07](../concepts/07-feature-flags.md) |
| F-061 | `search_code_retry_408` 对 HTTP 408 重试一次，延迟 100 ms；其他状态码不重试 | `docs/feature-flags.md`「`search_code` timeout retry」 | [07](../concepts/07-feature-flags.md) |
| F-062 | `pkg/inventory` 统一管线：工具集元数据、弃用别名、只读过滤、工具集/单工具/排除过滤、特性规则与 token scope 过滤 | `internal/ghmcp/server.go` `NewInventory` 链、`pkg/inventory/` | [03](../concepts/03-toolsets-and-tools.md) |
| F-063 | `DeprecatedToolAliases` 静默解析旧工具名为新规范名，共 25 条映射（多为 Actions 与 Projects 合并） | `docs/tool-renaming.md`「Current Deprecations」 | [03](../concepts/03-toolsets-and-tools.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-064 | 类型化工具 `NewTool[In, Out]` 推断 schema、缓存不可变 schema、解码前应用默认值；`ValidationInputSchema` 与 `Preflight` 分离声明契约与运行时校验 | `docs/typed-tool-schemas.md` | [08](../concepts/08-tool-schema-and-errors.md) |
| F-065 | `outputSchema` 与 `structuredContent` 仅在协商受支持协议版本 `2026-07-28`+ 暴露；未知版本按 legacy 处理，不因排序更大即判支持 | `docs/error-handling.md`「Typed Tool Results」、`docs/typed-tool-schemas.md` | [06](../concepts/06-transports.md) · [08](../concepts/08-tool-schema-and-errors.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-066 | 协议 `2026-07-28`+ 在 Streamable HTTP 边界校验 `Mcp-Method`、`Mcp-Name` 与 `Mcp-Param-*`；`owner`/`repo` 标注 `x-mcp-header`，不匹配返回 HTTP 400 + JSON-RPC `-32020` | `docs/streamable-http.md`「MCP parameter headers」 | [06](../concepts/06-transports.md) · [08](../concepts/08-tool-schema-and-errors.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-067 | `/icons/` 免鉴权，内容哈希 URL 带 `max-age=31536000, immutable` 与强 ETag/304；旧哈希返回当前图并标 `no-cache`；网关须透传缓存头 | `docs/streamable-http.md` 图标缓存段 | [06](../concepts/06-transports.md) |
| F-068 | `--base-url`/`--base-path` 构造 OAuth 资源元数据与图标 URL；`--trust-proxy-headers` 仅可信代理启用，设 `--base-url` 时不生效 | `docs/streamable-http.md`「Behind a Trusted Proxy」 | [06](../concepts/06-transports.md) |
| F-069 | HTTP 服务是 OAuth 受保护资源而非授权服务器，提供 `/.well-known/oauth-protected-resource`；`delete_repo` 等高风险 scope 不在默认集合 | `docs/streamable-http.md`「With OAuth Metadata Discovery」 | [06](../concepts/06-transports.md) |
| F-070 | GHES 不原生支持 MCP OAuth 所需 RFC 8414 / RFC 7591 / PKCE，需另部署 OAuth 代理并以 `--authorization-server` 宣告；该参数不改变令牌校验或 API 主机 | `docs/streamable-http.md`「With an OAuth Proxy」 | [06](../concepts/06-transports.md) |
| F-071 | HTTP 模式暴露多轮 elicitation 变更工具需 32 字节标准 Base64 `GITHUB_MCP_SERVER_MRTR_STATE_KEY`；缺省不暴露、格式错误拒绝启动、集群副本须同密钥 | `docs/streamable-http.md`「Multi-round-trip mutations」 | [06](../concepts/06-transports.md) |
| F-072 | `--log-tool-calls` 默认关闭，仅记录工具名、耗时与结果，不记录参数、结果、token 或错误消息 | `docs/server-configuration.md`「Tool Call Logging」、`docs/streamable-http.md` | [04](../concepts/04-configuration.md) |
| F-073 | `GitHubAPIError`/`GitHubGraphQLError` 存入 context 供中间件检查并返回 MCP 错误响应；用户可操作错误与开发者错误分离；表单待提交状态与普通错误区分 | `docs/error-handling.md` | [08](../concepts/08-tool-schema-and-errors.md) |
| F-074 | 单元测试与实现同目录、testify 断言、REST/GraphQL 模拟、`toolsnaps` 工具 schema 快照（CI 强制提交，更新用 `UPDATE_TOOLSNAPS=true`） | `docs/testing.md` | [08](../concepts/08-tool-schema-and-errors.md) |
| F-075 | 六类企业控制面：MCP servers in Copilot、Editor Preview、OAuth App 访问策略、GitHub App 安装、PAT 策略、SSO 叠加；文档建议令牌最长 90 天 | `docs/policies-and-governance.md`「Control Mechanisms」「Security Best Practices」 | [09](../concepts/09-governance.md) |
| F-076 | 安全原则：所有操作需认证、授权由 GitHub 原生权限模型执行、HTTPS 传输、受 API 限流约束、底层 API 调用进入标准审计日志 | `docs/policies-and-governance.md`「Security Principles for Both Modes」 | [05](../concepts/05-scope-and-security.md) · [09](../concepts/09-governance.md) · [10](../concepts/10-insights-and-patterns.md) |
| F-077 | 当前限制：缺少单一企业/组织级总开关；缺少 MCP 专用审计日志（实时连接列表、按工具/宿主看板、逐动作审计） | `docs/policies-and-governance.md`「Current Limitations」 | [09](../concepts/09-governance.md) |
| F-078 | `docs/policies-and-governance.md`（标注 2025-07）称本地需 PAT；同快照 README、`docs/oauth-login.md`、`docs/github-app-auth.md` 与 `main.go` 表明本地支持 PAT/OAuth/App 三种认证 | 跨文件静态比对；对抗审查采纳项 V-6 | [09](../concepts/09-governance.md) |
| F-079 | `docs/installation-guides/` 共 14 份宿主安装指南（VS Code、Claude Code、Cursor、Gemini CLI、OpenCode、Windsurf、Zed 等） | `docs/installation-guides/` 目录清单 | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-080 | 导出 Go API 当前视为不稳定，可能发生破坏性变更 | README「Library Usage」 | [00](../concepts/00-introduction.md) |

## 台账计数对账

| 项 | 值 |
|---|---|
| 事实编号区间 | F-001~F-080（连续 80 条，无重号断号） |
| 本文台账行数 | 80 |
| 正文已引用 | 80 条全部在 `concepts/` 与 `examples/` 至少一处引用 |

## V 门对抗审查记录（四视角）

| 编号 | 视角 | 攻击点 | 处置 |
|---|---|---|---|
| V-1 | 魔鬼代言人 | 「99 条工具」若被当作全量会漏掉远程 4 个工具及 Insiders/flags 动态工具面 | 采纳：F-005/F-022 区分本地与远程；首页与台账声明动态性 |
| V-2 | 魔鬼代言人 | 远程未知 toolset 静默忽略、本地未知工具启动失败，两端不可混写 | 采纳：F-018/F-023 分列，03/04 显式对照 |
| V-3 | 新人 | Docker OAuth 为何必须固定 8085 且不能降级设备码 | 采纳：02 与示例详解固定端口两条安全性质 |
| V-4 | 老板 | 企业治理是否有单一总开关与 MCP 专用审计 | 采纳：09 单列 F-077 当前限制 |
| V-5 | 未来 | 协议版本白名单、Skills、MCP Apps 均处演进期 | 采纳：`stale_after: 2027-06-30`；首页与台账声明未实机验证 |
| V-6 | 完整性 | 治理文档「本地需 PAT」与当前认证文档、源码冲突 | 采纳：登记 F-078 并在 09 给出「以 README 与源码为准」口径 |

## 本包新增的解读性内容（非官方原话）

- [10 洞察与可迁移模式](../concepts/10-insights-and-patterns.md) 的 I-01~I-05 与 P-1~P-5 为作者基于台账事实的抽象，文中已标明。
- 所有示例配置为本包按官方文档组合编写的演练模板，未实机运行。

## 相关文档

- [信源索引](index.md)
- [上游文档与源码地图](official-docs-map.md)
- [CLI 参数、环境变量与 HTTP 头速查](cli-and-headers-cheatsheet.md)
