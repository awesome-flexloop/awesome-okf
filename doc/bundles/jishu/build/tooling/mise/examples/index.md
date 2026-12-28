---
type: Example
title: 示例索引
description: mise 实战示例目录——每个示例对应一组概念文档，提供可直接复制的 mise.toml 与命令序列
tags: [mise, examples, index]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 示例索引

本目录的 5 个示例都给出**可复制的完整 `mise.toml`** 与最小命令序列；示例中的版本号（`24`、`3.13` 等）是示意，请以 `mise ls-remote` 查到的版本为准。

| 示例 | 覆盖的概念 | 适合谁 |
|---|---|---|
| [多语言项目一键环境](polyglot-project.md) | tools、env、_.python.venv、lockfile | 第一次在一个真实项目里用 mise |
| [任务流水线与 Monorepo](task-pipeline-and-monorepo.md) | tasks、depends、sources/outputs 缓存、monorepo 路径任务 | 想用 mise 任务替代 Make / 脚本 |
| [CI 与 Docker 落地](ci-and-docker.md) | `mise install --locked`、mise-action、缓存、安装预配 | 要把 mise 接进 CI/容器 |
| [从 asdf / nvm / direnv / Make 迁移](migrate-from-asdf-nvm-direnv.md) | 双轨迁移、`.tool-versions`、idiomatic 文件 | 想渐进替换现有工具链 |
| [AI Coding Agent 接入](coding-agent-setup.md) | Claude Code hook、MCP、`MISE_SAFE`、预配链 | 让 Claude Code / Codex 正确使用 mise |

## 运行约定

示例命令均假设已安装 mise（见 [快速上手](../concepts/01-quickstart.md)）。在不激活 shell 的终端里，命令可以直接用；需要激活时在对应 shell 配置里加：

```sh
eval "$(~/.local/bin/mise activate bash)"   # bash；zsh/fish 见 08 激活与垫片
```

> **提示**：所有示例的 TOML 片段都是**完整可粘贴**的；示例之间默认互不依赖。**未实机执行**：本包制作环境未安装 mise，示例按官方文档语法编写，命令输出以官方文档为准。

```{toctree}
:hidden:
:maxdepth: 2

polyglot-project
task-pipeline-and-monorepo
ci-and-docker
migrate-from-asdf-nvm-direnv
coding-agent-setup
```