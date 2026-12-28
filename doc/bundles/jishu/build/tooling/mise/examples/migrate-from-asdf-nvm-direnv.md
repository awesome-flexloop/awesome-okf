---
type: Example
title: 从 asdf / nvm / direnv / Make 迁移示例
description: 双轨迁移路径——一边把现有 .tool-versions/.nvmrc/.envrc/Makefile 接到 mise，一边让同事继续用旧工具；分阶段替换与回退
tags: [mise, example, migration, asdf, nvm, direnv, make]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 从 asdf / nvm / direnv / Make 迁移示例

覆盖概念：[后端与 Registry](../concepts/03-backends.md) · [环境变量](../concepts/04-environments.md) · [任务系统基础](../concepts/06-tasks.md) · [激活与垫片](../concepts/08-activation-and-shims.md)

## 迁移策略：新旧双轨

```mermaid
flowchart LR
    A["现状<br/>.tool-versions · .nvmrc · .envrc · Makefile"] --> B["阶段 1 读旧格式<br/>mise 兼容读取"]
    B --> C["阶段 2 写 mise.toml<br/>逐项迁移"]
    C --> D["阶段 3 统一<br/>删旧文件 / 保留精确写回"]
    D --> E["阶段 4 可选<br/>任务/锁文件/CI"]
```

官方建议对 asdf → mise 采用**逐项目迁移**；迁移期间两个工具可以并存，**但不要共用 data 目录**。

## 1) asdf → mise

### 先看清现状

```sh
mise config ls                  # mise 会读到哪些文件
mise ls --current               # 当前选中的版本及来源
```

mise 直接读 `.tool-versions`；如果项目有 asdf 插件（`.tool-versions` 中不在 registry 的工具），确认这些工具在 mise 里怎么装：

```sh
mise tool ripgrep --backend     # 看 registry 选的后端
mise registry <tool>            # 该工具的后端列表
```

### 预览并转换

```sh
# 预览（不改文件）
mise generate config --tool-versions .tool-versions --dry-run

# 写入 mise.toml（会把插件工具写成 asdf: 或对应后端的显式标识）
mise generate config --tool-versions .tool-versions
```

转换后检查 `mise.toml` 里是否出现了费解的条目——很多 asdf 插件工具在 registry 里已有更好的后端（`aqua:`、`github:`、`npm:` 等），可以把 `asdf:owner/plugin` 改成更安全的后端（见 [03 后端](../concepts/03-backends.md)）。

### 让同事继续用 `.tool-versions`

```sh
# mise.toml 是主配置，但把版本同步写回 .tool-versions（精确版本）
mise use --path .tool-versions --pin node@24
```

注意：`.tool-versions` 不能写 mise-only 语法（`prefix:`、`sub:`、后端前缀）；同目录同时有 `mise.toml` 与 `.tool-versions` 时，`mise.toml` 对同名工具优先。

### 迁移后清理

- 卸载不再使用的 asdf 插件与版本；
- 把 shell 里的 `asdf` 初始化换成 `mise activate`（或 shims）；
- 更新 CI 与 README。

## 2) nvm / pyenv → mise

nvm/pyenv 的 `.nvmrc`、`.python-version` 是 **idiomatic version file**：mise 支持读取，但**默认不开启**。开启方式（相关设置名见 [Versions](https://mise.jdx.dev/dev-tools/versions.html#idiomatic-version-files)）：

```toml
# ~/.config/mise/config.toml（全局）
[settings]
idiomatic_version_file_enable_tools = ["node", "python"]
```

之后，目录里的 `.nvmrc` / `.python-version` 就会驱动 mise 的版本选择——项目零改动即可接入。

要正式迁移到 mise 配置：

```sh
cd my-project                    # 有 .nvmrc: 24
mise use node@24                 # 写 mise.toml，装 24 系列最新
mise use --pin node@24           # 若要写精确版本
rm .nvmrc                        # 确认 mise.toml 生效后删除（可选）
```

## 3) direnv → `[env]`

常见的 `.envrc`：

```sh
# 迁移前 .envrc
export NODE_ENV=development
export API_URL=http://localhost:8000
dotenv .env
PATH_add bin
PATH_add .venv/bin
```

等价的 `mise.toml`：

```toml
[env]
NODE_ENV = "development"
API_URL = "http://localhost:8000"
_.file = ".env"
_.path = ["bin"]
_.python.venv = { path = ".venv" }   # 比 PATH_add .venv/bin 更完整（创建/激活 venv）
```

若 `.envrc` 里有复杂 shell 逻辑（`source ./scripts/env.sh`、判断分支等）：

```toml
[env]
_.source = "./scripts/env.sh"        # 跑 bash 脚本并取其导出变量
```

并行运行 direnv 与 mise 时注意两者都会改 `PATH` 与变量——先在一个项目里验证，再逐步移除 `.envrc`。

## 4) Makefile → `[tasks]`

迁移前：

```make
.PHONY: build test lint ci

install:
	npm ci

build: install
	npm run build

test: install
	npm test

lint:
	npx eslint .

ci: lint test build
```

迁移后：

```toml
[tools]
node = "24"

[tasks.install]
sources = ["package.json", "package-lock.json"]
outputs = ["node_modules/.package-lock.json"]
run = "npm ci"

[tasks.build]
depends = ["install"]
sources = ["src/**", "package.json"]
outputs = ["dist"]
run = "npm run build"

[tasks.test]
depends = ["install"]
sources = ["src/**", "tests/**", "package.json"]
outputs = []
run = "npm test"

[tasks.lint]
sources = ["src/**", "eslint.config.*", "package.json"]
outputs = []
run = "npx eslint ."

[tasks.ci]
depends = ["lint", "test", "build"]
```

差异提醒：

- Make 的依赖是**顺序**的；mise 的 `depends` 可并行，顺序不保证——需要严格先后的用 run steps；
- Make 关心目标文件时间戳；mise 关心 `sources`/`outputs` 的修改时间与清单（或 BLAKE3 内容哈希），不要期望「某个 `.o` 文件」级别的编译图；
- 团队里还有人用 `make` 时，可以在 Makefile 里转调 `mise run`：`build: ; mise run build`。

## 迁移检查单

- [ ] `mise install` 在干净机器/CI 上能装齐所有工具
- [ ] `mise ls --current` 结果与旧工具一致
- [ ] `.env`/`.envrc` 的变量在 `mise env` 中可见（且没有把 secret 提交进库）
- [ ] 任务在没有激活 shell 的终端（`mise run`）与 CI 中通过
- [ ] 旧工具的初始化代码（asdf/nvm/direnv hook）已从 shell rc 移除或注释
- [ ] README / CONTRIBUTING / CI 配置更新
- [ ] 回退路径：保留旧文件一个迭代周期，或记录 `git revert` 点

## 相关概念

- [后端与 Registry](../concepts/03-backends.md)
- [环境变量](../concepts/04-environments.md)
- [生态对比、架构与选型](../concepts/13-ecosystem-and-comparison.md)