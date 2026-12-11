---
okf_version: "0.2"
type: Concept
title: "运行时机制：主循环、bash 工具、transcript 自编辑与 meter"
description: "Freehand 源码级机制拆解——run_turn 主循环的三处扩展、bash 工具的超时与截断、transcript 自编辑的三层校验与 last_good 回滚、每轮一行 meter。"
tags: [freehand, 源码解读, agent-loop, bash工具, transcript, 上下文自编辑, meter]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
  - id: repo
    url: https://github.com/microsoft/FreeHand/tree/bbf24cc
  - id: source
    resource: /references/article-source.md
  - id: verify
    resource: /references/verification.md
---

# 运行时机制：主循环、bash 工具、transcript 自编辑与 meter

> 本篇所有源码事实锚定 commit `bbf24cc`（2026-12-03 main），行号即该 commit 下的位置。仓库 main 已前移到 0.1.5 Preview，行号与细节可能已变。

## 一、主循环：比常见循环多三处

主循环在 `Agent.run_turn`（`agent.py:1684` 起）。去掉错误处理后，骨架是这样的（F-028）：

```python
while True:
    if 超过 max_turns 或 max_cost_usd:
        return 停止
    load_transcript_if_edited()      # 模型改过 transcript.json 就采用新版本
    flush_notes()                    # 把攒着的 [harness] 通知发给模型
    compact_context()                # 默认关闭，什么也不做
    resp = call_model()
    for call in tool_calls:
        result = tool_bash(args)
        items.append(tool_result(call_id, result))
    load_transcript_if_edited("mid-turn")   # 这一轮里改过的，也要采用
    append_note(status_line())       # 追加那一行花销统计
    save_transcript()
    if 没有工具调用 and 回复没被截断:
        return 完成
```

和常见 Agent 循环相比，**多了两次 `load_transcript_if_edited` 和一次 `append_note`**（F-029）。Freehand 的几个特色都挂在这三处。

两个细节：

- 停止条件是 `stopped_max_turns` 与 `stopped_max_cost`（F-033，`agent.py:1687-1690`）。
- 模型回复如果是因为**输出长度上限被截断**，循环不会结束，会再调一次模型——源码注释的说法是"被截断不是模型自己决定停下"（F-031）。

## 二、模型开局看到什么

### 系统提示词

`prompt.md` 全文 202 词（F-011、F-034），大意是：

> 你是一个编码 agent，运行在一个极简框架里。框架只做三件事：把对话发给你、执行你调用的工具、把结果追加回来。怎么做任务、怎么管理上下文都由你决定。工具只有 bash。你的上下文存在 `{transcript_path}`，框架每轮结束后写入，你可以删、缩、重组；文件变了，下次发送的就是你的版本。想看图片，就把它作为 `{image_part}` 加进去。每轮结束后框架会追加一行，包括轮次、上下文大小、token、花费和耗时。任务完成时不调用工具直接回复。

两个占位符在加载时替换：`{transcript_path}` 换成真实路径，`{image_part}` 换成当前协议里图片消息的写法。

README 说它"纯描述、没有规则"，严格说不完全是——里面有"尽可能高效准确完成任务"、"好的上下文管理应该减少开销"这类引导，只是很轻（F-034）。

### 环境信息

首条用户消息里会带一个环境信息块，含工作目录、操作系统、shell、日期和 git 根目录（F-035）。如果该目录被标记为信任过，还会从 git 根目录到当前目录**逐级读 `AGENTS.md`，没有就读 `CLAUDE.md`**（F-036）。

### 工具定义

只有一个 bash，三个参数（F-037）：

| 参数 | 类型 | 说明 |
|---|---|---|
| `command` | string | 要执行的命令 |
| `timeout_s` | integer | 命令被杀前的秒数 |
| `description` | string | **必填**：一句话说明这条命令在干什么，用于界面显示 |

`description` 的说明文字很长，要求主动语态、别用 complex 和 risk 这类词、别复述命令本身，还带了 ls、git status、npm install 等几组例子。博文称这一段和 Claude Code 里 Bash 工具的说明几乎逐字相同（F-038，未逐字跨项目比对）。

所以模型开局看到的，除了 202 词的提示词，还有工具说明里一百多个词的规范，加上环境信息——合计约 0.35K token（F-039）。

## 三、bash 工具：超时有范围，输出先落盘

`tool_bash` 一百来行，有几处值得看。

### 超时由模型定，但有范围

```python
if timeout < 1 or timeout > 86400:
    return f"bash: timeout_s must be between 1 and 86400 seconds, got {timeout}; the command was not run"
```

（`agent.py:1497-1498`，F-040）1 秒到 86400 秒，不填用配置里的默认值 120 秒（F-041）。

注意越界时的处理：**不抛异常，返回一段文字告诉模型参数不对、命令没执行**。这个风格贯穿整个项目。

### 超时会杀掉整个进程组

命令用 `Popen(..., start_new_session=True)` 启动，超时后 `os.killpg` 杀整个进程组，命令拉起的子进程也一起杀掉，不会留下孤儿进程（F-042）。用户按 Ctrl-C 中断时也是同样处理。

### 输出先落盘，再截断

每条命令的输出直接重定向到 `log/outputs/t{轮次}_c{序号}.txt`（F-043）。读回来时先做字节级截断——文件超过 4,000,000 字节只读开头 2,000,000 和结尾 2,000,000（`agent.py:1554-1557`，F-044）。然后再按 `tool_output_max_chars`（默认 40000 字符）从中间截断（F-045）：

```python
def truncate_middle(text: str, limit: int, full_path: str | None) -> str:
    if limit <= 0 or len(text) <= limit:
        return text
    head = limit // 2
    tail = limit - head
    removed = len(text) - head - tail
    where = f"; full output: {full_path}" if full_path else ""
    return text[:head] + f"\n…[{removed} chars truncated{where}]…\n" + text[-tail:]
```

（`agent.py:539-546`）头尾各留一半，中间插一行，写明截掉了多少字符、完整输出在哪个文件。

**模型怎么知道输出被截断了？就靠这一行。** 它要是觉得中间有需要的内容，可以自己 grep 那个文件。截断丢掉的只是上下文里的副本，信息本身还在磁盘上。

返回给模型的结果末尾还会带一个标记：正常结束是 `[exit 0, 3.2s]` 这样的退出码和耗时，超时被杀是 `[killed after 120s timeout]`（F-046）。

## 四、模型改了 transcript，框架怎么接

这是 Freehand 和其他 Harness 差别最大的地方，代码也最讲究。

`transcript.json` 的格式是 `{"items": [...]}`，里面每一项都是对应模型服务商的原生消息格式（F-047）。模型用 bash 读写这个文件，等于直接编辑下一次请求的内容。

让模型直接改程序依赖的状态文件，可能出很多种错。框架分了几层处理。

### 第 1 层：怎么发现文件被改了

每次 `save_transcript` 都算一遍文件内容的 sha，存在 `self.transcript_sha`。`load_transcript_if_edited` 读文件，sha 一样就直接返回，不一样就是被改过（F-048）。

检查发生在三个时机（F-030）：

| 时机 | 位置 | `when` 参数 |
|---|---|---|
| 每轮调用模型之前 | `agent.py:1692` | `before the call`（默认） |
| 每轮工具全部执行完之后 | `agent.py:1838` | `mid-turn` |
| 交互模式下两轮之间（用户插话） | `agent.py:927 / 1637 / 1651` | `between turns` |

### 第 2 层：改的时候这一轮还没写完怎么办

模型可能在一轮中间就通过 bash 改了文件。这时候内存里已经多出了这一轮的模型回复和前几条工具结果，但它们还没写进文件——模型改的是上一轮结束时的版本。合并方式（F-049）：

```python
tail = self.items[self.saved_len:]   # 上次保存之后新增的部分
...
self.items = items + tail            # 模型改过的版本，后面接上本轮新增
```

模型的修改和本轮新产生的内容都保留。

### 第 3 层：改出的 JSON 不合法怎么办

解析失败或者结构不对（不是对象列表），就继续用旧版本，同时攒一条通知，告诉模型文件改了但加载不了（F-050）。

### 第 4 层：JSON 合法，API 不收怎么办

这种情况更常见。比如模型删掉了一次工具调用，却留下了它的结果；或者删坏了推理内容的签名——请求发出去会被 400 拒绝。

所以框架另外维护一份 `.state/transcript.last_good.json`（F-051）。什么版本有资格写进去，`save_transcript` 里有一句注释（F-052，`agent.py:1001`）：

```python
# An edited transcript becomes "last good" only once the API has accepted it; a crashed turn never does.
```

**模型编辑过的版本，要等 API 真正接受了，才会复制成 last_good。** 如果被拒绝，主循环会从 last_good 恢复，再追加一条通知，带上 API 返回的错误原文前 1500 个字符（`agent.py:1725-1730`，F-053）。

### 每次采用修改都会通知模型

```python
f"[harness] loaded your edited transcript.json ({before} -> {len(items)} items{kept})."
```

（`agent.py:1033`，F-054）同时会估算编辑之后的上下文 token 数，因为下一次请求之前框架拿不到真实值（F-055）。

### 两个附带用途

- **看图片**：模型把图片转成 base64，按协议格式写进 transcript，下一轮就能看到，看完还能删掉（F-047 的推论）。
- **多端同步**：Web 界面和终端可以同时打开同一个会话，另一个进程保存时会把 sha 写进 `meta.json`，这边据此判断是同步还是人为编辑（`agent.py:1053-1054`，F-056）。

### 一个源码里没写、博文作者自己推断的代价

prompt 缓存按前缀命中。模型改了靠前的内容，从修改位置往后的缓存都会失效，下一次请求要按全价算这部分 token。**改上下文能省多少，模型需要自己权衡**（F-085，博文明确标注"是我自己推断的代价"）。

## 五、那一行花销统计

每轮结束追加的那一行由 `status_line` 生成（`agent.py:1586-1592`，F-057）：

```python
return (f"[harness] turn {m['turn']} | context {m['last_context_tokens']:,}{window} tokens | total in {m['input_tokens']:,} "
        f"(cached {m['cached_tokens']:,}) out {m['output_tokens']:,}{cost} | "
        f"{(now() - m['t0']) / 60:.1f} min elapsed")
```

实际效果类似 `[harness] turn 12 | context 48,210 / 400,000 tokens | total in 512,300 (cached 401,000) out 9,870 | $1.84 | 6.3 min elapsed`。

这行字和其他 `[harness]` 通知走同一条通道。`append_note` 的实现按协议区分：OpenAI 用 developer message，Anthropic 用对话中途的 system message，模型不支持时退回成用户消息（F-058）。所有框架层面的信息都用 `[harness]` 开头，模型很容易区分哪些话是框架说的。

顺带一提：源码里有个 `meter.py`（333 行），名字像计量模块，**其实是终端界面的动画**（F-059）。模型压缩自己的上下文时，进度条会先往回缩，再砸到新长度，伴随火花和抖动效果。模型这一侧只有一行字，人这一侧做了动画——Freehand 的极简只在模型那一侧。

## 六、主循环里的错误处理

`run_turn` 有一半以上的代码在处理模型调用失败（F-060）。整理成表：

| 情况 | 处理 | 告诉模型 |
|---|---|---|
| 编辑过的 transcript 被 API 拒绝 | 从 last_good 恢复后重试 | 是，附错误原文 |
| 工具调用缺少结果（进程中途崩溃） | 补一个错误结果后重试 | 是 |
| 图片被拒绝 | 删除已附加的所有图片后重试 | 是 |
| 推理内容签名失效（比如切换了模型） | 删除推理内容后重试 | 是 |
| 模型返回空回复 | 不写入上下文，重试，连续 3 次后报错 | 否 |
| 上下文超出窗口 | 压缩开着就压一次重试，关着就停止 | 停止并说明原因 |
| 工具执行抛异常 | 异常信息作为工具结果返回 | 是 |

最后一行的代码带着一句注释（`agent.py:1833-1834`，F-061）：

```python
except Exception as exc:  # noqa: BLE001  -- a tool error is the model's to see, not a crash
    result = f"{name}: the tool call failed ({exc.__class__.__name__}: {exc})"
```

和前面超时校验的写法一样：**出错不往上抛，翻译成文字交给模型**。

这张表里的事，模型自己处理不了——消息格式、签名、调用和结果的配对，都是协议层面的约束，模型改 transcript 也修不好。博文的判断是：Freehand 把任务层面的决定交给模型，协议层面的问题由框架处理，界线划得很清楚（F-064）。

## 延伸

- 任务层面的决定如何交还 → [交还模型的三类决定](01-decisions-returned-to-model.md)
- 协议层之外的安全兜底 → [安全兜底与默认关闭项](03-safety-and-defaults.md)
