---
type: KnowledgeMap
title: GitHub MCP Server 知识包知识地图
description: 三层知识结构（事实层 / 机制层 / 迁移层）、概念依赖图、五条洞察与推荐学习路径
tags: [github-mcp-server, knowledge-map, overview]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T13:20:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T13:20:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# GitHub MCP Server 知识包知识地图

## 三层知识结构

```mermaid
flowchart TB
    subgraph L3["迁移层（洞察 / 模式 / 选型）"]
      I["10 洞察与可迁移模式<br/>I-01~I-05 · P-1~P-5"]
      G["09 企业治理与边界"]
    end
    subgraph L2["机制层（怎么运转）"]
      M1["02 认证体系<br/>PAT · OAuth · App 三选一"]
      M2["03 工具集、工具与技能"]
      M3["04 配置系统与优先级偏序"]
      M4["05 Scope 过滤与 Lockdown"]
      M5["06 传输协议与 HTTP 部署"]
      M6["07 特性标志与 Insiders"]
      M7["08 类型化 Schema 与错误"]
    end
    subgraph L1["事实层（是什么）"]
      F0["00 定位与架构总览"]
      F1["01 快速上手"]
      FR["references/ 事实台账 · 文档地图 · 速查表"]
      EX["examples/ 4 个实战示例"]
    end
    L1 --> L2 --> L3
```

## 概念依赖图

```mermaid
flowchart LR
    A00["00 定位与架构"] --> A01["01 快速上手"]
    A01 --> A02["02 认证体系"]
    A01 --> A03["03 工具集与技能"]
    A01 --> A04["04 配置系统"]
    A02 --> A05["05 Scope 与 Lockdown"]
    A03 --> A04
    A04 --> A06["06 传输与 HTTP"]
    A03 --> A07["07 特性标志"]
    A04 --> A07
    A06 --> A08["08 Schema 与错误"]
    A07 --> A08
    A02 --> A09["09 企业治理"]
    A05 --> A09
    A05 --> A10["10 洞察与模式"]
    A08 --> A10
    A09 --> A10
```

## 五条核心洞察

| 编号 | 一句话 | 详见 |
|---|---|---|
| I-01 | 工具面即权限面：把最小权限前移到工具清单，上下文与可执行面同时收敛 | [10](concepts/10-insights-and-patterns.md) |
| I-02 | 配置是带优先级的偏序而非并集：read-only 与 exclude 定义上界，lockdown 在 HTTP 只能收紧 | [04](concepts/04-configuration.md) |
| I-03 | 认证、授权、注入过滤是三层互不替代的边界：Lockdown 是内容过滤，不是授权边界 | [05](concepts/05-scope-and-security.md) |
| I-04 | 从工具列表走向工作流：toolsets → skills → MCP Apps，演进方向是收拢而非扩张 | [03](concepts/03-toolsets-and-tools.md) · [07](concepts/07-feature-flags.md) |
| I-05 | 渐进增强靠显式协议白名单：未知版本按 legacy 处理，不因版本号更大就当支持 | [08](concepts/08-tool-schema-and-errors.md) |

## 推荐学习路径

| 目的 | 路径 |
|---|---|
| 马上上手 | 00 → 01 → 示例·最小权限只读接入 |
| 团队 / CI 落地 | 02 → 04 → 05 → 示例·Docker OAuth 与企业版接入 |
| 自托管 HTTP | 06 → 04 → 示例·自托管 Streamable HTTP |
| 理解安全与治理 | 02 → 05 → 09 → 10 |
| 理解工程与协议设计 | 03 → 07 → 08 → 本页 |

## 速查入口

- [CLI 参数、环境变量与 HTTP 头速查](references/cli-and-headers-cheatsheet.md)
- [上游文档与源码地图](references/official-docs-map.md)
- [事实台账与核验边界（F-001~F-080）](references/facts-and-verification.md)
- [可视化学习站（离线 HTML）](visual-wiki.html)

## 相关

- 返回：[知识包首页](index.md)
- 同组相邻：[GitHub 平台（Gist/Actions）](../github/index.md) · [GitHub CLI](../github/github-cli/index.md)
