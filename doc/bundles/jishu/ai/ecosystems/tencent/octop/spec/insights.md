---
type: spec-insights
title: Octop 架构洞察
---

# Octop 架构洞察

> I阶段产出：基于 F-001~F-133 源码事实提炼的架构洞察。

## I-01：Greenfield 延迟绑定——首次启动不打开数据库

**陈述**：OctopServer 在全新 SQLite 安装时故意延迟打开控制面数据库，先以"无 DB"状态启动 HTTP 服务，等 setup wizard 通过 `/setup/database` 选择后端后再调用 `bind_control_plane()` 热绑定。

**证据**：F-035（`start()` 中 `should_defer_control_plane_db` 判断为 True 时仅生成 wizard 密码后返回，services/app_runtime 均为 None）、F-036（`bind_control_plane()` 幂等绑定 DB 并 boot runtime）、F-099（`should_defer_control_plane_db` 仅对无 DB 文件、无 PG 配置、无 `OCTOP_DATABASE_*` 环境变量的全新 SQLite 返回 True）、F-033（`AppRuntime.replace_services` 支持运行时热交换 SharedServices）。

**反常识**：多数自托管应用在启动时即打开数据库并迁移 schema；Octop 反其道而行——HTTP 层先活起来，让用户通过浏览器向导完成数据库选型（SQLite vs PostgreSQL），再热绑定运行时。这意味着 FastAPI 路由必须能处理 `server.services is None` 的"未绑定"状态，setup lockdown 中间件在此期间封锁非 setup 路由。

**行动**：理解 `database_bound` 属性和 setup lockdown 中间件的协作；新增路由时须考虑 services 可能为 None 的窗口期；二次开发若需在启动时访问 DB，应挂在 `_boot_runtime` 之后而非 `start()` 早期。

## I-02：组合根独占——launch.py 是唯一同时接触 infra 与 api 的模块

**陈述**：架构通过严格的依赖方向禁令（dashboard→api→infra→utils）保证领域层不感知传输层，`launch.py` 作为唯一的组合根（composition root）同时导入 `OctopServer` 和 `build_app`，将二者在 uvicorn 进程中装配。

**证据**：F-029（launch.py 同时导入 `infra/server` 和 `api/app`）、F-128（依赖流向内）、F-129（硬禁令：infra 不得导入 api/cli/launch；api 不得导入 cli/launch；cli 不得导入 api）、F-130（只有 launch.py 可同时导入二者）、F-108（`build_app(server)` 接收已启动的 OctopServer 实例而非自己构造）。

**反常识**：许多 FastAPI 项目在 app 工厂内部直接初始化数据库连接和业务服务；Octop 的 `build_app` 只接收一个已构造好的 `OctopServer`，自身不做任何领域初始化。这使得同一 OctopServer 可以被 CLI embedded 模式（`octop acp`、`chats repl`）独立启动，无需经过 HTTP 层。

**行动**：新增领域服务时在 `infra/` 中实现并在 `_boot_runtime` 中装配；新增 HTTP 路由时只做"校验→调用 infra→映射错误"；不要在 router 中 import repos 或构造服务。

## I-03：外部 Harness 三件套委托——Octop 自身不实现 Agent 运行时

**陈述**：Octop 的核心 AI 能力（Agent 执行、IM 网关、记忆、浏览器）全部委托给腾讯内部的外部包 `orcakit-harness-agent`、`harness-gateway`、`harness-memory`、`harness-browser`，Octop 自身只做编排、持久化、多租户和 HTTP/CLI 适配。

**证据**：F-007（核心依赖包含四个 harness 包）、F-052（AgentManager 从 `harness_agent` 导入 HarnessAgent/HarnessAgentConfig/HarnessAgentManager/SecurityPolicy）、F-074（Gateway 从 `harness_gateway` 导入 ChannelManager/ChannelKind/ChannelSubject）、F-056（AgentManager.boot 构造 HarnessAgentManager 并将 agents 注册进去）、F-079（Gateway.boot 构造 harness_gateway ChannelManager）、F-068（MCP 工具通过 `harness_agent.mcp.aload_mcp_tools` 加载）。

**反常识**：名为"AI assistant"的 Octop 并不包含模型调用、工具执行、对话图编排等核心 AI 逻辑——这些在 harness-agent（基于 LangGraph）中。Octop 的代码量集中在多用户管理、CRUD、IM 通道注册、配置持久化、setup wizard、TLS/备份等"平台外壳"。这使得 Octop 可以独立于 AI 运行时演进，但也意味着脱离 harness 包 Octop 无法独立运行。

**行动**：文档中只描述 Octop 如何调用 harness 包的公共 API，不虚构其内部实现；调试 AI 行为需查看 harness-agent 源码；升级 harness 包版本时关注 `HarnessAgentConfig` 字段变化（F-080 的 `_HARNESS_AGENT_CONFIG_FIELDS` 反射机制即为此设计）。

## I-04：CLI 延迟加载 + 三层传输——20 个子命令零启动成本

**陈述**：CLI 使用 `_LazyCLI`  click.Group 在调用时才 import 命令模块，且每个子命令根据需求选择 Offline（直读本地 SQLite）、Embedded（进程内启动 OctopServer）或 External（直接 OS 调用）三种传输层之一，避免无谓的服务器启动。

**证据**：F-114（_LazyCLI.get_command 通过 importlib 按需导入）、F-116（20 个命令在 COMMANDS 字典中注册为模块路径元组）、F-120（三层传输定义）、F-117（UTF-8 stdio 强制处理 Windows GBK 兼容）、F-125（`octop acp` 启动独立 OctopServer 而不依赖 `octop run`）。

**反常识**：典型 Click 应用在根 group 加载时导入所有子命令模块，即使执行 `octop version` 也要加载整个依赖树；Octop 的 lazy registry 使 `--help` 和 version 几乎瞬时返回。更关键的是三层传输设计——`octop agent list` 直接读 SQLite 文件，`octop chats send` 在进程内启动完整 OctopServer，`octop models ollama-pull` 直接调用本地 Ollama HTTP——同一 CLI 工具根据操作语义选择最经济的执行路径。

**行动**：新增 CLI 命令时在 registry.py 注册元组而非直接 import；根据命令是否需要运行时选择 transport 层；Offline 命令不得构造 OctopServer；Embedded 命令须确保正确 shutdown。

## I-05：单进程多 Agent + 有界并行热重载

**陈述**：Octop 采用单进程 asyncio 模型承载所有用户和 Agent，AgentManager 在进程内维护所有 HarnessAgent 实例；配置变更（provider/model/tool guard）触发有界并行热重载（并发上限 6），无需重启进程。

**证据**：F-037（_boot_runtime 在单个 asyncio 事件循环中构造所有运行时单例）、F-066（`_PROVIDER_RELOAD_CONCURRENCY = 6`，`on_provider_changed` 使用 asyncio.Semaphore 并行 reload）、F-057/F-060（Agent 启停均在进程内通过 harness_manager 完成）、F-067（三种热重载粒度：单 agent、全部 agent、仅 harness 侧重建）、F-083（Cron 投递在同一进程内通过 agent_manager.stream 执行）。

**反常识**：多用户 AI 平台常采用每用户/每 Agent 独立进程或容器隔离；Octop 选择单进程多租户——所有 Agent 共享同一个 asyncio 事件循环和 HarnessAgentManager。这降低了部署复杂度（无需编排器），但要求 Agent 间通过 harness 的安全策略（SecurityPolicy）和工具审批（guardrails）隔离，而非 OS 级隔离。热重载的有界并行设计避免了 provider 变更时同时重建数十个 Agent 导致的资源尖峰。

**行动**：不在 async 路径中做阻塞 I/O（F-131 禁止 blocking I/O）；理解 `asyncio.Lock` 在 AgentManager 中的保护范围；新增全局配置变更时通过 `on_provider_changed` 模式计算影响集合并有界重载，而非全量重启。

---

# 第二轮洞察：v1.0.2b5（基于 F-134~F-592）

> 2026-10-04 第二轮 I 阶段产出：基于 tag v1.0.2b5（commit e473dd3c）459 条增量事实提炼，承接 I-01~I-05（v0.9.25）。凡新旧轮命名/计数冲突，以本轮为准。

## I-06：品牌独立——harness 四包全面更名 octop-* 与旧名兼容层

**陈述**：1.0.2b3 起运行时依赖从 orcakit/harness 系四包切换为独立品牌的 `octop-harness`/`octop-gateway`/`octop-memory`/`octop-browser` 1.0.0；仓库内对旧包名的依赖声明零残留，但代码侧保留 legacy import 修复与 extras 兼容别名。

**证据**：F-136（四包逐字约束 octop-*>=1.0.0，对 pyproject.toml 与 uv.lock grep 旧名命中数 = 0）、F-141（uv.lock 钉扎 octop-harness 1.0.0 及其 14 个传递依赖）、F-149（1.0.2b3 CHANGELOG 逐字"运行时依赖切换为 octop-harness / octop-gateway / octop-memory / octop-browser 1.0.0"）、F-150（1.0.2b5 修复项含"旧插件 `harness_agent` 导入"）、F-231~F-236（plugins/legacy_imports.py 提供旧模块名导入桥）、F-138（`browser` extras 保留并注释 "Kept for backward compatibility"）。

**反常识**：更名通常是"一刀切"的破坏性发布；Octop 在包依赖层面彻底切换（grep 零残留），却在插件导入面保留 legacy shim 并专发 beta 修复旧插件导入——品牌独立与生态兼容被拆成两个独立时间点处理。这说明插件作者直接 import 内部模块名构成了事实上的公共 API，官方不能假设插件只走声明式清单。

**行动**：二次开发只 import octop-* 新包名；排查遗留集成时 grep `harness_agent|harness_gateway|orcakit` 定位 legacy 路径；评估插件市场上架规则时应禁止裸 import 内部包，改走声明式 plugin.yaml + ctx API。

## I-07：装配序列膨胀至 17 步——热绑定面出现"不可逆服务"

**陈述**：v1.0.2b5 的 `AppRuntime` 从 5 单例扩到 8 字段（新增 trajectory_service、history_archive、bridge_manager），`_boot_runtime` 装配序列扩到 17 步；其中 history_v2 归档库一旦绑定，`replace_services` 直接抛错拒绝热交换，要求重启进程。

**证据**：F-163（AppRuntime 8 字段逐字，docstring "Live singletons — constructed after boot"）、F-168（`_boot_runtime` 磁盘顺序 17 步：browser idle→AgentManager→TrajectoryStore/LiveBus→HistoryArchive 条件替换→Gateway→slash meta→Cron→TLS job→backup job→HITL/team processor→proactive→registry.boot/UserManager→BridgeManager→AppRuntime→resume index jobs→bridge auto-resume）、F-169（history v2 三触发条件 `history_v2_enabled or archive_path.exists() or .required.exists()`，非 sqlite 控制面抛 ValueError）、F-164（`replace_services` 首行检查 `history_archive is not None` 即 raise "Restart the server to rebind a database with versioned history"）、F-170（BridgeManager 在序列尾部装配并消费 public_base_url）、F-171（stop 按依赖逆序关闭，history_archive.store 单独 close）。

**反常识**：I-01 记录的 greenfield 延迟绑定曾让全部服务都可热交换；v1 主动收缩了这一能力——SQLite 归档库连接与长连接桥接隧道成为"不可逆服务"。架构不是单调向更灵活演进：当新子系统的资源句柄无法安全迁移时，显式 fail-fast（抛错要求重启）比维持半失效的热切换更可靠。17 步顺序耦合也意味着单进程组合根正在逼近可维护性上限。

**行动**：新增运行时服务必须同时登记 boot 步骤与 stop 逆序位置；文档须注明开启 history_v2 后变更数据库需重启；二次开发大功能前评估是否应拆出独立进程（bridge 已具备跨进程隧道先例）。

## I-08：连接器即 MCP 工具——25 连接器三模式统一网关

**陈述**：连接器子系统把所有外部 SaaS/CLI 能力统一建模为 MCP 工具：`ConnectorCatalog` 登记 25 个连接器，支持 remote/gateway/internal 三种 McpMode、8 种 AuthKind、7 类 ConnectorCategory；gateway 模式下 13 个进程内适配器把飞书 CLI、腾讯系网页服务等包装为标准 MCP 工具，经内部 HTTP 路径暴露。

**证据**：F-276~F-294（`_CATALOG` 25 项；mcp_mode 分布 gateway 13/internal 1（qcc）/remote 11；AuthKind 8、ConnectorCategory 7；凭证 Fernet 键 `connector_fernet`）、F-295~F-299（oauth/ 实现 OAuth2 PKCE、DCR 动态客户端注册、RFC9728 保护元数据）、F-300~F-305（gateway 注册表、MCP 协议版本字面 `2024-11-05`、内部路径模板 `/api/internal/mcp/{gateway_kind}/{instance_id}`、CLI 指纹/安装目录管理）、F-306~F-315（13 个适配器实测工具面：tencent_ima 14 工具、qq_music 5、yuandian 5、qq_mail 3、weknora 3、baidu_map 3 等）、F-382~F-383（企查查五类 Server/6 精选工具的官方文档口径）。

**反常识**：常见做法为每个 SaaS 写一套独立 HTTP client + 独立配置页；Octop 反其道把"调外部 API"与"MCP 工具调用"收敛为同一件事——连只能通过本机 CLI 访问的服务（飞书 CLI、企微 CLI）都经适配器翻译成 MCP 工具，Agent 侧无需感知凭证/协议差异。代价是连接器目录与适配器注册表成为单点扩张面（25 项/13 适配器均为手工登记）。

**行动**：新增集成先判模式（标准 MCP 服务器→remote；需本机 CLI/网页态→gateway 适配器；内置特殊服务→internal）；凭证一律走 Fernet 加密与 OAuth registry，禁止在适配器内自管 token；适配器工具面必须可经 catalog 枚举，不得隐式注入。

## I-09：零外部依赖 RAG——每库一个 SQLite + 全表内存余弦

**陈述**：知识库不使用向量数据库：每个知识库在 `knowledge_dir/{kb_id}/index.sqlite` 独立存放，chunks 表 6 列，embedding 以 float32 字节串存储，检索时 struct.pack 解包后全表内存算余弦；用一组硬上限约束规模（100 文档/库、20 库/用户、max_documents 10000、top-k 1-20 默认 8、并发 2、嵌入批 20）。

**证据**：F-316~F-328（物理布局、chunks 六列 chunk_id/doc_id/ordinal/text/embedding/meta_json、22 个支持扩展名、chunk 800/overlap 120、三级上限、工具名 `search_knowledge`、引用注入标记字面 `<!--octop-kb-citations:...-->`、UTF-8 失败回退 GB18030、OCR 走可选依赖 `knowledge-ocr`）、F-226 区段（KnowledgeSearchHintMiddleware 装配于 agents 中间件链，位于 `knowledge/hint.py:93`）。

**反常识**：项目已支持 PostgreSQL（README 声明 pgvector 服务 agent memory），知识库却坚持每库独立 SQLite 文件 + 全量内存扫描——在"向量库是 RAG 标配"的共识下选择了零额外服务、零扩展安装、可整库备份/删除（文件即库）的方案。可行性完全建立在硬上限上：100 文档 × 800 字 ≈ 数万 chunk 的内存余弦在单进程内可接受，超过规模即不是目标场景。

**行动**：文档必须明确规模天花板，企业语料需外接 MCP RAG 连接器；调参只在 top-k（≤20）/并发度边界内；新增文档解析器同步登记扩展名与 MIME 映射；引用标记是前端渲染归因的唯一契约，不得改名。

## I-10：团队主持人靠"剥权"隔离——5 工具与 45 秒空闲等待

**陈述**：Teams 把主持人（host）实现为工具面最窄的特殊 agent：kind="team"、模板 "team-host"、成员 ≥2，host 仅允许 5 个协调/只读工具（agent_list/ask_agent/memory_search/memory_get/current_time），空闲等待 `_HOST_IDLE_WAIT_SEC=45.0` 秒后收尾。

**证据**：F-215（`TEAM_MIN_MEMBERS=2`）、F-216（`HOST_TOOLS_ALLOWED` 5 键逐字与 45.0 秒常量）、F-217~F-223（teams/service.py 派工改写、team_manager、jobs.py 异步收尾、welcome.py 迎新消息、成员回复同步 IM）、F-224~F-230（8 个显式中间件 TokenQuota/Reasoning/KnowledgeSearchHint/BrowserProfile/BinaryReadGuard/WorkspaceImage/ThreadArtifacts/OctopUiOffload 的能力注入链）。

**反常识**：直觉上"编排者需要更大权限"（能调度所有成员就应能调用所有工具）；Octop 的 host 反向裁剪到只剩"问人、查记忆、看时间"——主持人无法直接执行任何业务工具，协作产出必须经成员 agent 完成。隔离不靠沙箱而靠工具清单剥夺：host 被攻陷或 prompt injection 后的爆炸半径天然被 5 个只读/协调工具封死。

**行动**：自定义团队模板不得为 host 增加执行类工具；跨 agent 通信只走 ask_agent/memory_*；团队类问题排查先查 45 秒收尾 job 与主持人改写日志。

## I-11：跨 Octop 联邦——影子 ID + 28 子路径白名单 + SSRF 黑名单的受限隧道

**陈述**：1.0.2b5 新增的 Octop↔Octop 桥接不提供通用代理：经 ASGI 内部隧道（基址 `http://bridge.local`、120s）+ Fernet 对等鉴权（键 `bridge_fernet`）+ 协议版本握手，远端能力按 `_AGENT_RESOURCE` 白名单逐项开放，本地侧以影子 ID 键映射隔离远端 agent/会话标识。

**证据**：F-384（自动重连 5 次、退避序列 (2,4,8,16,30) 秒）、F-385~F-389（WS 帧超时 open 20s/hello ack 20s/入站 hello 30s/turn 600s、关闭码 4000×2、4002 协议不符、4003）、F-395/F-396（ids.py 中 `_TUNNEL_AGENT_ID_KEYS` 6 键+2 列表键、`_TUNNEL_URL_KEYS` 6 键的影子映射）、F-397（tunnel_policy.py 白名单实测 28 子路径 9+9+10；SSRF 黑名单覆盖 169.254/fe80/::ffff:169.254 link-local 网段）、F-401（Fernet 键 `bridge_fernet` 字面值与各超时）、F-170（BridgeManager 在 _boot_runtime 尾部装配）。

**反常识**："连另一台 Octop 用专家"最直白的实现是 HTTP 反向代理或 VPN；本方案在服务内部起 ASGI 隧道、对每个 URL 子路径白名单校验、对每个 ID 做影子重写——默认拒绝一切，仅放行枚举的 28 个 agent 资源。link-local 黑名单显示对云元数据端点 SSRF 的显式防御。联邦的信任模型是"单资源授权"而非"主机互信"。

**行动**：桥接排障按关闭码分流（4000 握手缺字段/4002 版本/4003 拒绝）；新增需要跨联的 agent 资源必须同步登记白名单与影子 ID 键；部署文档须强调 advertise base URL 的正确推导（public_base_url_from_config）。

## I-12：history v2 内容寻址归档——6 表 3 索引、digest 去重与 50 轮热窗

**陈述**：版本化历史用独立 SQLite 库分层存储：archive_meta/segments/turns/bodies/documents/body_refs 6 表 3 索引，正文入 bodies 按内容寻址（body keys 7 个、digest 字段），turns 经 body_refs 引用正文，TrajectoryKind 枚举 7 种轨迹；热会话仅保留 `TRAJECTORY_RETENTION_USER_TURNS=50` 轮。

**证据**：F-169（独立 history_v2.sqlite 与三触发条件）、F-164（绑定后拒绝热重绑）、F-425（TrajectoryKind 7 值逐字）、F-426（TrajectoryEvent 11 字段）、F-429（6 表 3 索引实测、文本块 1024）、F-430（body keys 7 与 digest/body_refs 机制）、F-438/F-439（忽略事件类型 10 个、TrajectoryMetrics 10 字段）、F-425~440 区段（projector 投影、live 总线、metrics 聚合、reader/legacy 兼容读取）。

**反常识**：归档系统常见做法是给主库表加 archived 标志或整库 dump；v2 把"正文"与"事件结构"拆表并对正文做内容寻址去重（同内容多轮次只存一份），再以 50 轮热窗把冷数据驱逐出 agent memory——这是对象存储式设计思路下沉到 SQLite 本地文件。代价是归档库成为 I-07 所述的不可逆服务，且只支持 SQLite 控制面。

**行动**：历史取证读 projector/reader 视图而非直接 join 表；容量评估按 bodies 去重后体量；备份/恢复流程必须包含独立 history_v2.sqlite 文件（已纳入备份六内容）。

## I-13：插件扩展"开放三 API、官方只用一 API"的治理取舍

**陈述**：插件 ctx 暴露 tool/skills/middleware 三类注册 API，但内置 26 个 bundled 插件全部 kind=tool，全目录仅见 ctx.tool 调用（26 文件 33 处），ctx.skills/ctx.middleware 零调用；根目录 demo 插件才演示其余两类 API 与 UI 信封。

**证据**：F-237（bundled 26 目录/26 plugin.yaml，kind=tool 26/26）、F-238（group 分布 tools 8/lifestyle 5/fun 4/news 3/games 2/media 2/finance 1/ops 1）、F-239（每目录四件套 main.py/icon.svg/ui/index.js；ctx.tool 命中 26 文件 33 处，另两类 0）、F-241/F-242（根 plugins/ 6 目录：4 demo + 2 个仅 README 的已分发占位）、F-231~F-236（PluginManager 装载、seed、默认开关、legacy_imports 兼容）、F-471~F-479（技能包体系独立于插件：2000 文件/64MiB 上限、zip 比率校验 100、SkillHub host `https://api.skillhub.cn`）。

**反常识**：平台型产品通常在官方功能中率先使用全部扩展点以证明其可靠；Octop 官方插件刻意只使用 tool 面，把 middleware（可拦截全部消息）与 skills（可下发可执行脚本包）留给显式安装的第三方扩展。高权限扩展点"可用但不示范"，配合技能包的文件数/体积/压缩比三重硬上限，构成分层防御。

**行动**：新插件默认按 kind=tool 实现；middleware 类插件须在安全评审中确认拦截面；技能包分发走 SkillHub 通道并遵守 2000/64MiB/比率 100 限制；UI 一律走 octop_ui 信封与 `/api/plugins/{id}/ui/`。

## I-14：登录前策略面收敛——SSO 4 提供商 × 验证码 7 提供商 × 26 条权限

**陈述**：多租户安全由三个可插拔子系统拼成：SSO 支持 oidc/feishu/dingtalk/wecom 4 provider（state 600s/码 60s、独立 `sso_fernet`、ID Token 算法白名单仅 RS256/ES256）；验证码 7 provider（slider 本地 + 6 云服务含 geetest-v4）；授权端 26 条权限分 settings 4/control 4/admin 18 三组，邀请码 11 字符、有效期 1-90 天默认 7、限流 20 次/60 秒，密码 Argon2id 最短 8 位。

**证据**：F-442/F-443（permissions.py:50-216 实测 26 条=4+4+18）、F-449（弱口令表 14 个、用户名上限 64、Argon2id）、F-451（邀请码 11 字符、MIN=1/默认 7/上限 90 天）、F-445~448（限流 20/60s、侧边导航 19 键、审计动作 11 个）、F-480~489（SSO 四 provider、600s/60s TTL、sso_fernet、PKCE、discovery、redirect_after）、F-482/F-486（ID Token 仅收 RS256/ES256 不对称算法）、F-490~496（captcha 7 provider、geetest 别名 3、CaptchaEnv 6 字段、v3 分阈值 0.5、`octop captcha reset` CLI）。

**反常识**：SSO（企业登录）与验证码（防机器人登录）常被视为互斥场景——"都 SSO 了还要什么滑块"；Octop 把二者同置于登录前策略面并可叠加（CHANGELOG 1.0.1 同期引入），且对 OIDC ID Token 显式拒绝 HS 对称算法与 alg=none，防止 discovery 文档投毒。权限侧用 26 条细粒度权限替代"管理员布尔位"，连侧边栏可见性都由 19 个导航键的策略驱动。

**行动**：接入企业 IdP 走 providers/base.py 子类，不在路由内自写 OAuth；安全审计依次核对算法白名单、state TTL、邀请限流、权限三组归属；新管理功能必须注册权限条目而非复用 admin 角色。

## I-15：异构数据面的统一容灾——tar.gz 清单、pg_dump -Fc 与 SQLite online backup 同 job 调度

**陈述**：自动备份（job id `octop_auto_backup`、cron `0 4 * * *`、保留 7 份）在同一调度内处理三种不一致数据面：六内容目录（config/db/workspaces/skill-packages/plugins/knowledge）打 tar.gz（13 个跳过目录名）、PostgreSQL 走 pg_dump -Fc、SQLite 走 online backup API，工作区 zip 支持 merge/replace 双恢复模式，全程以 manifest 描述；存储后端另立 10 kind 体系（5 个对象存储 + filesystem/shell/postgres/docker/opensandbox）。

**证据**：F-402~414（system_archive 六内容目录与 _SKIP_DIR_NAMES 13、workspace_archive 跳过 4 目录与 merge/replace、pg_dump.py、snapshot.py SQLite online backup、manifest.py、chats.py、auto.py 调度与 retention_count 默认 7）、F-415（backend 对象 kind 5、可解析 kind 10）、F-416~424（沙箱前缀 `octop_sandbox`、docker 透传键实测 18、scope agent/user/fixed、opensandbox 可选依赖、probe 探测）。

**反常识**：备份系统一般按数据库类型分叉成两套互不相干的工具链；Octop 用一个归档清单把文件集、逻辑转储、热库快照缝合为单一可恢复单元，并把"备份存到哪"（10 kind 后端适配）与"备份怎么产"（三路采集器）正交拆解。5 vs 10 的双 kind 计数揭示另一层取舍：配置里可写的后端种类多于当前二进制实际内置探针支持的种类。

**行动**：恢复演练以 manifest 为入口核对六内容齐备；PG 部署验证 pg_dump 版本匹配；新存储后端在 resolver/adapter 双注册点登记并区分"可解析"与"可内置探测"；Docker 沙箱能力变更须同步 18 个透传键清单。

---

# 增量知识地图（v1.0.2b5 轮，E 阶段执行依据）

> 既有 concepts/00-06、examples/3、references/6 保持不动；本轮新增文档与 F 事实覆盖映射如下。子目录 index 与根 index 在全部正文生成后最后更新。

## 新增 references（信源先行，4 篇）

| 文档 | 覆盖事实 |
|---|---|
| references/source-v1-map.md | F-134~F-171（版本/构建/配置/装配）、全仓模块地图、20 个 infra 子域索引、dashboard/desktop/docker 布局（F-566~F-592） |
| references/connectors-catalog.md | F-276~F-315、F-382~F-383（25 连接器×3 模式×8 AuthKind 总目，13 适配器工具面） |
| references/api-surface.md | F-503~F-555（60 挂载/472+9 端点/40 tag 全表、JWT 豁免、chat SSE/WS 事件面） |
| references/bridge-protocol.md | F-384~F-401（协议常量表、关闭码、超时表、28 白名单、影子 ID 键、SSRF 黑名单） |

## 新增 concepts（15 篇，编号 07-21）

| 文档 | 覆盖事实 |
|---|---|
| concepts/07-connector-system.md | F-276~F-315、F-382~F-383 |
| concepts/08-knowledge-rag.md | F-316~F-328（含 hint 中间件 F-226 区段交叉引用） |
| concepts/09-gateway-advanced.md | F-329~F-381（slash/process/media/hitl/ws/channels/bot_creators/voice/cron） |
| concepts/10-agent-teams.md | F-215~F-230 |
| concepts/11-agent-marketplace.md | F-243~F-253、F-272~F-275（experts 18 manifest、子代理库 zh272/en217、MBTI 16、内置技能、docs 声明） |
| concepts/12-agent-runtime-internals.md | F-206~F-214、F-254~F-271（Manager 常量/会话模式/reasoning×8/ONNX×3/工具目录 42/HITL 策略/memory slim/workspace 与 threads） |
| concepts/13-plugin-system.md | F-231~F-242、F-471~F-479（插件 + 技能包双扩展体系） |
| concepts/14-bridge-federation.md | F-384~F-401 |
| concepts/15-backup-and-storage.md | F-402~F-424 |
| concepts/16-history-trajectory.md | F-164、F-169、F-425~F-440 |
| concepts/17-users-auth-security.md | F-441~F-454、F-480~F-496 |
| concepts/18-mobile-desktop-proactive.md | F-455~F-470、F-497~F-502 |
| concepts/19-dashboard-frontend.md | F-566~F-575 |
| concepts/20-api-cli-surface.md | F-556~F-565、F-503~F-522（CLI 22 命令/REPL/support；与 19 篇共用 API 装配事实） |
| concepts/21-packaging-deployment.md | F-576~F-592（Go/Wails、便携 runtime、Docker 三件套、FnOS） |

## 新增 examples（5 篇，kebab 命名沿用旧例）

| 文档 | 覆盖事实 |
|---|---|
| examples/plugin-development.md | F-231~F-242（以 demo-toolkit/demo-ui-card 为样板） |
| examples/knowledge-base-use.md | F-316~F-328（建库/上传/检索/引用标记端到端） |
| examples/bridge-remote-expert.md | F-384~F-401（配置云端桥接使用远程专家） |
| examples/expert-team-setup.md | F-215~F-223（组队/host 派工/IM 同步） |
| examples/docker-compose-deploy.md | F-586~F-590（含 postgres/mobile 两套 compose） |

---

# v1.0.3b12 增量轮（2026-12-20，I-16~I-23）

> 证据基线：F-593~F-710（tag v1.0.3b12，commit b734aace）。洞察均为四元组（陈述/证据/反常识/行动）。

## I-16：主题是完整前端而不是 CSS 皮肤——单部署单活动主题 + 集群按 DB 对账

**陈述**：主题系统把整套前端（`theme.json` + 入口 `index.html` + 静态资源）作为可安装单元：`themes.py` 负责发现/校验/安装/解析，ZIP 上限 100 MiB/5000 条目/解压 250 MiB，预览图上限 8 MiB；配置键 `theme` 与环境变量 `OCTOP_THEME` 决定活动主题，内置 `default` 不可删除/覆盖；坏主题返回 503 并保留配置 id，不静默回落 default。集群模式下主题 ZIP 存 `control_files`（namespace="theme"）、活动 id 存 `settings`（`active_frontend_theme`），各副本每 15 秒按 DB 对账本地缓存，静态服务请求热路径零 DB 查询。

**证据**：F-620~F-628（themes.py 常量与函数、config.py DEFAULT_THEME/OCTOP_THEME、theme_sync.py 常量与函数、api/routers/themes.py 6 路由）、F-626（desktop static-handler 导入 resolveActiveThemeRoot/错误页/SW reset）、F-681（CHANGELOG 1.0.3b12）。

**反常识**：常规做法是主题=换肤（CSS 变量），升级主题不必重启；Octop 选择"整套前端替换 + 不自动回退"——坏主题显式 503 而非静默回退，把"配置错误可诊断"置于"可用性兜底"之前；集群同步也刻意不在请求路径查 DB，而是 15 秒周期对账本地磁盘，以短暂不一致换取静态服务零 DB 依赖。

**行动**：开发主题时只依赖 `/api/`、`/ws`、`/.well-known/` 契约前缀，不注册全站 service worker（非 default 主题无 sw.js 时 Octop 下发清理 worker）；排障先查 `~/.octop/config.json` 的 `theme` 与 `OCTOP_THEME`；集群排障核对 `settings.active_frontend_theme` 与各副本 `~/.octop/themes/` 的 `.cluster-sha256`。

## I-17：集群化的三根支柱——共享 PostgreSQL、数据库租约、cookie 亲和

**陈述**：多实例部署把用户/模型/专家/技能包源/知识库（pgvector）/专家记忆（schema `agent_<id>`）统一迁到一台 PostgreSQL；通道、定时任务、连接器凭证刷新各自在数据库占一行租约（`LEASE_SECONDS=90`、`RENEW_SECONDS=30`、`RECONCILE_SECONDS=25`，数据库时钟在写入内求值）；入口以 nginx cookie `OCTOP_AFFINITY` 把同一浏览器固定到同一 Pod；Helm chart appVersion 1.0.3b12、replicaCount 默认 2、可选 CubeSandbox 连接；已有 SQLite 数据不自动迁移。

**证据**：F-629（lease.py 常量与 SQL 构造）、F-630（docs/cluster_CN.md 声明）、F-631（postgres_storage.py 有界清理与 LIMIT_PER_TABLE=500/CANDIDATE_DAYS=30/JOURNAL_DAYS=14）、F-600~F-602（Chart/values/templates）、F-638（ingress 注解）、F-700/F-702（CHANGELOG 1.0.3b3/b6）。

**反常识**：一般"多副本"假设无状态，Octop 副本却并非完全无状态——专家运行时与页面实时推送绑定在处理请求的进程，所以必须 cookie 亲和，且对话中途换副本会断流（刷新后可继续）；租约时长（90s）远大于续约间隔（30s），把时钟权威放在数据库而非各节点，避免节点时钟漂移导致双活通道。

**行动**：从单机迁集群不要原地升级，新建 PostgreSQL 后重新初始化；K8s 入口必须保留 cookie 亲和注解；排障"同一消息处理两次"先查租约表与持有者续约日志；容量规划把 `pg_dump` 单库备份纳入恢复演练（覆盖控制面+技能包+知识库+专家记忆）。

## I-18：数据面后端二分法——无 shell 的共享存储 vs 带 shell 的远程沙箱

**陈述**：可解析的存储后端 kind 共 13 个：对象存储 6（cos/s3/oss/obs/tos/custom）与本地/执行类 7（filesystem/shell/postgres/docker/opensandbox/cubesandbox/e2b_compat）。文档把数据面按是否提供 shell 分为两类：PostgreSQL/S3/COS 等无 shell 后端只存文件；OpenSandbox/CubeSandbox/E2B 兼容沙箱提供完整 shell。E2B 兼容后端 `E2BCompatSandbox` 支持 `_LIFECYCLES={ephemeral,persistent}` 与 `_SCOPES={agent,user}`，缺 SDK 时提示安装 `e2b>=2.64,<3`；CubeSandbox 只接受 agent 或 user 范围（`fixed` 属 Docker）；`row_to_backend_spec` 统一把存储后端行转成 harness spec。

**证据**：F-633~F-638（adapter 常量与函数、e2b_compat_sandbox 类与常量、backend 目录 18 文件、resolver 函数）、F-639（Helm cubeSandbox 段）、F-678/F-680/F-681（CHANGELOG CubeSandbox/E2B 条目）。

**反常识**：平台把"文件放哪"和"命令在哪执行"拆成同一组 kind 的两个子集，而不是两套产品：管理员可在角色策略里限制 `allowed_backend_types`，把不执行命令的客服类专家锁在无 shell 后端以消除风险；E2B 兼容后端明确标注 "Anonymized"（匿名化），以自定义沙箱实现接入既有 E2B SDK 生态，但要求每个实例独立配置。

**行动**：K8s 中禁止用 Pod 临时盘做专家工作区，至少配置 postgres/对象存储之一或远程沙箱；按专家/用户分配沙箱时确认 scope 与 lifecycle；接入自定义 E2B 沙箱先在测试专家验证文件读写与执行边界，再开放给用户。

## I-19：知识图谱是旁路派生索引，重排是二阶段可选增强

**陈述**：知识图谱按知识库 opt-in：`graph.sqlite` sidecar（或 PostgreSQL `public.knowledge_graph_*` 表）按 chunk 存实体/关系行，读取时按归一化实体名合并；抽取需要实例级模型（`knowledge_graph_enabled`/`knowledge_graph_provider_id`/`knowledge_graph_model`），每 chunk 上限 15 实体/20 关系、输出 4096 token；检索时 `expand_query` 取最多 8 个种子、20 个邻居、8 条事实、单段 600 字符。重排是可选二阶段：候选数为 k×4 且限定 20~50、超时 30 秒，走 provider 的 `/rerank` 端点（Jina/Cohere 同形），失败沿用向量顺序。

**证据**：F-640~F-646（graph.py 常量与函数、graph_store.py 类与状态、graph_extract.py 设置键与限额、rerank.py 常量与函数、knowledge_bases.py 请求字段、knowledge 目录 27 文件）、F-704/F-680（CHANGELOG 1.0.3b5/b11）。

**反常识**：知识图谱没有引入独立图数据库，而是继续落在"每库一个 SQLite sidecar / PG 同库表"的既有形态；并且"抽取付费、读取免费"——构建需要 LLM 模型，读取已有图谱不需要模型，使图谱在模型下线后仍可检索；中断/重索引时按 passage 文本哈希复用已有抽取，避免重复付费。

**行动**：只为有明确实体关系的知识库开启图谱，避免全库抽取成本；重排开启后关注候选上限（50）与 30 秒超时；图谱构建失败按文档状态 pending/processing/ready/failed 排查，重索引不会产生孤儿行。

## I-20：托管专家 = ACP runner 的专家化；octop_api 让专家以用户身份走进程内 API

**陈述**：托管专家（`MANAGED_KIND="managed"`）把一轮对话交给绑定的 ACP runner（如 CodeBuddy/OpenCode），`MANAGED_BACKEND` 为 filesystem 根 `/` 虚拟模式，技能包通过 `link_managed_skill_packages` 链接到 runner 技能目录；外部程序可通过 Agent MCP 网关调用专家（3 个工具：`list_octop_experts`、`call_octop_expert`、`resume_octop_expert`，通道 id `octop-agent-mcp`，单消息上限 100000 字符、最多 16 个决策、决策类型 approve/edit/reject/respond）；`octop_api` 工具以当前对话用户身份调用 Octop HTTP API，每次铸造短时 `agent` token 并在进程内发送，读自由、写走工具审批。`octop migrate openclaw|hermes` 把既有助手的 5 类内容（models/files/skills/mcp/channels）迁入一个专家，支持 --dry-run。

**证据**：F-647~F-651（managed.py、agent_mcp protocol/service、octop_api.py）、F-650（agent_mcp 路由 3 端点）、F-654~F-655（migrate 命令与 migration 目录）、F-652（file_checkpoints 按轮快照）、F-679/F-702/F-703/F-704（CHANGELOG 1.0.3b5/b6/b7/b9）。

**反常识**：`octop_api` 不是让模型拿长期 API key 调自己，而是"身份绑定 + 进程内短时 token + 写审批"：token 不进入模型上下文，也不需要端口/TLS；托管专家则把"原生专家"与"外包给编码代理"统一在同一专家实体下，知识库/插件/连接器/专家团对两者复用。

**行动**：接入托管专家先确认 runner 的会话模式与技能目录约定；开放 Agent MCP 网关时按调用方单独发放账号并关注 HITL 决策上限；迁移外部助手用 `--dry-run` 预演，迁移后手动启用通道（默认不启用）。

## I-21：认证纵深与分组授权——TOTP/Passkey/恢复码 + 8 类资源分组 + 59 条权限

**陈述**：MFA 支持三种方法 `Literal["totp","webauthn","recovery"]`（`MFA_MAX_ATTEMPTS=5`、`MFA_LOCKOUT_SECONDS=900`），TOTP 待确认 TTL 600 秒、±1 步窗口，恢复码 10 个，WebAuthn 挑战 TTL 300 秒、RP 名 "Octop"、拒绝 IP 字面量作为 RP ID、通行密钥登录默认关闭；用户组资源类型 8 种（skill_package/knowledge_base/connector/model/storage_backend/plugin/bridge/expert），可见性 all/groups/owner；权限目录 59 条（nav 3、settings 16、control 5、admin 35），读访问与对话内 agent 使用不受门禁、admin 绕过全部；资源策略键 5 个（workspace_root_dir/token_quota/max_agents/allowed_backend_types/default_backend_type）；新增 auth_mfa/auth_device/auth_oauth/auth_oidc/auth_ldap 五类路由挂 `/api/auth`。

**证据**：F-660~F-671（groups.py 常量与函数、resource_policy.py 键、permissions.py 59 条分布、mfa 目录与各模块常量、ldap 目录、路由文件与挂载）、F-672（CHANGELOG 1.0.3b1/b11 安全条目）、F-699/F-700（CHANGELOG 1.0.3b2/b3）。

**反常识**：权限模型从"管理员布尔位/26 条"扩到 59 条后，连 `sso_feishu`/`sso_ldap`、`security_hitl`、`model_generation`、`model_decision` 都成为独立权限；且读访问与对话使用刻意不设门禁，只门禁管理页与写/配置动作——把细粒度控制集中在"配置面"而非"使用面"，避免分享专家后普通用户被权限拦住。

**行动**：企业接入先建用户组再绑定资源，不要用"全平台共享"；启用 Passkey 需先在应用设置打开并确保 origin 与 RP 配置合法；新增管理功能必须在 PERMISSIONS 注册条目（含 category/page）而非复用 admin。

## I-22：桌面端从 Wails/Go 收敛到 Electron + sidecar 监督

**陈述**：1.0.3b5 起桌面端不再使用 Wails，`desktop/src/` 改为 Electron 壳（package.json：electron ^45.0.0、electron-vite ^3.1.0、electron-builder ^26.18.0、React 19、pnpm 12.15.0、Node >=22.6）；壳只负责生命周期：随机回环端口 spawn Python sidecar、托盘/窗口 chrome、静态与流代理、WS 中继、设备会话与凭据（safeStorage）、更新协调器（electron-updater）；`SidecarSupervisor` 管理子进程与输出尾部（64 KiB）；1.0.3b12 修复 sidecar 升级退出码 0 与 Windows 运行时解压可靠性。

**证据**：F-682~F-689（package.json、README、目录计数、main/index.ts 导入、SidecarSupervisor、main 子目录、CHANGELOG 1.0.3b5/b12）、F-626（桌面端静态处理器与主题解析）。

**反常识**：Electron 壳并不内嵌业务逻辑，仍启动同一个 Python wheel（绿色便携 runtime）作为 sidecar，并显式"拒绝自更新"——把更新权收归宿主发布通道；这与常见 Electron 应用把更新交给 electron-updater 自动执行不同（electron-updater 仅在壳层受控使用）。

**行动**：桌面端排障先看 sidecar 监督日志与端口分配（random-port/health）；Windows 安装包升级失败按 runtime-extractor 与 zip-safety 排查；开发壳层用 `pnpm run dev`（脚本经 scripts/run-dev.sh），不要在壳内复制业务逻辑。

## I-23：history v2 退役与 schema v28——复杂度收敛优先于保留双历史

**陈述**：1.0.3b5 下线 history v2，`retire_v2.py` 以只读方式导出 `history_v2.sqlite` 并迁回原有历史表（存在 `history_v2.required` 标记而归档缺失时报错；非 SQLite 控制面报错）；`config.py` 保留 `_warn_retired_history_config()` 提示退役配置。数据库迁移文件成对 001~028 共 56 个（SQLite 28 + PG 28），新增 020~028 覆盖技能包复制策略、下载、共享、用户组、用户组档案、用户 MFA、邀请兑换、用量日志保留、连接器凭证租约。

**证据**：F-690~F-691（retire_v2.py 常量与函数、config.py 提示函数、CHANGELOG 1.0.3b5）、F-613/F-693/F-698（迁移文件计数与 020~028 文件名、db 顶层文件）、F-662（权限扩容）。

**反常识**：history v2 在 1.0.2b5 轮被描述为"内容寻址归档 + 不可逆服务"，1.0.3b5 却整体退役并迁回原表——说明在"双历史存储"带来的复杂度与容量收益之间，项目选择了收敛；迁移仍保留只读导出与一次性回迁，避免静默丢数据。

**行动**：升级前若存在 `history_v2.sqlite`/`history_v2.required`，先备份再启动，确保控制面为 SQLite；升级后检查 `_schema_version` 是否为 28；旧文档中 history v2 章节仅作 v1.0.2b5 历史口径引用，不再作为现行架构依据。

---

# 增量知识地图（v1.0.3b12 轮，E 阶段执行依据）

> 既有 concepts/00-21、examples/3+5、references/6+4 保持不动（仅定点加版本提示）；本轮新增文档与 F 事实覆盖映射如下。

## 新增 references（1 篇）

| 文档 | 覆盖事实 |
|---|---|
| references/source-v103-map.md | F-593~F-619、F-671、F-690~F-710（版本/依赖/布局/计数/迁移/CLI/API/部署/桌面/备份/扩展） |

## 新增 concepts（9 篇，编号 22-30）

| 文档 | 覆盖事实 |
|---|---|
| concepts/22-theme-system.md | F-620~F-628、F-681 |
| concepts/23-cluster-deployment.md | F-600~F-602、F-629~F-632、F-639、F-702 |
| concepts/24-storage-backends-e2b.md | F-633~F-639、F-678、F-680、F-681、F-700 |
| concepts/25-knowledge-graph-rerank.md | F-640~F-646、F-680、F-704 |
| concepts/26-managed-experts-migration.md | F-647~F-659、F-679、F-702~F-704 |
| concepts/27-auth-groups-mfa.md | F-660~F-672、F-699、F-700 |
| concepts/28-observability-usage-cloud.md | F-673~F-677、F-678、F-679、F-681、F-701 |
| concepts/29-desktop-electron.md | F-682~F-689、F-688 |
| concepts/30-v103-surface-changes.md | F-593~F-599、F-606~F-619、F-690~F-710 |

## 新增 examples（5 篇，编号续接）

| 文档 | 覆盖事实 |
|---|---|
| examples/cluster-helm-deploy.md | F-600~F-602、F-629~F-632、F-639 |
| examples/theme-development.md | F-620~F-628 |
| examples/migrate-openclaw-hermes.md | F-647~F-658、F-679 |
| examples/knowledge-graph-rerank.md | F-640~F-645 |
| examples/e2b-cubesandbox-backend.md | F-633~F-639、F-678、F-680、F-681 |
