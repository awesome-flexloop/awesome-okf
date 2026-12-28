---
okf_version: "0.2"
type: group
title: "🔧 开发工具与开源协作"
description: "开发工具与开源协作实践——Git 版本控制与团队协作、Git 进阶、网盘同步、GitHub 平台（Gist/Actions/CLI/MCP Server/PyGithub）、开源项目参与与写作指南、Plane 项目管理自托管、钉钉工作区 CLI、SkylineVPN CLI 发行工程、SkylineVPN 规则清单仓"
---

# 🔧 开发工具与开源协作

本分组覆盖 Git 版本控制、GitHub 平台与开源实践主题：既有束源自简书连载《开源的世界》（nb/40234132）转化（2020 年前后教程整理），另含 2026 年新增的 Git 进阶用法与 Git + 网盘同步工作流束，遵循 [OKF v0.2 规范](https://github.com/awesome-flexloop/awesome-okf)。

## 束清单

| 束 | 简介 | 入口 |
|----|------|------|
| **Git** | Git 学习路线、Git Flow 分支模型与团队协作、下载加速与容量限制解除 | [git/](git/index.md) |
| **Git 进阶** | git clone 高级用法等进阶主题（浅克隆/镜像/部分克隆/性能调优） | [git-advanced/](git-advanced/index.md) |
| **Git + 网盘同步** | Git 裸仓库 + 百度网盘跨设备同步工作流（目录结构/锁机制/冲突检测/备份恢复） | [git-baidu-sync/](git-baidu-sync/index.md) |
| **GitHub** | Gist 代码片段分享、GitHub Actions 工作流、GitHub CLI 命令行工具 | [github/](github/index.md) |
| **GitHub MCP Server** | 把 AI 工具接入 GitHub 的权限、协议与治理——本地 stdio/HTTP 与远程 Streamable HTTP 双形态、PAT/OAuth PKCE/GitHub App 三选一认证、工具面即权限面、配置偏序与 Lockdown 边界、协议版本分水岭与企业治理 | [github-mcp-server/](github-mcp-server/index.md) |
| **PyGithub** | Python 访问 GitHub REST/GraphQL API 的面向对象客户端——Completable 延迟句柄与 NotSet/None 三态、Requester 唯一策略收敛、七种 Auth、PaginatedList 双模分页、OpenAPI 映射法与 AST 生成异步镜像 | [pygithub/](pygithub/index.md) |
| **Opensource** | 开源参与指南、开启开源项目、README 模板、无版权图库、程序员常用网站、public-apis 公共 API 清单 | [opensource/](opensource/index.md) |
| **Plane** | 开源项目管理平台自托管教程——Community/Commercial/Airgapped 三套版本与 AGPL 边界、Work Items/Cycles/Modules 三层时间尺度、五视图与 Pages/Wiki、部署运维与选型边界 | [plane/](plane/index.md) |
| **钉钉工作区 CLI** | 面向人与 AI Agent 的钉钉命令行——命令契约模型、静态端点管线、20 个服务域、OAuth 多组织身份、输出与 Schema 契约、安全预览与审计、Agent 技能与事件、工程门禁与边界 | [dingtalk-workspace-cli/](dingtalk-workspace-cli/index.md) |
| **SkylineVPN CLI** | 封闭二进制的公开发行工程——命令行与平台矩阵、CI 束→dist→Release 双寻址拓扑、安装期双哈希校验、命中数断言与递归泄漏扫描、身份锁与发布门、信任边界 | [skylinevpn-cli/](skylinevpn-cli/index.md) |
| **SkylineVPN 规则清单仓** | 单文件规则数据仓——三节规则格式（后缀/精确/正则）、gfwlist 上游消化、父后缀吸收归约、叠加层并集、日期 tag + latest 双通道发布与固定下载地址 | [skylinevpn-proxylist/](skylinevpn-proxylist/index.md) |

## 学习路径建议

1. **版本控制**：git（学习路线 → 分支模型导论 → 团队实战）→ git-advanced（clone 进阶）→ git-baidu-sync（跨设备同步工作流）
2. **平台协作**：github（Gist 轻量分享 → Actions 自动化 → GitHub CLI 命令行）→ github-mcp-server（双形态接入 → 认证互斥 → 工具集与配置偏序 → 权限与治理边界）→ pygithub（对象图与懒加载 → Requester 策略收敛 → 认证与分页 → 异步镜像）
3. **开源实践**：opensource（参与贡献 → 开启项目 → README 写作 → 图库与网站资源）
4. **项目协作平台**：plane（定版本 → 建三层工作模型 → 配视图与文档 → 部署与生产加固）
5. **产品与数据发布**：skylinevpn-cli（发行拓扑 → 暂存管线 → 身份与泄漏门 → 发布 Runbook）→ skylinevpn-proxylist（规则格式 → 上游消化 → 归约 → 固定下载地址）
6. **交叉阅读**：git 的分支模型配合 github 的 Actions 触发事件、opensource 的贡献流程构成「开源协作全链路」；plane 承接「代码协作之上的任务与进度协作」，其 GitHub/GitLab 集成与 github 束互补；skylinevpn-cli 把 github 束的 Release 概念推进到完整的供应链门禁

```{toctree}
:hidden:
:maxdepth: 7

git/index
git-advanced/index
git-baidu-sync/index
github/index
github-mcp-server/index
pygithub/index
opensource/index
plane/index
dingtalk-workspace-cli/index
skylinevpn-cli/index
skylinevpn-proxylist/index
```
