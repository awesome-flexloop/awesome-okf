---
okf_version: "0.2"
type: Example
title: "CLI 与 Agent 接入：让项目资料变成检索层"
description: "npm 安装、首次配置、add/check/list、语义与字面检索、JSON 管线、忽略规则，以及 Claude Code / Codex / OpenCode 三种 Skill 接入的可照做流程"
tags: [sag-wiki, cli, agent, claude-code, codex, opencode, sagignore]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T17:01:30+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/ehM-VehwK1fD4XaCRaTakw
  - id: cli-docs
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/docs/zh-CN/CLI%E4%B8%8EHarness%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.md
  - id: official-readme
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/README-CN.md
---

# 示例 01：CLI 与 Agent 接入

> 命令逐字取自官方《sag CLI》文档（F-033、F-050~F-055）。示例中的路径、模型名均为占位，按你的环境替换。**未在本机逐条实跑。**

## 前置条件

```sh
node --version   # 需要 v18 或更高
npm --version
```

npm 包内含 macOS（arm64/x64）、Windows x64、Linux（arm64/x86_64）原生程序，不需要 Rust 工具链（F-035）。

## 第一步：安装与首次配置

```sh
npm install -g @zleap-ai/sag
sag --version
sag
```

- 首次运行 `sag` 会引导配置 JEV 检索服务：地址与模型名显示当前值，回车保留；默认 Bearer 鉴权，密钥隐藏输入（F-034）。
- 已有本机密钥文件时走非交互配置：

```sh
sag config --url "$JEV_URL" --model "$JEV_MODEL" --key-stdin < "$JEV_KEY_FILE"
```

- 接本地自建服务（无需鉴权）：

```sh
sag config --url http://127.0.0.1:8000/v1 --model YOUR_MODEL --auth none
```

> 安全提醒：不要把密钥写进命令行参数、截图或聊天记录。`--key-stdin` 就是为这个场景准备的。

**验收**：

```sh
sag status
```

应显示后台服务连接、协议版本、CLI 接入与 JEV 配置状态。`sag status` 不会启动已停止的服务。

## 第二步：把项目加入索引

```sh
cd /path/to/your/project
sag add
```

大目录延长等待：

```sh
sag add /path/to/project --timeout 3600
```

超时**不会**移除目录或停止后台索引，用 `sag list --json` 看进度。

**验收**：

```sh
sag list
sag check
```

- `sag list`：目录、索引状态、文件数、索引错误。
- `sag check`：当前目录是否已入库，输出 `included` / `partial` / `none` / `excluded` 四种覆盖状态，退出码 0 表示就绪。
- `sag check` 不依赖模型，也不会添加目录。

## 第三步：两种检索模式

**语义检索（需要决策模型）：**

```sh
sag "登录之后在哪里验证权限？" .
sag -c "配置如何影响请求重试？" ./src -m 5
sag "连接池在哪里初始化？" --path ./server --json
```

- 位置参数与 `--path` 不能同时用。
- `-m` 是匹配行上限（默认 10，范围 1~100）。
- `-c` 只改变输出形态（显示内容），不改变召回与排序。
- 默认请求超时 600 秒，可用 `--timeout 1~86400` 调整。

**字面/正则检索（完全本地，0 模型）：**

```sh
sag -F -c 'validatePermission(' ./src
sag -F -c 'validatePermission(' ./src --json
sag -E -e 'ERROR' -e 'WARN' ./logs -C 3
sag -E -c '^(ERROR|WARN) [0-9]+' ./logs
```

常用匹配开关：`-i` 忽略大小写、`-w` 整词、`-x` 整行、`-v` 反选、`-A/-B/-C` 上下文、`-l` 只列文件、`--count` 计数、`-o` 只输出命中片段、`-q` 静默（退出码 0/1/2）、`--include/--exclude` 通配。

**验收**：`-F` 查询在不配置任何 Key 的情况下也应返回结果，且退出码为 0。

## 第四步：忽略规则

在项目根目录建 `.sagignore`，优先级高于 `.gitignore`（F-052）：

```gitignore
# 排除生成物与缓存
output/
**/*.generated.md
# 排除草稿，但保留定稿
notes/draft-*.md
!notes/draft-final.md
```

- 支持 `*`、`**`、目录规则（`/` 结尾）与 `!` 例外。
- 父目录整体被忽略时，要先取消父目录忽略才能重新纳入子文件。
- 规则不会删除或隐藏本地文件，只影响索引。

**验收**：改动规则后，`sag check` 的文件数应随之变化；桌面端开启监听时会自动重查。

## 第五步：接入编程 Agent

把这句话原样发给 Agent：

```text
请安装 https://github.com/Zleap-AI/SAG-Wiki/blob/main/cli/skills/sag/SKILL.md 并按其中的 setup 流程配置当前项目。
```

手动安装时，把 Skill 文件夹（含 `SKILL.md` 与 `references/`）放到：

| Agent | 目录 |
|-------|------|
| Codex | `~/.agents/skills/sag/` |
| Claude Code | `~/.claude/skills/sag/` |
| OpenCode | `~/.config/opencode/skills/sag/` |

也可以直接用 CLI 安装：

```sh
sag install claude-code
sag install codex
sag install opencode
```

**验收**：新开一个 Agent 会话，让它回答一个只有你项目里才有的问题，并检查它引用的文件路径是否真实存在。

## 第六步：管道化与退出码

```sh
sag "任务如何取消？" --timeout 900 --json
sag -F 'TODO' ./src --count
```

- `--json` 返回完整路径、行号、实际范围与截断标记（F-051），适合接脚本。
- 退出码：搜索成功/空结果 0，执行错误 1，参数错误 2，Ctrl+C 130；`sag check` 另有覆盖状态语义。
- 请求上限 32 KiB、响应上限 512 KiB；响应超限会标记截断，不会偷偷降低召回预算。

## 故障对照

| 现象 | 处理 |
|------|------|
| 终端找不到 `sag` | 确认 Node/npm，重装后**新开终端**（PATH 已广播但旧终端不刷新） |
| `JEV 未配置或请求失败` | `sag config` 重配；桌面端用户也可在设置页检查 |
| `核心忙碌` | 另一进程正占用索引，稍后重试 |
| `没有已索引内容` | `sag add` 加当前项目；程序不会越界搜其他目录 |
| Linux 文件不自动更新 | 调高 `fs.inotify.max_user_watches` 后 `sag service restart`（F-057） |
| 想换回带 Key 的服务 | `sag config --auth bearer --key-stdin`（`--auth none` 会清掉已存密钥） |
