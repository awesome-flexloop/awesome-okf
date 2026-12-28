---
type: Concept
title: 环境变量
description: mise 的 [env] 系统——设置/取消变量、_.file/_.path/_.source 指令、Tera 模板与 shell 展开、required/default、tools=true 延迟求值、secrets 与脱敏
tags: [mise, env, environment-variables, dotenv, path, templates, secrets]
generated: { by: "agent:doubao-main", at: "2026-12-28T10:00:00+08:00" }
verified: { by: "process:official-docs-crosscheck", at: "2026-12-28T10:00:00+08:00" }
status: stable
stale_after: 2027-06-30
sources:
  - id: mise-env
    resource: https://mise.jdx.dev/environments/
    title: "Environment variables"
---

# 环境变量

mise 把「进入目录就有一致的环境变量」作为与 dev tools 并列的一等能力——过去这通常是 direnv 的活 [^mise-env]。`[env]` 会应用到：`mise exec -- <cmd>`、`mise run <task>`、激活的 shell、shim 启动的程序，以及 `mise en`（新开一个带环境的 shell）。

## 基本写法

```toml
[env]
NODE_ENV = "production"
PORT = 3000                 # 整数也接受
DEBUG = false               # 设为 false = 取消该变量（覆盖父目录或 shell 的值）
```

```sh
mise set NODE_ENV=development   # 写进最近的 mise.toml 的 [env]
mise set NODE_ENV               # 读值
mise set                        # 列出所有变量、值与来源文件
mise unset NODE_ENV             # 删除
mise env                        # 打印解析后的完整环境（含 PATH）
mise env --json                 # 给脚本用
mise env --dotenv               # dotenv 格式
```

`mise set` 还支持 `-E staging`（写 `mise.staging.toml`）、`-g`（写全局配置）、`--prompt` / `--stdin`（避免敏感值进 shell 历史）。

## 指令系统（`_` 表）

因为变量不能含嵌套表，mise 用名为 `_` 的表放「指令」：

```toml
[env]
_.file = ".env"
_.path = ["bin", "node_modules/.bin"]
_.source = { path = "scripts/env.sh", redact = true }
_.python.venv = { path = ".venv" }
```

| 指令 | 作用 | 常用选项 |
|---|---|---|
| `_.file` | 从文件加载变量：`.json/.yaml/.toml` 解析顶层键，其他按 dotenv 解析；支持 glob（`.env.*`） | `tools`、`redact`、`expand`、`find_up` |
| `_.source` | 跑一个 bash 脚本并取它导出的变量 | `tools`、`redact` |
| `_.path` | 把目录加到 `PATH`（默认在最前，优先于工具路径） | `tools`、`position = "append"` |
| `_.python.venv` | 指向 Python 虚拟环境（总是最后求值） | — |

- 指令**按书写顺序执行**，后写的可以使用前面变量；`_.python.venv` 永远最后。
- 相对路径相对**项目目录（config root）**解析，即使配置文件在 `.config/mise/` 或 `.mise/` 里。
- 路径可以用模板、`$VAR` 和 `~`。
- `_.file` 指向不存在的文件会**跳过且不报错**——适合可选的、不入库的 `.env`。
- `find_up = true` 会从项目目录逐级向上找 `.env`，适合 monorepo 根一份 `.env` 供所有子包使用。
- 注意：`[env]` 里写 `PATH = ...` 会被 `mise exec`/`mise env`/激活 shell 忽略，必须用 `_.path`。

## 默认值与必填项

```toml
[env]
NODE_ENV = { default = "development" }              # 已有非空值则保留
DATABASE_URL = { required = "请设置 PostgreSQL 连接串" }   # 必须由别处（.env / mise.local.toml / 父配置）提供
```

- `required = true` 或带提示字符串的写法：缺失时 `mise exec/run/env/set` 直接报错（含提示），激活的 shell 只打 WARN 不打断提示符。
- `required` 不能与 `value`/`default` 同时用。
- 需要脱敏的值标 `redact = true`，任务输出与 CI 日志中会打码。

## 模板与 shell 展开

值是 **Tera 模板**，同时支持类 shell 的 `$VAR` 展开（先渲染模板，再做展开）：

```toml
[env]
PROJECT_LIB = "{{config_root}}/lib"
LD_LIBRARY_PATH = "{{env.PROJECT_LIB}}:${LD_LIBRARY_PATH:-}"
```

| 语法 | 结果 |
|---|---|
| `{{config_root}}` | 项目目录（配置文件所在 config root） |
| `{{env.NAME}}` | 读取变量 |
| `{{cwd}}` | 当前工作目录 |
| `$VAR` / `${VAR}` | 变量值 |
| `${VAR:-default}` | 未设置或为空时用默认值 |
| `${VAR-default}` | 仅在未设置时用默认值 |
| `${VAR:-}` | 未设置时展开为空串，不告警 |
| `$$` | 字面 `$` |

未定义且无默认值的变量会原样保留并告警；可用 `env_shell_expand = false` 关闭展开。完整模板上下文与过滤器（含 `exec()`）见 [Templates](https://mise.jdx.dev/templates.html)。

## 延迟求值：`tools = true`

mise 在加载工具**之前**解析 `[env]`（这样环境变量能影响工具安装，比如源码构建的 `CFLAGS`）。若要引用工具提供的东西（版本号、`PATH` 等），加 `tools = true` 让它延后到工具加载后求值：

```toml
[env]
NODE_VERSION = { value = "{{ tools.node.version }}", tools = true }
_.path = { path = "{{env.GEM_HOME}}/bin", tools = true }
```

`tools = true` 适用于变量、`_.file`、`_.path`、`_.source` 和插件指令；`_.python.venv` 不接受该选项（它本来就最后求值）。

## 优先级

同一变量在多份配置中出现时：

1. `mise.local.toml` > `mise.toml`
2. 使用配置环境（如 `MISE_ENV=dev`）时：`mise.dev.local.toml` > `mise.local.toml` > `mise.dev.toml` > `mise.toml`
3. 项目配置 > 父目录配置
4. 任何项目配置 > 全局配置（`~/.config/mise/config.toml`）

配置按「低优先级 → 高优先级」顺序求值，同一文件内按书写顺序，因此后写的值可以引用前面的值。

## 任务级 env

任务的 `env` 只作用于该任务，语法与 `[env]` 完全一致：

```toml
[tasks.print]
env = { MY_VAR = "my variable", _.file = ".env.print" }
run = "echo $MY_VAR"
```

## 配置环境（多套环境切换）

用 `MISE_ENV=dev` 或 `mise -E dev ...` 选择配置环境：mise 会在每层目录额外加载 `mise.<env>.toml` / `config.<env>.toml`（如 `mise.production.toml`），并支持 `mise.<env>.local.toml` 做本机覆盖。父目录的 `mise.dev.toml` 不会覆盖子目录的普通 `mise.toml`——环境文件是在同一层级内叠加的。

## Secrets（密钥）

mise 提供 secrets 机制（如 fnox 启动器、SOPS 加密文件、`redact` 脱敏）：

- `[secrets.*]` 按字段合并，**全局配置里会被忽略**，只有项目文件生效；
- 列表任务声明了 `secrets` 时，某些自动启动路径（如 hooks）会拒绝运行；
- `_.file` 能直接解密 SOPS 加密的 JSON/YAML/TOML。

> 安全提醒：`[env]` 可以执行指令（`_.source`、`exec()` 模板），所以**含 `[env]` 的项目配置需要 `mise trust` 才会加载**（见 [安全与信任模型](09-security-and-trust.md)）。

## 变量的作用范围一览

| 运行方式 | 是否拿到 `[env]` |
|---|---|
| `mise exec -- <command>` | ✅ |
| `mise run <task>` | ✅ 加上任务自己的 `env` |
| 激活的 shell（`mise activate`） | ✅ 每次切换目录刷新 |
| shim 启动的程序 | ✅ 仅对该程序及其子进程；在 shell 里 `echo $FOO` 看不到 |
| `mise en` | ✅ 新开一个 shell，但不随 `cd` 更新 |

## 相关概念

- [配置系统](05-configuration.md)
- [安全与信任模型](09-security-and-trust.md)
- [多语言项目一键环境](../examples/polyglot-project.md)

[^mise-env]: Environment variables，<https://mise.jdx.dev/environments/>。