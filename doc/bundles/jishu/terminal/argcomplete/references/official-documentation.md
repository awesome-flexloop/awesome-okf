---
type: Reference
title: 官方文档登记
description: argcomplete 官网 https://kislyuk.github.io/argcomplete/ 的地址、构建来源、页面结构与关键结论出处。
tags: [argcomplete, reference, docs]
generated: { by: reference_agent/trae-glm, at: 2026-12-14T00:00:00+08:00 }
verified: { by: process:seven-concepts-v, at: 2026-12-14T00:00:00+08:00 }
status: stable
stale_after: 2027-06-14
sources:
  - id: argcomplete-docs
    resource: https://kislyuk.github.io/argcomplete/
    title: argcomplete 官方文档
---

# 官方文档登记

## 地址

- 文档站：<https://kislyuk.github.io/argcomplete/>
- 源码仓库：<https://github.com/kislyuk/argcomplete>
- 许可证页：Apache License 2.0（见仓库 `LICENSE.rst`）

## 构建来源

官网不是独立撰写的一套文档，而是仓库内 `docs/` 的 Sphinx 构建产物：

| 站点区块 | 来源文件 | 说明 |
|---|---|---|
| 首页正文（Installation、Synopsis、Specifying completers、Global completion、Activating global completion、Zsh Support、Python Support、Support for other shells、Common Problems、Debugging、Acknowledgments、Links、License） | `README.rst`（快照 15,036 B） | 逐段对应，官网即该文件的渲染；README 没有 Features、Shells、FAQ、Troubleshooting 等小节 |
| 首页引入指令 | `docs/index.rst`（293 B） | 仅做 `include`，另挂 autodoc 生成的 API 页与 `Changes.rst` 变更日志 |
| API 页 | `argcomplete/**.py` docstring | 由 autodoc 抽取 |
| 变更日志 | `Changes.rst`（19,675 B） | 版本沿革 |
| 示例 | `docs/examples/describe_github_user.py`（731 B） | 文档中「远端候选」示例的源码 |

由此可推出一条使用规则：**官网与本仓库 `README.rst` 内容等价**，核对实现细节时应回到源码，而不是把官网文字当作最终依据。

## 关键结论与出处

| 结论 | 出处 |
|---|---|
| 用 `eval "$(register-python-argcomplete my-python-app)"` 注册 | README「Synopsis」小节 |
| 全局补全依赖 `complete -D`，要求 bash ≥ 4.2；macOS 自带 bash 3.2 不支持，建议改用 zsh 或安装新版 bash | README「Global completion」小节（Bash version compatibility 提示） |
| zsh 最低版本为 5.1，并支持把 argparse 帮助串显示为补全描述 | README「Zsh Support」小节 |
| 只有 Linux 与 macOS 上的 bash 与 zsh 由维护者支持，其他 shell 的资源指向 `contrib` 目录 | README「Support for other shells」小节 |
| `_ARC_DEBUG` 会打乱 shell 侧命令行合成状态 | README「Debugging」小节 |
| 声明的最低 Python 版本为 3.11+ | README「Python Support」小节（与 `pyproject.toml` 的 `>=3.10` 不一致） |

## 使用边界

- 官网内容随主干更新，本页只把「与快照一致的结论」列为事实；快照创建后官网若有增补，不在本包覆盖范围。
- 页面中的安装命令以 bash 为主，zsh/fish/PowerShell 的差异需对照[多 shell 安装](../examples/04-multi-shell-setup.md)与源码中的 `shell_integration.py`。

## 相关概念

- [源码快照登记](source-snapshot.md)
- [各 shell 集成](../concepts/04-shell-integration.md)
- [公开 API 与协议变量速查](api-surface.md)
