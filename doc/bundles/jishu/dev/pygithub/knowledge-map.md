---
type: KnowledgeMap
title: PyGithub 知识包知识地图
description: 三层知识结构（事实层 / 机制层 / 迁移层）、概念依赖图、五条洞察与推荐学习路径
tags: [pygithub, knowledge-map, overview]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# PyGithub 知识包知识地图

## 三层知识结构

```mermaid
flowchart TB
    subgraph L3["迁移层（洞察 / 模式 / 选型）"]
      I["10 洞察与可迁移模式<br/>I-01~I-05 · P-1~P-5"]
      V["可视化学习站<br/>visual-wiki.html"]
    end
    subgraph L2["机制层（怎么运转）"]
      M1["02 对象模型与属性模式<br/>三基类 · Attribute · NotSet/None"]
      M2["03 懒加载与条件更新<br/>完成态机 · withLazy · ETag"]
      M3["04 HTTP 层 Requester<br/>节流 · 重定向 · 白名单 · 限流头"]
      M4["05 认证策略<br/>七种 Auth · JWT · 自动刷新"]
      M5["06 分页抽象<br/>Link / pageInfo 双模"]
      M6["07 异常体系与重试<br/>createException · GithubRetry"]
      M7["08 GraphQL 与 OpenAPI 映射<br/>as_rest_api_attributes · 4 步预测"]
      M8["09 异步包生成与迁移<br/>AST 镜像 · 六条规则"]
    end
    subgraph L1["事实层（是什么）"]
      F0["00 定位与架构总览"]
      F1["01 快速上手"]
      FR["references/ 事实台账 · 源码地图 · 速查表"]
      EX["examples/ 4 个实战示例"]
    end
    L1 --> L2 --> L3
```

## 概念依赖图

```mermaid
flowchart LR
    A00["00 定位与架构"] --> A01["01 快速上手"]
    A01 --> A02["02 对象模型"]
    A02 --> A03["03 懒加载与条件更新"]
    A01 --> A04["04 HTTP 层 Requester"]
    A03 --> A04
    A04 --> A05["05 认证策略"]
    A03 --> A06["06 分页抽象"]
    A04 --> A07["07 异常体系与重试"]
    A02 --> A08["08 GraphQL 与 OpenAPI"]
    A06 --> A08
    A02 --> A09["09 异步包生成"]
    A04 --> A09
    A03 --> A10["10 洞察与模式"]
    A05 --> A10
    A07 --> A10
    A08 --> A10
    A09 --> A10
```

## 五条核心洞察

| 编号 | 一句话 | 详见 |
|---|---|---|
| I-01 | 对象不是快照，而是带 URL 的延迟计算句柄：属性访问才是请求边界 | [10](concepts/10-insights-and-patterns.md) · [03](concepts/03-lazy-loading.md) |
| I-02 | Requester 是唯一策略收敛点：节流、重定向、限流与异常全部不散落在资源类 | [04](concepts/04-http-and-requester.md) |
| I-03 | 同步单一真相 + AST 生成镜像：181 个模块一次编辑，异步代价是构造不可 await | [09](concepts/09-async-generation.md) |
| I-04 | `:calls:` / `:graphql:` 注解把 API 覆盖率变成可机器 diff 的清单，而非手写表格 | [08](concepts/08-graphql-and-openapi.md) |
| I-05 | Auth 决定能力维度而非仅登录方式：App JWT 需换 installation token 才能进入对象图 | [05](concepts/05-authentication.md) |

## 推荐学习路径

| 目的 | 路径 |
|---|---|
| 马上上手 | 00 → 01 → 示例·首个仓库与 Issue 工作流 |
| 理解对象为何按需发请求 | 02 → 03 → 示例·懒加载与分页组合 |
| 辨识认证与权限边界 | 05 → 04 → 示例·GitHub App 安装令牌接入 |
| 排查限流、节流与异常 | 04 → 07 → [常量、认证与异常速查](references/cheatsheet.md) |
| 贡献代码或迁移异步 | 02 → 08 → 09 → 10 → 本页 |

## 速查入口

- [常量、认证与异常速查](references/cheatsheet.md)
- [上游文档与源码地图](references/source-map.md)
- [事实台账与核验边界（F-001~F-080）](references/facts-and-verification.md)
- [可视化学习站（离线 HTML）](visual-wiki.html)

## 相关

- 返回：[知识包首页](index.md)
- 同组相邻：[GitHub 平台（Gist/Actions）](../github/index.md) · [GitHub CLI](../github/github-cli/index.md) · [GitHub MCP Server](../github-mcp-server/index.md)
