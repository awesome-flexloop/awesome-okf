---
type: Concept
title: 后端与 Registry
description: mise 如何把工具短名解析到安装来源——后端家族与选择优先级、工具选项与别名、idiomatic 版本文件、从 asdf 迁移的差异点
tags: [mise, backends, registry, aqua, asdf, cargo, npm, tool-alias]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-backends
    resource: https://mise.jdx.dev/dev-tools/backends/
    title: "Backends"
  - id: mise-asdf
    resource: https://mise.jdx.dev/dev-tools/comparison-to-asdf.html
    title: "Migrating from asdf"
---

# 后端与 Registry

## 三个概念：identifier、backend、registry

- **Backend（后端）**：负责「列版本、下载或构建、定位可执行文件」的适配器。
- **标识符（identifier）**：`<backend>:<工具在 backend 内的名字>`，如 `github:BurntSushi/ripgrep`、`npm:prettier`、`core:node`。**任何标识符都不需要 registry 条目就能直接写进 `mise.toml`**。
- **Registry**：把短名（如 `ripgrep`、`node`）映射到后端列表的索引，官方宣称覆盖 1,000+ 工具；它只是「省得你写全名」。

```sh
mise use ripgrep@15                     # 交给 registry 挑后端
mise use github:BurntSushi/ripgrep@15   # 显式指定后端
mise tool ripgrep --backend             # 看实际用了哪个后端
mise registry ripgrep                   # 看 registry 给的后端顺序
mise backends ls                        # 当前 mise 支持的全部后端
```

## 后端家族

| 后端 | 装什么 | 示例 | 前提 |
|---|---|---|---|
| `packslip` | 带签名清单的发布 | `packslip:github.com/jdx/hk` | 发布者提供 packslip 清单（校验签名与每个产物摘要） |
| `aqua` | aqua registry 描述的发布产物 | `aqua:BurntSushi/ripgrep` | aqua registry 有条目（可带 checksum/签名/来源证明） |
| `github` / `gitlab` / `forgejo` | 各 forge 的 Release 资产 | `github:BurntSushi/ripgrep` | 有对应 OS/架构的发布资产 |
| `http` / `s3` | 你提供的 URL 上的归档 | `http:my-tool` + `url` 选项 | 下载地址；S3 还需 AWS 凭证 |
| `cargo` | Rust crate | `cargo:eza` | Rust；有 cargo-binstall 预编译更佳 |
| `go` | Go module | `go:github.com/DarthSim/hivemind` | Go |
| `npm` | npm 包 | `npm:prettier` | 多数包需要 Node.js 运行 |
| `pypi`（别名 `pipx:`） | Python 包 | `pypi:black` | uv 或 pipx，以及 Python |
| `gem` | Ruby gem | `gem:rubocop` | Ruby |
| `dotnet` | NuGet 上的 .NET 工具 | `dotnet:GitVersion.Tool` | .NET SDK 与工具所需运行时 |
| `spm` | Swift 包可执行文件 | `spm:nicklockwood/SwiftFormat` | Swift |
| `conda` | Conda 包及其依赖 | `conda:ffmpeg` | 无需额外工具链 |
| `nix`（实验） | nixpkgs 包 / 本地 flake | `nix:jq` | `experimental = true`；Linux x64 或 macOS arm64 |
| `vfox` | Lua 插件安装的工具 | `vfox:version-fox/vfox-cmake` | 需要信任插件代码 |
| `asdf`（旧式） | shell 脚本插件安装的工具 | `asdf:MetricMike/asdf-awscli` | Bash 与 Unix 工具；**Windows 不可用** |
| `core` | mise 内置工具（Node、Python 等） | `core:node` | 无需额外工具 |

> 注意：**`ubi:` 后端已移除**，用 `github:`（或 `gitlab:`、`http:`）替代（官方有 ubi 迁移指南）。语言类后端（cargo/go/npm/pypi/gem/dotnet）只装**命令行工具**，不管项目依赖——项目依赖仍在 `package.json`/`Cargo.toml`/`pyproject.toml` 里 [^mise-backends]。

### 官方推荐的「自选后端」优先级

当你自己挑后端时，按这个顺序选（从「只需 mise 且能校验下载」到「要工具链或执行插件代码」）：

1. `packslip:`（发布者签名清单，mise 校验签名与摘要）
2. `aqua:`（registry 配方给出资产名与 checksum/签名/来源证明）
3. `github:` / `gitlab:` / `forgejo:`
4. `http:` / `s3:`
5. `conda:`（无自包含发布但有 conda 通道）
6. 语言包后端（cargo/go/npm/pypi/gem/dotnet）
7. 插件（`vfox:` 或旧式 `asdf:`）——**插件是作者仓库的代码，以你的权限运行**

## 短名如何解析到后端

对 `ripgrep` 这样的短名，mise 依次检查 [^mise-backends]：

1. 环境变量 `MISE_BACKENDS_<TOOL>`（如 `MISE_BACKENDS_RIPGREP='github:BurntSushi/ripgrep'`）
2. `[tool_alias]` 里指名后端的条目（如 `node = "core:node"`）
3. 配置 `[plugins]` 里该工具的插件 URL
4. `mise.lock` 里记录的该工具后端（可服务所请求版本时）
5. 同名且已安装的插件（除非其后端被禁用）
6. registry 条目中第一个「在当前平台可运行、未被 `enable_backends`/`disable_backends` 排除、支持该版本」的后端

```toml
# 项目级固定后端（队友共享同一结果）
[tool_alias]
node = "core:node"
terraform = "aqua:hashicorp/terraform"

[tools]
node = "24"
```

相关设置：`disable_backends = ["asdf", "vfox"]` 禁用后端；`enable_backends = ["core", "aqua", "github"]` 白名单（核心工具走 `core`）。registry 条目还可以给后端设**版本边界**（例如某工具从 1.58.1 起改用 packslip），或给后端设 `max_version`。

## 工具选项、别名与平台条件

```toml
[tools]
"pypi:black[extras=jupyter]" = "24"          # 选项跟在名字后的方括号里
"npm:prettier" = "3"
node = { version = "24", postinstall = "corepack enable" }   # 安装后命令
"asdf:owner/plugin" = "1.0"
```

- **未知选项会让多数后端直接失败**——加选项前先看对应后端页面。
- `postinstall` 会在安装后执行脚本，因此含选项的工具体**需要信任**（见 [安全与信任模型](09-security-and-trust.md)）。
- 平台条件可用 `os` / `arch` 等字段限定条目只在某平台生效。

## Idiomatic 版本文件（兼容旧工具链）

除了 `mise.toml` 与 `.tool-versions`，mise 还能读取 `.nvmrc`、`.python-version`、`.ruby-version`、`.go-version`、`.java-version` 等「idiomatic version file」——**默认不开启**，开启后才读（相关设置见 [Idiomatic version files](https://mise.jdx.dev/dev-tools/versions.html#idiomatic-version-files)）。这让已有项目可以零改动接入：项目保留 `.nvmrc`，开发者在全局开启读取即可。

## 从 asdf 迁移的差异点

mise 能读 `.tool-versions`、能跑 asdf 插件，但**不能完全假装是 asdf** [^mise-asdf]：

| 维度 | asdf | mise |
|---|---|---|
| 安装目录 | asdf 自己的 data 目录 | mise 自己的 data 目录（`installs/<tool>/<version>`）；**不要共用** |
| 版本选择时机 | 每次调用经 shim 解析 | `activate` 在提示符时更新 `PATH`；也可用 shims |
| 插件与安全 | 插件是 shell 脚本，安装时以你的权限运行 | 多数 registry 工具走内置后端、无需插件；packslip/aqua 可校验 |
| Windows | 插件是 shell 脚本，不可原生用 | 原生支持 Windows（核心工具与后端）；asdf 后端在 Windows 不可用 |
| 无插件工具 | 必须找插件 | 用 registry 短名或显式后端（`npm:`、`cargo:`、`http:`…） |

迁移步骤（官方建议逐项目进行）：

```sh
mise config ls                               # 看 mise 如何读现有 .tool-versions
mise ls --current
mise install
mise exec -- node --version                  # 用项目里的某个工具验证
mise generate config --tool-versions .tool-versions --dry-run   # 预览转成 mise.toml
mise generate config --tool-versions .tool-versions             # 写入
```

在同事还用 asdf 的过渡期，可以继续维护共享的 `.tool-versions`：

```sh
mise use --path .tool-versions --pin node@24
```

注意：`.tool-versions` 里不要写 mise-only 请求（`prefix:`、`sub:`、带后端前缀的写法）；同一目录若同时有 `mise.toml`，后者对同名工具优先。

## 相关概念

- [Dev Tools 工具管理](02-dev-tools.md)
- [安全与信任模型](09-security-and-trust.md)
- [从 asdf / nvm / direnv / Make 迁移](../examples/migrate-from-asdf-nvm-direnv.md)

[^mise-backends]: Backends，<https://mise.jdx.dev/dev-tools/backends/>。
[^mise-asdf]: Migrating from asdf，<https://mise.jdx.dev/dev-tools/comparison-to-asdf.html>。