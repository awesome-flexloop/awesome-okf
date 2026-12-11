---
okf_version: "0.2"
type: Concept
title: "安全兜底与默认关闭项：无沙箱的执行后可撤销"
description: "Freehand 没有沙箱也没有审批，靠每轮文件快照、用户级 hooks 与协议错误恢复兜底；压缩、进度提醒、环境变量过滤默认关闭。"
tags: [freehand, agent安全, 沙箱, 快照, hooks, 上下文压缩, 环境变量]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
  - id: repo
    url: https://github.com/microsoft/FreeHand/tree/bbf24cc
  - id: gh
    url: https://github.com/microsoft/FreeHand
  - id: source
    resource: /references/article-source.md
---

# 安全兜底与默认关闭项：无沙箱的执行后可撤销

> ⚠️ **安全提示**：Freehand 自述处于 **Alpha** 阶段，**没有沙箱、没有执行前审批**，命令以当前用户权限运行，可访问你的文件、网络、凭据与环境变量（F-071）。不要在含敏感凭据的主机上直接运行；跑不信任的代码请用容器或虚拟机。

## 一、它明确不做的事

README 第一屏写着：Freehand 没有沙箱，也没有审批，命令以当前用户的权限执行（F-071）。Security 章节进一步说：安全边界由用户自己划，Freehand 之内每个决定都是模型的。

博文的对比是：Claude Code、Codex 是**执行前审批 + 沙箱限制**，Freehand 是**执行后可撤销**，安全边界交给用户自己用容器划定（F-090）。

代码里能找到的兜底有两处：快照与 hooks。

## 二、快照：执行后撤销

`snapshots.py` 在 `~/.freehand/snapshots/` 下为每个工作目录建一个私有的 git 仓库，每轮开始前提交一次当前文件，`/undo` 时按快照还原（F-072）。

几处实现细节值得注意：

| 细节 | 行为 | 出处 |
|---|---|---|
| 借用对象库 | 项目本身是 git 仓库时，通过 `objects/info/alternates` 借用项目对象库，项目里已提交过的文件不再存一份 | F-073 |
| 只读不写 | 从不写项目自己的仓库、暂存区和分支 | F-074 |
| 排除大文件 | 超过 `MAX_FILE_BYTES`（1024×1024＝1MB）的文件不进快照 | F-075 |
| 排除目录 | `node_modules/`、`.venv/`、`venv/`、`__pycache__/` 等不进快照 | F-075 |
| 跟随 gitignore | 项目 `.gitignore` 排除的文件不快照（也因此无法还原） | F-077 |
| 禁用 fsmonitor | 调用 git 时固定加 `-c core.fsmonitor=false` | F-076 |

最后一条的原因很具体：读项目的 `.git/config` 时，`core.fsmonitor` 配置可能让 git **执行任意命令**（`snapshots.py:31-32`）。一个"给不可信项目做快照"的功能，如果不关掉这个，就等于给了仓库一个命令执行入口。

补充一条源文未提的语义：每个工作目录的私有仓库**由该目录下所有会话共享**（`snapshots.py:3-6`），第二个会话只增加变化的部分，不再存一份全量。

### 快照撤不回什么

这是最容易误解的地方（F-089）：

- ✅ 能还原：工作目录里、没被 `.gitignore` 排除的文件
- ❌ 撤不回：命令发出的**网络请求**
- ❌ 撤不回：对**工作目录以外**文件的修改
- ❌ 撤不回：已经推到远端的 **git push**

所以快照是"文件级撤销"，不是"操作级撤销"。`rm -rf /somewhere/else` 之后，`/undo` 救不回来。

## 三、hooks：只认用户级配置

hooks 支持 `pre_bash`、`post_bash`、`post_turn`（源码事件枚举另含 `on_session_start`，F-078）。`pre_bash` 返回非零就拦下命令，拦截原因返回给模型。

关键约束：**hooks 只从 `~/.freehand/config.json` 读，不读仓库里的配置**（`hooks.py:1`，F-079）——避免 clone 下来的项目自带 hook。

这是博文归纳的四条可借鉴做法之一：**安全相关的配置只认用户级，不认仓库级**（F-086）。

## 四、默认关掉的部分

有几个功能代码里有，但默认不开。

### 自动压缩

`compaction.py` 开头注明改编自 pi（实测为 pi-mono，MIT，Copyright (c) 2026 Earendil Inc.，F-065）。默认 `enabled: False`（F-066）。

打开后：阈值是上下文窗口减去 `reserve_tokens` 16384 个预留 token；压缩时保留最近 `keep_recent_tokens` 20000 token 的原始消息，更早的部分让模型按固定结构写摘要（F-066）。

摘要标题依次是（F-067，`compaction.py:19-31`）：

```
## Goal
## Constraints & Preferences
## Progress
### Done
### In Progress
### Blocked
## Key Decisions
## Next Steps
## Critical Context
```

并要求保留准确的文件路径、函数名和报错信息。

**注意**：既然 A3 记忆轴已经交还模型，自动压缩默认关闭是自洽的——保留它只是给模型一个兜底选项，而不是替它做决定。

### 进度提醒

默认关闭。打开后，如果模型连续 5 次回复没有给人看的文字，或者超过 60 秒没说话，就追加一条提醒，最多 3 次（F-068，`progress.py` 中 `SILENT_RESPONSES = 5`、`SILENT_SECONDS = 60`、`MAX_REMINDERS = 3`）。

源码注释写明提醒"搭车现有模型请求，从不自己发起请求"。

### 环境变量过滤

默认把当前进程的环境变量**全部**传给命令，包括各种 API Key（F-069）。可以配置排除 `*KEY*`、`*SECRET*`、`*TOKEN*` 这类变量——但 `shellenv.py` 的注释写明，**这不是安全边界，只是避免模型在命令输出里意外看到密钥**（F-070）。

> **一个源文未强调的实现细节**：默认配置是 `inherit="all"` 且 `ignore_default_excludes=True`，也就是说 `*KEY*`/`*SECRET*`/`*TOKEN*` 的排除**默认并不生效**，需要显式设 `ignore_default_excludes: false` 才会启用。不要误以为默认已脱敏。

## 五、四条可借鉴的做法

博文读完后的归纳，即使不用 Freehand，自己写 Agent 时也用得上（F-086）：

1. **工具输出先落盘，截断时留文件路径**，模型需要时自己去读，比直接丢弃好。
2. **如果允许模型修改某种状态**（上下文、配置、计划文件），就保存一份被下游验证过的版本，验证失败时自动回退，并把失败原因告诉模型。
3. **工具层的错误一律转成文字返回给模型**，参数不合法也一样，不要让异常中断循环。
4. **安全相关的配置只认用户级，不认仓库级。**

第 2 条正是 Freehand 的 `transcript.last_good.json` 机制，第 3 条正是贯穿全项目的"出错不往上抛"风格，详见 [运行时机制](02-runtime-mechanics.md)。

## 延伸

- 协议层面的错误恢复（不属于"安全"但同样在兜底）→ [运行时机制](02-runtime-mechanics.md)
- 这些设计的适用前提 → [harness 价值随模型能力变化](04-model-capability-dependence.md)
