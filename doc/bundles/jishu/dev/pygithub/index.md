---
okf_version: "0.2"
type: bundle
title: "PyGithub 知识包：把 GitHub REST/GraphQL API 变成有句柄、有策略的对象图"
description: "基于 PyGithub/PyGithub 上游快照 c46b502（2026-12-09）的系统化中文教程：GithubObject 三基类与懒加载句柄、NotSet/None 三态参数、Requester 唯一策略收敛、七种 Auth 策略、PaginatedList 双模分页、异常与限流退避、OpenAPI 映射法、AST 生成异步包"
tags: [pygithub, pygithub-asyncio, github, github-api, rest, graphql, python, requests, niquests, lazy-loading, openapi, 开源源码]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: pygithub-repo
    resource: https://github.com/PyGithub/PyGithub
    title: "PyGithub/PyGithub 上游快照 c46b502（2026-12-09）README、ARCHITECTURE.md、OPENAPI.md、doc/ 与 github/ 源码（采集于 2026-12-28）"
  - id: pygithub-docs
    resource: https://pygithub.readthedocs.io/en/stable/
    title: "PyGithub 官方 Read the Docs 文档站入口"
---

# PyGithub 知识包：把 GitHub REST/GraphQL API 变成有句柄、有策略的对象图

> **类型**：开源项目源码精读 + 心智模型 + 可迁移洞察（**stable**，OKF v0.2）
> **信源**：`PyGithub/PyGithub` 上游快照 `c46b502`（`main`，2026-12-09，标题 `Add async package PyGithub-asyncio (#3655)`，浅克隆 `--depth 1`，1552 个文件、32 MB）的 `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`pyproject.toml`、`doc/`、`github/`、`async/`、`tests/` 与 `.github/workflows/`，采集于 2026-12-28。全部事实编号 F-001~F-080 见 [事实台账与核验边界](references/facts-and-verification.md)。
> **核验边界**：只读静态核对，**未安装 PyGithub、未执行测试、未发起任何 GitHub 远程请求**；异步包 `githubasyncio/` 由 CI 构建期生成，源码快照中不含生成物。命令行行为与运行期输出以官方文档为准。

## 一句话定位

**PyGithub 是 Python 访问 GitHub REST API v3 的面向对象客户端**：把 HTTP 路径与 JSON 响应映射为 `GithubObject` 对象图，通过 `Requester` 统一处理认证、节流、重定向、限流与异常，并以 `PaginatedList` 统一 REST 与 GraphQL 的分页遍历 [^pygithub-repo] （F-001）。

它同时提供一条机器生成的异步镜像 `PyGithub-asyncio`：源码仓只维护同步实现，CI 在构建期用 AST + 正则脚本把 `github/` 每个模块转成 `githubasyncio/` 镜像 （F-076） （F-077）。

## 核心心智模型（先看这四张图）

```mermaid
flowchart LR
    A["业务代码<br/>Github(auth=...)"] --> B["MainClass.Github<br/>入口与工厂"]
    B --> C["Requester<br/>认证 · 节流 · 重试 · 重定向 · 限流头"]
    C --> D["requests / niquests Session<br/>HTTPAdapter 连接池"]
    D --> E["GitHub REST / GraphQL API"]
    B --> F["GithubObject 对象图<br/>Completable 句柄 · NonCompletable 内嵌"]
    F --> G["PaginatedList<br/>Link 头 / pageInfo 游标"]
    G --> C
```

1. **对象不是快照，而是带 URL 的延迟计算句柄**：`get_repo()` 只拼 URL 构造 `Repository`；属性 getter 经 `_completeIfNotSet` 在首次访问时发 GET 补全，条件 GET（`update()`）用 ETag 复用未变更资源 （F-030） （F-031） （F-032） （F-037）。
2. **三态参数把「省略」与「清空」分开**：`NotSet` 从请求体剔除，`None` 会被序列化发送，`Opt[T] = T | _NotSetType` 把这一语义固化到类型签名 （F-026） （F-027）。
3. **Requester 是唯一策略收敛点**：默认 0.25s 请求间隔与 1.0s 写间隔、跨主机 302 剥离 `Authorization`、301 拒绝协议/主机变更、403 限流退避与 `RateLimitExceededExceedsMaxWait` 全部集中在 HTTP 层，资源类只声明 `:calls:` / `:graphql:` （F-043） （F-044） （F-045） （F-070）。
4. **同步单一真相 + AST 生成镜像**：181 个同步模块是唯一手写源；`sync_async.sh` + `generate_async.py`（6513 行）在 CI 生成异步包，代价是构造函数不可 await 使 `lazy=True` 在异步下失效 （F-003） （F-076） （F-077） （F-035）。

## 文档结构

### concepts/ — 核心概念（11 篇，含索引）

| 文档 | 主题 |
|---|---|
| [00 定位与架构总览](concepts/00-introduction.md) | 项目定位、快照规模、依赖与可选依赖、模块布局、四层架构 |
| [01 快速上手](concepts/01-quickstart.md) | 安装、第一个请求、上下文管理、GHES 接入、调试日志与脱敏 |
| [02 对象模型与属性模式](concepts/02-object-model.md) | 三基类、`Attribute` 协议、`_make*Attribute` 助手、双导入模式、NotSet/None |
| [03 懒加载与条件更新](concepts/03-lazy-loading.md) | 完成态机、`withLazy`、条件 GET、分页属性、同步与异步差异 |
| [04 HTTP 层 Requester](concepts/04-http-and-requester.md) | 请求管线、节流、重定向与主机白名单、限流头、调试帧缓冲 |
| [05 认证策略](concepts/05-authentication.md) | 七种 Auth、JWT 签名与自动刷新、`WithRequester`、能力边界 |
| [06 分页抽象](concepts/06-pagination.md) | REST `Link` 与 GraphQL `pageInfo` 双模、`totalCount` 探测、`pages()` |
| [07 异常体系与重试](concepts/07-errors-and-retry.md) | `createException` 映射、`GithubRetry` 主/次限流退避、`max_rate_limit_wait` |
| [08 GraphQL 与 OpenAPI 映射](concepts/08-graphql-and-openapi.md) | `as_rest_api_attributes`、6 个 GraphQL 入口、4 步路径→方法预测法 |
| [09 异步包生成与迁移](concepts/09-async-generation.md) | AST 生成流水线、同步→异步六条规则、锁与 `lazy` 差异 |
| [10 洞察与可迁移模式](concepts/10-insights-and-patterns.md) | 五条核心洞察 I-01~I-05 与五个 L1 可迁移模式 P-1~P-5 |

### examples/ — 实战示例（4 篇，含索引）

| 文档 | 说明 |
|---|---|
| [首个仓库与 Issue 工作流](examples/first-repo-and-issues.md) | 认证、只读查询、创建 Issue、异常捕获与资源释放 |
| [GitHub App 安装令牌接入](examples/app-installation-auth.md) | `AppAuth` / `GithubIntegration` / `AppInstallationAuth` 三条路径与刷新语义 |
| [懒加载与分页组合](examples/lazy-and-pagination.md) | 低请求预算遍历、`totalCount` 探测成本、`pages()` 与条件 `update()` |
| [从 OpenAPI 路径推导方法](examples/openapi-to-method.md) | 以 `POST .../sub-issues` 与 `Autolink` 演示 4 步预测法 |

### references/ — 信源与速查（3 篇，含索引）

| 文档 | 说明 |
|---|---|
| [事实台账与核验边界](references/facts-and-verification.md) | F-001~F-080 编号台账、V 门对抗审查与勘误、未实机验证说明 |
| [上游文档与源码地图](references/source-map.md) | `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`doc/`、`github/`、`async/`、`tests/` 阅读入口 |
| [常量、认证与异常速查](references/cheatsheet.md) | 默认值、认证决策表、异常映射表、分页与重试参数对照 |

### 其他

| 文档 | 说明 |
|---|---|
| [知识地图](knowledge-map.md) | 三层知识结构、概念依赖图、洞察表与学习路径 |
| [可视化学习站（单文件离线）](visual-wiki.html) | 零外部请求交互式 HTML：架构图、懒加载请求模拟器、对象模型判定器、认证决策器、OpenAPI 方法预测器、异常/重试模拟器、NotSet/None 构造器与自检清单（localStorage 保存进度） |
| [变更日志](log.md) | 建包过程、对抗审查与质量门记录 |

## 阅读顺序建议

1. **只想马上用**：00 → 01 → 示例·首个仓库与 Issue 工作流
2. **要理解对象为何「不取不发」**：02 → 03 → 示例·懒加载与分页组合
3. **要辨识认证与权限边界**：05 → 04 → 示例·GitHub App 安装令牌接入
4. **要排查限流与异常**：04 → 07 → 常量、认证与异常速查
5. **要贡献代码或做异步迁移**：02 → 08 → 09 → 10 → 知识地图

## 已知边界与未验证项

- **未实机执行**：本包基于上游快照 `c46b502`（2026-12-09）的源码与文档静态阅读；未安装 `PyGithub` 或 `PyGithub-asyncio`、未运行 `pytest`、未调用 GitHub REST/GraphQL 端点。所有代码示例摘自上游官方文档，运行期行为以官方为准。
- **异步生成物缺席**：`async/` 目录仅含生成器 `generate_async.py`（6513 行）、打包配置与说明；`githubasyncio/` 镜像由 `scripts/sync_async.sh` 与 CI 生成，不在只读快照中。本包对异步行为的描述以 `doc/async.rst` 与 `async/README.md` 为准。
- **动态统计口径**：181 个 `github/*.py`、220 个类定义（65 个 `CompletableGithubObject`、101 个 `NonCompletableGithubObject`）、628 行 `:calls:`（去重 560 组 VERB PATH）、14 处 `:graphql:`、1134 行 `assert`、152 个顶层测试文件、1026 个回放文件均为 `c46b502` 快照的机械统计；`OPENAPI.md` 记录的 737 paths / 875 schemas / 1111 操作 / 535 实现对应更早的 OpenAPI 快照，两套数字不可混用。
- **文档口径漂移**：`doc/async.rst` 规则 1 的 `from github.asyncio import Github` 与同页示例、`async/README.md`、`async/pyproject.toml` 的 `githubasyncio` 不一致；`OPENAPI.md` 提及的根目录 `OPENAPI.MISSING.md` 在快照中不存在；详见 [事实台账](references/facts-and-verification.md) F-080。
- **上游约定边界**：`ARCHITECTURE.md` 与 `pyproject.toml` 中的 `from __future__ import annotations`、setuptools 后端、ruff 配置均只对 PyGithub 上游工程有效，不自动成为 SpecWeave 的治理规则 （F-005） （F-075）。
- **时效**：`stale_after: 2027-06-30`；`Consts.py` 已同时出现 `API_VERSION_2022_11_28` 与 `API_VERSION_2026_03_10`，使用前请回查上游最新 API 版本说明 （F-018）。

## 主题关联

- 所属分组：[开发工具与开源协作（dev）](../index.md)
- 同域相邻：[GitHub 平台（Gist/Actions）](../github/index.md) · [GitHub CLI](../github/github-cli/index.md) · [GitHub MCP Server](../github-mcp-server/index.md)
- 语言与生态参照：[Python 语言核心](../../python/index.md) · [FastAPI](../../web/fastapi/index.md)

[^pygithub-repo]: PyGithub/PyGithub 仓库 `README.md`、`ARCHITECTURE.md`、`OPENAPI.md`、`doc/` 与 `github/` 源码，快照 `c46b502`，采集于 2026-12-28。
[^pygithub-docs]: PyGithub 官方 Read the Docs 文档站。

```{toctree}
:hidden:
:maxdepth: 2

concepts/index
knowledge-map
examples/index
references/index
log
```
