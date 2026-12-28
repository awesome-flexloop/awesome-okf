---
type: Reference
title: 事实台账与核验边界
description: PyGithub 知识包 F-001~F-080 编号事实台账、来源定位、V 门对抗审查与勘误、未实机验证说明
tags: [pygithub, references, facts, verification, provenance]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: pygithub-repo
    resource: https://github.com/PyGithub/PyGithub
    title: "PyGithub/PyGithub 上游快照 c46b502（2026-12-09）源码与文档"
---

# 事实台账与核验边界

## 核验方式与边界

- **已核验（官方事实 F-001~F-080）**：全部来自 `PyGithub/PyGithub` 上游快照 `c46b502`（`main`，2026-12-09）的 `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`pyproject.toml`、`doc/`、`github/`、`async/`、`tests/` 与 `.github/workflows/` 的只读静态核对，采集于 2026-12-28；来源列标注文件与章节，可逐条回查。
- **未实机验证**：制作环境**未安装 `PyGithub` 或 `PyGithub-asyncio`、未运行 `pytest`、未发起 GitHub REST/GraphQL 远程请求**；代码示例摘自上游官方文档，静态核对只回答「代码与文档是否支持该说法」，不代表运行结果。
- **统计口径边界**：F-003~F-011 为 `c46b502` 快照的机械统计（文件数、类定义、注解行数）；F-012 为 `OPENAPI.md` 记录的 OpenAPI 快照 `api.github.com.2022-11-28.20251114T1100.json` 统计，两组数字对应不同快照与不同计数方式，不可直接相减当覆盖率变化。
- **编号纪律**：编号只增不重排，新增事实一律追加末尾；正文引用前须回读台账核对语义。
- **G1 纪律**：事实列只写可验证的客观陈述，不写因果推断词与主观评价；反常识解释与可迁移模式集中在 [10 洞察与可迁移模式](../concepts/10-insights-and-patterns.md)。

## 事实台账（F-001~F-080）

| 编号 | 事实 | 来源 | 见 |
|---|---|---|---|
| F-001 | PyGithub 是访问 GitHub REST API v3 的 Python 库，用于管理仓库、用户档案与组织资源 | `README.md` 首段 | [00](../concepts/00-introduction.md) |
| F-002 | 浅克隆 `--depth 1` 上游快照 HEAD 为 `c46b5024eb09a44294ebb16cd710b4d814d0af02`，提交日期 2026-12-09，标题 `Add async package PyGithub-asyncio (#3655)` | `git log -1` 实测 | [00](../concepts/00-introduction.md) |
| F-003 | 快照工作树含 1552 个非 `.git` 文件，目录总大小 32 MB（含 `.git`） | `find` + `du -sh` 实测 | [00](../concepts/00-introduction.md) |
| F-004 | `github/` 目录含 181 个 `.py` 文件 | `ls github/*.py \| wc -l` 实测 | [00](../concepts/00-introduction.md) |
| F-005 | `pyproject.toml` 声明 `requires-python >=3.10`、classifiers 覆盖 3.10–3.15、构建后端 `setuptools.build_meta` + `setuptools_scm>=7`、`packages = ["github", "github.compat", "github.requestlib"]` | `pyproject.toml` | [00](../concepts/00-introduction.md) |
| F-006 | 运行依赖为 `requests>=2.14.0`、`urllib3>=1.26.0` 与条件依赖 `typing-extensions>=4.5.0; python_version < "3.13"` | `pyproject.toml` `[project].dependencies` | [00](../concepts/00-introduction.md) |
| F-007 | 可选依赖分组：`encryption` = `pynacl>=1.4.0`；`jwt` = `pyjwt[crypto]>=2.4.0`；`niquests` = `niquests>=3.12,<4` | `pyproject.toml` `[project.optional-dependencies]` | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-008 | README 声明安装 `niquests` 后它优先于 `requests` 生效；创建或更新 secrets 需 `encryption`，以私钥认证 GitHub App 需 `jwt` | `README.md`「Install」 | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-009 | 许可为 GNU Lesser General Public License v3 或更高版本，仓库含 `COPYING` 与 `COPYING.LESSER` | `pyproject.toml` classifiers、`COPYING`、`COPYING.LESSER` | [00](../concepts/00-introduction.md) |
| F-010 | `tests/` 顶层含 152 个 `.py` 文件，`tests/ReplayData/` 含 1026 个回放文件 | `find` 实测 | [00](../concepts/00-introduction.md) · [09](../concepts/09-async-generation.md) |
| F-011 | `github/` 中 `:calls:` 注解 628 行、去重后 560 个「VERB PATH」组合；`:graphql:` 注解 14 处；顶层 `assert` 语句 1134 行 | `grep` 实测 | [04](../concepts/04-http-and-requester.md) · [08](../concepts/08-graphql-and-openapi.md) |
| F-012 | `OPENAPI.md` 记录快照 `api.github.com.2022-11-28.20251114T1100.json` 含 737 paths、875 schemas、1111 个 verb+path 操作、535 个经 `:calls:` 实现、约 629 个未实现 | `OPENAPI.md`「Implementation Coverage」 | [08](../concepts/08-graphql-and-openapi.md) |
| F-013 | 类定义共 220 个，其中 65 个继承 `CompletableGithubObject`、101 个继承 `NonCompletableGithubObject` | `grep -E '^class ...'` 实测 | [02](../concepts/02-object-model.md) |
| F-014 | `github/__init__.py` 的 `__all__` 导出 19 个名字，包含 `Github`、`Auth`、`GithubIntegration`、`GithubRetry`、`AppAuthentication`、异常类与 3 个 `Input*` 类，不导出具体资源类 | `github/__init__.py` | [00](../concepts/00-introduction.md) · [01](../concepts/01-quickstart.md) |
| F-015 | `Github.__init__` 含 16 个参数：`login_or_token`、`password`、`jwt`、`app_auth`、`base_url`、`timeout`、`user_agent`、`per_page`、`verify`、`retry`、`pool_size`、`seconds_between_requests`、`seconds_between_writes`、`auth`、`lazy`、`api_version` | `github/MainClass.py` `Github.__init__` | [01](../concepts/01-quickstart.md) |
| F-016 | `Consts.DEFAULT_BASE_URL = "https://api.github.com"`、`DEFAULT_USER_AGENT = "PyGithub/Python"`、`DEFAULT_TIMEOUT = 15`、`DEFAULT_PER_PAGE = 30` | `github/Consts.py` | [01](../concepts/01-quickstart.md) · [06](../concepts/06-pagination.md) |
| F-017 | `Consts.DEFAULT_SECONDS_BETWEEN_REQUESTS = 0.25`、`DEFAULT_SECONDS_BETWEEN_WRITES = 1.0`、`PROCESSING_202_WAIT_TIME = 2` | `github/Consts.py` | [04](../concepts/04-http-and-requester.md) · [07](../concepts/07-errors-and-retry.md) |
| F-018 | JWT 常量：`DEFAULT_JWT_EXPIRY = 300`、`MIN_JWT_EXPIRY = 15`、`MAX_JWT_EXPIRY = 600`、`DEFAULT_JWT_ISSUED_AT = -60`、`DEFAULT_JWT_ALGORITHM = "RS256"`；`ACCESS_TOKEN_REFRESH_THRESHOLD_SECONDS = 20` | `github/Consts.py`、`github/Auth.py` | [05](../concepts/05-authentication.md) |
| F-019 | API 版本常量为 `API_VERSION_2022_11_28` 与 `API_VERSION_2026_03_10`；头名为 `X-GitHub-Api-Version` 与 `x-github-api-version-selected` | `github/Consts.py` | [00](../concepts/00-introduction.md) · [04](../concepts/04-http-and-requester.md) |
| F-020 | 限流与条件请求头：`x-ratelimit-limit`、`x-ratelimit-remaining`、`x-ratelimit-reset`、`x-ratelimit-resource`、`x-ratelimit-used`、`x-oauth-scopes`、`x-github-otp`、`etag`、`last-modified`、`If-None-Match`、`If-Modified-Since` | `github/Consts.py` | [03](../concepts/03-lazy-loading.md) · [04](../concepts/04-http-and-requester.md) |
| F-021 | `Github.withLazy(lazy)` 返回新 `Github` 实例；`Github.close()` 与 `__enter__`/`__exit__` 提供连接释放与上下文管理 | `github/MainClass.py` | [01](../concepts/01-quickstart.md) · [03](../concepts/03-lazy-loading.md) |
| F-022 | `Github.default_retry = GithubRetry()`；`retry` 参数接受 int、`urllib3.util.retry.Retry` 对象或 `None`；`api_version` 参数说明提示部分方法可能降级该版本 | `github/MainClass.py` `Github.__init__` | [01](../concepts/01-quickstart.md) · [07](../concepts/07-errors-and-retry.md) |
| F-023 | `Github` 提供 `rate_limiting`、`rate_limiting_resettime`、`current_rate_limits`、`get_rate_limit()`、`oauth_scopes` 五个限流与作用域入口，以及 `search_repositories`、`search_users`、`search_issues`、`search_code`、`search_commits`、`search_topics` 六个搜索方法 | `github/MainClass.py` 方法清单 | [04](../concepts/04-http-and-requester.md) |
| F-024 | `GithubObject` 为 ABC，派生 `CompletableGithubObject`、`NonCompletableGithubObject` 与 `CompletableGithubObjectWithPaginatedProperty`；`GraphQlObject` 为独立类 | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-025 | `GithubObject.__init__` 保存 `_requester`，调用 `_initAttributes()` 与 `_storeAndUseAttributes()`；`CHECK_AFTER_INIT_FLAG` 默认 `False`，开启时调用 `requester.check_me(self)` | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-026 | `Attribute` 为暴露 `.value` 的 Protocol；`_ValuedAttribute` 存储值，`_BadAttribute` 在读取 `.value` 时抛出 `BadAttributeException` | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-027 | `NotSet = _NotSetType()`；`Opt: TypeAlias = T \| _NotSetType`；`_NotSetType.remove_unset_items()` 剔除字典中的 `NotSet`；辅助函数含 `is_defined`、`is_undefined`、`is_optional`、`is_optional_list` | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-028 | `NotSet` 参数不进入请求体；`None` 被序列化并发送给 API，用于清空字段 | `ARCHITECTURE.md`「Optional Parameters — NotSet vs None」 | [02](../concepts/02-object-model.md) |
| F-029 | `GithubObject` 提供 `_makeStringAttribute`、`_makeIntAttribute`、`_makeDecimalAttribute`、`_makeFloatAttribute`、`_makeBoolAttribute`、`_makeDictAttribute`、`_makeTimestampAttribute`、`_makeDatetimeAttribute`、`_makeHttpDatetimeAttribute`、`_makeClassAttribute`、`_makeListOfClassesAttribute`、`_makeDictOfStringsToClassesAttribute` 等属性助手 | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-030 | `as_rest_api_attributes()` 将 GraphQL lower camelCase 转为 REST snake_case，并显式重命名 `id→node_id`、`databaseId→id`、`url→html_url` | `github/GithubObject.py` | [08](../concepts/08-graphql-and-openapi.md) |
| F-031 | `CompletableGithubObject.__init__` 接受 `headers`、`attributes`、`completed`、`url`、`accept`；当 `requester.is_not_lazy and completed is None and not response_given` 时调用 `complete()` | `github/GithubObject.py` | [03](../concepts/03-lazy-loading.md) |
| F-032 | `CompletableGithubObject` 属性 getter 调用 `_completeIfNotSet(self._attr)`；`_complete()` 对 `self._url.value` 发 GET，无 URL 时抛 `IncompletableObject(400)` | `github/GithubObject.py` | [03](../concepts/03-lazy-loading.md) |
| F-033 | `CompletableGithubObject.update()` 携带 `If-None-Match`/`If-Modified-Since` 条件 GET；304 返回 `False` 且保留缓存属性，其他状态刷新属性并返回 `True` | `github/GithubObject.py` | [03](../concepts/03-lazy-loading.md) |
| F-034 | `CompletableGithubObject.__eq__` 比较类、`requester.base_url` 与去除 base_url 前缀后的 URL；`__hash__` 取 `_url.value` 的哈希 | `github/GithubObject.py` | [02](../concepts/02-object-model.md) |
| F-035 | `CompletableGithubObjectWithPaginatedProperty` 向 `_complete` 与 `update` 注入 `page=1`，并在 `per_page` 非默认时注入 `per_page` | `github/GithubObject.py` | [03](../concepts/03-lazy-loading.md) · [06](../concepts/06-pagination.md) |
| F-036 | `Github(lazy=True)` 使新建可补全对象保持未完成；`Github(lazy=False)` 为默认；`doc/examples/LazyMode.rst` 注明 `lazy=True` 在 async 中无效，构造函数不可 await | `ARCHITECTURE.md`「Lazy Loading」、`doc/examples/LazyMode.rst` | [03](../concepts/03-lazy-loading.md) · [09](../concepts/09-async-generation.md) |
| F-037 | `MainClass.get_user()` 在 `login` 未指定时返回 `completed=False` 的 `AuthenticatedUser`；指定 `login` 时构造 `NamedUser` 并在未显式传 `lazy` 时调用 `complete()` | `github/MainClass.py` `get_user` | [03](../concepts/03-lazy-loading.md) |
| F-038 | `MainClass.get_repo()` 按 `int` 或 `str` 拼接 `/repositories/{id}` 或 `/repos/{owner}/{repo}` 并直接构造 `Repository`；其 `lazy` 参数发出 `DeprecationWarning` | `github/MainClass.py` `get_repo` | [03](../concepts/03-lazy-loading.md) |
| F-039 | `doc/design.rst` 区分对象 URL（GET 单对象、可 PATCH/DELETE）与列表 URL（GET 列表、可 POST，元素可 PUT/GET/DELETE）；属性对应内存读，API 调用用动词前缀方法，修改统一用 `edit` | `doc/design.rst` | [02](../concepts/02-object-model.md) |
| F-040 | `Requester` 使用 `requests.Session` 与 `HTTPAdapter(max_retries, pool_connections, pool_maxsize)`；`session.auth = Requester.noopAuth` | `github/Requester.py` `HTTPSRequestsConnectionClass` | [04](../concepts/04-http-and-requester.md) |
| F-041 | `Requester.__init__` 解析 `base_url` 得到 `graphql_url`、`hostname`、`prefix`、`domains`、`scheme`、`port`；默认域集合为 `["github.com", "githubusercontent.com"]` | `github/Requester.py` `Requester.__init__` | [04](../concepts/04-http-and-requester.md) |
| F-042 | `Requester` 使用 `threading.Lock` 保护主连接，`__custom_connections` 为 `deque`，`close()` 关闭主连接与自定义连接 | `github/Requester.py` | [04](../concepts/04-http-and-requester.md) · [09](../concepts/09-async-generation.md) |
| F-043 | `__assertUrlAllowed()` 校验绝对 URL 主机名属于允许域集合；同主机路径前缀须属于 `self.__prefix`、`self.__graphql_prefix`、`/api/`、`/login/oauth`、`/storage/releases/` 之一，且端口一致 | `github/Requester.py` `__assertUrlAllowed` | [04](../concepts/04-http-and-requester.md) |
| F-044 | `__requestRaw()` 对状态码 202 的 GET/HEAD 请求等待 `PROCESSING_202_WAIT_TIME`（2 秒）后递归重试 | `github/Requester.py` `__requestRaw` | [04](../concepts/04-http-and-requester.md) |
| F-045 | `__requestRaw()` 跟随 301 时校验 scheme 与 hostname 一致并检测自指循环；302 且 `follow_302_redirect=True` 时，跨主机移除 `Authorization` 头 | `github/Requester.py` `__requestRaw` | [04](../concepts/04-http-and-requester.md) |
| F-046 | `__deferRequest()` 按 `__seconds_between_requests` 与 `__seconds_between_writes` 节流；非 GET 请求取两者较大值；`__recordRequestTime(verb)` 在 `finally` 中按请求结束时刻记录 | `github/Requester.py` `__deferRequest`、`__recordRequestTime` | [04](../concepts/04-http-and-requester.md) |
| F-047 | `Requester` 提供 `requestJsonAndCheck`、`requestMultipartAndCheck`、`requestBlobAndCheck`、`requestJson`、`requestMultipart`、`requestBlob`、`requestMemoryBlobAndCheck`、`getFile`、`getStream` 九类请求入口 | `github/Requester.py` 方法清单 | [04](../concepts/04-http-and-requester.md) |
| F-048 | `createException()` 映射规则：401 + `bad credentials` → `BadCredentialsException`；401 + `X-GitHub-OTP: required` → `TwoFactorException`；403 + bad user agent → `BadUserAgentException`；403 + 限流消息 → `RateLimitExceededException`；404 + `not found`/`no object found` → `UnknownObjectException` | `github/Requester.py` `createException` | [07](../concepts/07-errors-and-retry.md) |
| F-049 | `isPrimaryRateLimitError()` 匹配 `api rate limit exceeded` 前缀；`isSecondaryRateLimitError()` 匹配 `you have exceeded a secondary rate limit` 前缀与两句建议重试后缀 | `github/Requester.py` | [07](../concepts/07-errors-and-retry.md) |
| F-050 | `Requester.current_rate_limits` 不发请求并返回按资源聚合的 `RateLimitOverview`；`get_rate_limits()` 发 `GET /rate_limit` 并更新资源表；首次访问 `oauth_scopes` 触发 `GET /rate_limit` 且该请求不计限流 | `github/Requester.py` | [04](../concepts/04-http-and-requester.md) · [07](../concepts/07-errors-and-retry.md) |
| F-051 | `Requester.graphql_query()` 向 `graphql_url` POST `{"query", "variables"}`；响应含 `errors` 时，单条 `type == "NOT_FOUND"` 抛 `UnknownObjectException(404)`，其余抛 `createException(400, ...)` | `github/Requester.py` `graphql_query` | [08](../concepts/08-graphql-and-openapi.md) |
| F-052 | `Requester` 提供 `NEW_DEBUG_FRAME()`/`DEBUG_ON_RESPONSE()` 帧缓冲、`injectConnectionClasses()`/`injectLogger()` 注入点，以及 `withAuth`/`withLazy`/`withApiVersion`/`useCurrentRateLimits` 派生方法 | `github/Requester.py` | [04](../concepts/04-http-and-requester.md) |
| F-053 | `Auth` 抽象基类定义 `token_type`、`token`、`authentication(headers)`、`mask_authentication(headers)` 与 `_masked_token` | `github/Auth.py` | [05](../concepts/05-authentication.md) |
| F-054 | `Auth.Token` 发送 `Authorization: token <token>`；`Auth.Login` 与 `Auth.NetrcAuth` 继承 `HTTPBasicAuth` | `github/Auth.py` | [05](../concepts/05-authentication.md) |
| F-055 | 具体 Auth 实现共 7 个：`Login`、`Token`、`AppAuth`、`AppAuthToken`、`AppInstallationAuth`、`AppUserAuth`、`NetrcAuth`；另有 `JWT` 与 `JwtSigner` 辅助类 | `github/Auth.py` 类清单 | [05](../concepts/05-authentication.md) |
| F-056 | `Auth.AppAuth` 接受 `app_id`（client ID 或数字 ID）与 `private_key` 或 `sign_func`，JWT 默认 300 秒过期、`iat` 偏移 -60 秒、RS256 签名，`jwt_expiry` 范围 15–600 秒 | `github/Auth.py` `AppAuth`、`github/Consts.py` | [05](../concepts/05-authentication.md) |
| F-057 | `Auth.AppInstallationAuth` 实现 `WithRequester`；`withRequester()` 以 `AppAuth` 构造 `GithubIntegration`；`token` 在 `expires_at - 20s` 之前自动刷新 | `github/Auth.py` `AppInstallationAuth`、`ACCESS_TOKEN_REFRESH_THRESHOLD_SECONDS` | [05](../concepts/05-authentication.md) |
| F-058 | `Auth.AppUserAuth` 持有 `refresh_token` 并在访问 `token` 时自动刷新；`doc/examples/Authentication.rst` 记录用户访问令牌 8 小时过期、refresh token 6 个月过期 | `github/Auth.py` `AppUserAuth`、`doc/examples/Authentication.rst` | [05](../concepts/05-authentication.md) |
| F-059 | `WithRequester` 定义于 `github/Requester.py` 末尾，提供 `requester` 属性与 `withRequester(requester)` 方法，供 `AppInstallationAuth`、`AppUserAuth`、`NetrcAuth` 复用 | `github/Requester.py` `WithRequester` | [05](../concepts/05-authentication.md) |
| F-060 | `Auth.mask_authentication()` 在日志层替换 Authorization 头；`Auth.Token._masked_token` 返回 `"token (oauth token removed)"` | `github/Auth.py` | [01](../concepts/01-quickstart.md) · [05](../concepts/05-authentication.md) |
| F-061 | `PaginatedList` 同时抽象 REST 与 GraphQL 分页：REST 解析 `Link` 头的 `next`/`prev`/`last`，GraphQL 使用 `pageInfo` 的 `startCursor`/`endCursor`/`hasNextPage`/`hasPreviousPage` | `github/PaginatedList.py` | [06](../concepts/06-pagination.md) |
| F-062 | `PaginatedList` 支持 `__iter__`、`__getitem__`（int 与 slice）、`reversed`、`pages()`、`get_page(n)`、`has_unfetched_pages`、`totalCount`、`incomplete_results`；`get_page()` 在 GraphQL 下抛 `RuntimeError` | `github/PaginatedList.py` | [06](../concepts/06-pagination.md) |
| F-063 | 首次访问 `totalCount` 触发 `per_page=1` 探测请求；REST 从 `Link: last` 的 `page` 参数或响应 `total_count` 字段取值 | `github/PaginatedList.py` `_fetchFirstElement` | [06](../concepts/06-pagination.md) |
| F-064 | `Page(list[T])` 保存单页元素与响应头，提供 `rate_limit`、`copy()` 与 `_reversed()`；`pages()` 对已取页返回浅拷贝 | `github/PaginatedList.py` | [06](../concepts/06-pagination.md) |
| F-065 | `PaginatedList.override_attributes()` 与 `merge_dicts()` 支持递归合并字典，为列表元素注入父级 URL 等附加属性 | `github/PaginatedList.py` | [06](../concepts/06-pagination.md) |
| F-066 | `PaginatedList` 默认 `list_item="items"`、`total_count_item="total_count"`；`per_page` 在 `firstParams` 未指定且 requester 非默认时注入 | `github/PaginatedList.py` `__init__` | [06](../concepts/06-pagination.md) |
| F-067 | `doc/graphql.rst` 要求 GraphQL 分页响应包含 `totalCount` 与含四个字段的 `pageInfo`，`nodes` 缺失时 `_getPage()` 抛 `RuntimeError` | `doc/graphql.rst`、`github/PaginatedList.py` `_getPage` | [06](../concepts/06-pagination.md) · [08](../concepts/08-graphql-and-openapi.md) |
| F-068 | `GithubException` 携带 `status`、`data`、`headers`、`message`；异常族含 `BadCredentialsException`、`UnknownObjectException`、`BadUserAgentException`、`RateLimitExceededException`、`RateLimitExceededExceedsMaxWait`、`TwoFactorException`、`IncompletableObject`；`BadAttributeException` 独立继承 `Exception` | `github/GithubException.py` | [07](../concepts/07-errors-and-retry.md) |
| F-069 | `GithubRetry` 继承 `urllib3.util.retry.Retry`，`status_forcelist` 默认 500–599 加 403，`allowed_methods` 默认 `Retry.DEFAULT_ALLOWED_METHODS ∪ {"GET", "POST"}`，`DEFAULT_SECONDARY_RATE_WAIT = 60` | `github/GithubRetry.py` | [07](../concepts/07-errors-and-retry.md) |
| F-070 | `GithubRetry.increment()` 对 403 且无 `Retry-After` 时读取响应体：主限流退避至 `X-RateLimit-Reset + 1s`，次限流退避 `secondary_rate_wait`，超过 `max_rate_limit_wait` 抛 `RateLimitExceededExceedsMaxWait`（含 `wait` 属性） | `github/GithubRetry.py` `increment` | [07](../concepts/07-errors-and-retry.md) |
| F-071 | `doc/graphql.rst` 列出 6 个 GraphQL 入口：`graphql_query`、`graphql_query_class`、`graphql_node`、`graphql_node_class`、`graphql_named_mutation`、`graphql_named_mutation_class` | `doc/graphql.rst` | [08](../concepts/08-graphql-and-openapi.md) |
| F-072 | `RepositoryDiscussion` 继承 `GraphQlObject` 与 `DiscussionBase`，在 `_useAttributes()` 中调用 `as_rest_api_attributes()` 复用 REST 对象层级 | `doc/graphql.rst`、`github/RepositoryDiscussion.py` | [08](../concepts/08-graphql-and-openapi.md) |
| F-073 | `OPENAPI.md` 定义类→schema（类 docstring 列 `/components/schemas/...`）与方法→路径（`:calls:` 注解决定）的双向映射；归属类由路径中最深命名资源决定，集合读/创建在父类，自我变更在子类 | `OPENAPI.md`「PyGithub ↔ OpenAPI Mapping」 | [08](../concepts/08-graphql-and-openapi.md) |
| F-074 | `OPENAPI.md` 给出 4 步预测法：识别归属类 → 由 HTTP 动词与路径后缀推方法名 → 由响应类型推返回类型 → 由请求体推位置参数与 `Opt[T] = NotSet` 参数 | `OPENAPI.md`「Step 1–4」 | [08](../concepts/08-graphql-and-openapi.md) |
| F-075 | `ARCHITECTURE.md` 规定类文件 10 段式布局、成员顺序（`_initAttributes` → dunder → `@property` → public methods → `_useAttributes`）、`:calls:` 与 `assert` 校验以及 `TYPE_CHECKING` 双导入模式；文件首部使用 `from __future__ import annotations` | `ARCHITECTURE.md`「Naming and Structuring Conventions」 | [00](../concepts/00-introduction.md) · [02](../concepts/02-object-model.md) |
| F-076 | `async/pyproject.toml` 声明发行包 `PyGithub-asyncio`，依赖 `niquests>=3.12,<4`；快照的 `async/` 目录仅含生成器、配置与说明，不含 `githubasyncio/` 生成物 | `async/pyproject.toml`、`find async` 实测 | [09](../concepts/09-async-generation.md) |
| F-077 | `.github/workflows/ci.yml` 与 `_build-pkg.yml` 在生成/构建 async 包前执行 `scripts/sync_async.sh` 与 `python async/scripts/generate_async.py`（6513 行）；`doc/async.rst` 说明生成器做 AST + 正则变换并运行 `ruff` | `.github/workflows/ci.yml`、`.github/workflows/_build-pkg.yml`、`doc/async.rst` | [09](../concepts/09-async-generation.md) |
| F-078 | `doc/async.rst` 给出同步→异步六条规则：改导入、`await` 网络方法、`await` 懒加载属性、`async for`、`getitem()` 替代 `[]`、`async with`；同步用 `threading.Lock`，异步用 `asyncio.Lock`，两者不可混用 | `doc/async.rst` | [09](../concepts/09-async-generation.md) |
| F-079 | `tests/Framework.py` 使用 `unittest` + `vcrpy` + 自定义 `VcrSerializer` 读取 `tests/ReplayData/*.txt` 磁带；按方法、URL、请求头与 JSON 请求体匹配，并要求所有录制请求被使用；`tests/ReplayDataFiles.py` 检查孤儿磁带 | `ARCHITECTURE.md`「Testing」、`tests/Framework.py` | [09](../concepts/09-async-generation.md) |
| F-080 | 文档口径漂移三处：`doc/async.rst` 规则 1 写 `from github.asyncio import Github`，同页示例、`async/README.md` 与 `async/pyproject.toml` 用 `githubasyncio`；`OPENAPI.md` 提及的根目录 `OPENAPI.MISSING.md` 在快照中不存在；`OPENAPI.md` 的 535 实现数与本快照 `:calls:` 去重 560 组为不同快照与口径 | 跨文件核对实测 | [09](../concepts/09-async-generation.md) · [10](../concepts/10-insights-and-patterns.md) |

## V 门对抗审查与勘误记录

| # | 视角 | 攻击点 | 处置 |
|---:|---|---|---|
| 1 | 魔鬼代言人 | `ARCHITECTURE.md` 称默认 `lazy=False` 时对象创建即补全，而 `MainClass.get_repo()` 只拼 URL 不请求，两者表述存在冲突 | 采纳：在 [03 懒加载](../concepts/03-lazy-loading.md) 与 F-037、F-038 明确 `get_repo()` / `get_user(login)` 的特例，不把默认非懒等同于「所有入口立即发请求」 |
| 2 | 魔鬼代言人 | 把 `OPENAPI.md` 的 535/1111 当作当前快照覆盖率，与 `:calls:` 去重 560 组冲突，且 `OPENAPI.MISSING.md` 缺席 | 采纳：F-011 与 F-012 分列统计口径，F-080 登记漂移；首页「已知边界」显式声明不可混用 |
| 3 | 新人视角 | `ARCHITECTURE.md` 要求 `from __future__ import annotations`、setuptools 后端，与 SpecWeave 治理红线相反，读者易误用 | 采纳：首页与 F-075 明确「上游规范只对上游工程有效，不外推为 SpecWeave 治理规则」 |
| 4 | 新人视角 | 照抄 `doc/async.rst` 规则 1 的 `from github.asyncio import Github` 会得到不可导入路径 | 采纳：F-080 与 [09 异步包](../concepts/09-async-generation.md) 给出以 `async/README.md`、`async/pyproject.toml` 为准的结论 |
| 5 | 老板视角 | 本包基于静态快照，未安装依赖、未跑测试、未发远程请求，教学代码存在运行期失真风险 | 采纳：首页与本页显式声明「未实机验证」与 `stale_after: 2027-06-30` |
| 6 | 未来视角 | `api_version` 可能被具体方法降级；`2026-03-10` 常量已出现，限流节流默认参数与 GitHub 策略强耦合 | 采纳：F-019、F-022 与 [04 HTTP 层](../concepts/04-http-and-requester.md) 记录降级提示与策略耦合边界 |

## 相关

- 返回：[知识包首页](../index.md)
- 同组相邻：[GitHub 平台（Gist/Actions）](../../github/index.md) · [GitHub CLI](../../github/github-cli/index.md) · [GitHub MCP Server](../../github-mcp-server/index.md)
