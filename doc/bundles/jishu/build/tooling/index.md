---
okf_version: "0.2"
type: group
title: "🔧 通用开发工具"
description: "不绑定特定生态、可独立服务任意项目的通用开发工具"
---

# 🔧 通用开发工具（Tooling）

本组存放**不依附于特定大生态、可独立服务任意项目**的通用开发工具。

> **准入标准**：如果一个工具主要服务于某个特定生态（如 conda-pack 主要服务 conda 用户、sphinx-docker-images 主要服务 sphinx 用户），则归入对应生态组；只有跨生态、可独立使用的工具才归入本组。

## 学习路径

按 **项目脚手架 → 执行引擎 → 任务集合 → CI 集成** 的工具链顺序学习：

| 顺序 | 知识包 | 一句话简介 |
|------|--------|-----------|
| 1 | [ninja](ninja/index.md) | Ninja 极速构建系统——Node-Edge二分图依赖模型、关键路径并行调度、mtime增量构建、depfile头依赖追踪、dyndep动态依赖、CMake/Meson后端引擎 |
| 2 | [copier](copier/index.md) | 项目模板渲染与更新——Jinja2 沙箱渲染、交互式问卷、Git 版本管理、三向合并更新、条件任务/迁移、Python API 集成 |
| 3 | [pyinvoke](pyinvoke/index.md) | PyInvoke 任务自动化引擎——Pythonic 的 CLI 任务定义、Context 对象、Collection 命名空间、Runner 执行模型、Watcher 文件监控、Terminal IO |
| 4 | [invocations](invocations/index.md) | PyInvoke 官方任务集合——打包发布、测试（pytest）、文档（Sphinx）、CI 自动化、代码检查格式化、自动文档组合模式 |
| 5 | [github-problem-matcher](github-problem-matcher/index.md) | GitHub Actions 错误注解——Problem Matcher JSON 模式、正则捕获组、测试验证、将编译器/linter 错误在 PR 中高亮显示 |
| 6 | [podman-container-tools](podman-container-tools/index.md) | Podman 无守护进程容器引擎——OCI容器/Pod管理、rootless安全模式、Docker兼容CLI、Kubernetes YAML原生支持、双引擎(ABI/Tunnel)架构、REST API |
| 7 | [maple-font](maple-font/index.md) | Maple Mono v8 等宽编程字体构建系统——ResolvedConfig/BuildPlan 双层配置、阶段化流水线、OpenType Feature AST 生成、源准备期特征冻结、Nerd Font 三基座、四语种 CJK 合并、可选阶段缓存 |
| 8 | [mise](mise/index.md) | mise 开发工具链一体化——一份 mise.toml 统一 dev tools（1,000+ 工具/多后端）、环境变量（[env] 指令与模板）、任务运行器（依赖并行/新鲜度缓存/monorepo 路径任务）与 bootstrap；含配置层级、激活/垫片双通道、信任模型与 AI Agent（hook-env / MCP）接入 |

```{toctree}
:hidden:
:maxdepth: 7

ninja/index
copier/index
pyinvoke/index
invocations/index
github-problem-matcher/index
nuitka/index
podman-container-tools/index
maple-font/index
mise/index
```
