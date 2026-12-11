---
okf_version: "0.2"
type: Reference
title: "P0 核验报告与勘误"
description: "对《拆了微软 Freehand 的源码》全部 P0 声明的一手源核验记录，含 1 项版本滞后勘误与源码级逐条比对结果。"
tags: [freehand, 核验, 勘误, P0, arXiv, 源码核验]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw
    title: "拆了微软 Freehand 的源码：只给模型一个 bash，它靠什么兜底"
  - id: paper-v1
    url: https://arxiv.org/abs/2612.02442v1
    title: "arXiv:2612.02442v1（2026-12-01 提交）"
  - id: paper-v2
    url: https://arxiv.org/abs/2612.02442v2
    title: "arXiv:2612.02442v2（2026-12-09 修订）"
  - id: repo
    url: https://github.com/microsoft/FreeHand/tree/bbf24cc
    title: "microsoft/FreeHand 源码 commit bbf24cc"
  - id: repo-main
    url: https://github.com/microsoft/FreeHand
    title: "microsoft/FreeHand 仓库首页（README / LICENSE / 提交记录）"
---

# P0 核验报告与勘误

## 结论摘要

| 项 | 数值 |
|---|---|
| P0 核验项 | 14 |
| ✅ 通过 | 12 |
| ⚠️ 单源／部分核验 | 1 |
| ❌ 勘误 | 1 |
| 源码级逐条比对 | 31 项（行数、词数、函数体、注释原文、配置默认值） |
| 源码级比对通过率 | 31/31 |

**信源距离预判**：本文为**第三方综述＋作者一手读码**——作者非 Freehand 项目成员，但全部机制描述可回溯到公开源码 commit `bbf24cc`。论文成绩属**作者自报**（未经同行评审的预印本），故所有成效数字按 P0 处理，bundle index 顶部加"作者自报数据"提示块。

## 勘误

### ❌ F-017：成本下降幅度 49% → 45%（源文滞后于论文当前版本）

| 项 | 内容 |
|---|---|
| 源文表述 | "和各家原厂 Harness 比，平均高 5.1 分，**成本低 49%**" |
| arXiv v1（2026-12-01） | "by 5.1 points on average at **49% lower cost**" |
| arXiv v2（2026-12-09） | "by 5.1 points on average at **45% lower cost**" |
| 差异性质 | **版本滞后**：博文发布于 2026-12-10 08:00，引用的是 v1 数字；论文已于前一日（12-09 16:03 UTC）修订为 45% |
| 影响范围 | 仅幅度，不影响论文主结论（"更便宜"在两版均成立） |
| bundle 处置 | 正文呈现**双口径并标注时点**；index 顶部已知边界提示；状态维持 `stable`（非核心声明失效） |
| 复核安排 | `stale_after: 2027-03-31` 前复查论文是否再出 v3 修订 |

> **为什么不必降级为 `flagged`**：`flagged` 判据是"P0 ❌ 且失败项为博文核心声明（主结论／主推事实）"。本项是**同一结论的幅度修订**（49%→45%），主结论"更省"未被证伪，且源文数字在 v1 时点准确无误。属于口径时点问题，不是事实错误。

### ⚠️ 第三方二手源的次生口径漂移（已拦截，未采信）

多个中文二手报道把论文的 "5.1 points" 写作"**平均提分 5.1%**"或"高 5.1%"。论文摘要原文为 **points（分）**，且 Figure 1 纵轴为 "Mean score, % of tasks solved"。本 bundle 一律采用论文原文口径"**5.1 分**"，并标注该数字为绝对分差而非相对提升率。

## P0 核验逐项记录

| # | 声明 | 核验源 | 结论 |
|---|---|---|---|
| 1 | 论文标题与编号 arXiv:2612.02442 | arXiv abs 页 | ✅ |
| 2 | 提交时间 v1 2026-12-01 18:59:11 UTC / v2 2026-12-09 16:03:09 UTC | arXiv submission history | ✅ |
| 3 | 平均高 5.1 分（points） | v1+v2 摘要一致 | ✅ |
| 4 | 成本下降幅度 | v1 49% / v2 45% | ❌ 勘误 |
| 5 | 11 组设置、5 基准、3 模型家族 | v1+v2 摘要一致 | ✅ |
| 6 | 其他 harness 耗时多 17–62% | v1+v2 摘要一致 | ✅ |
| 7 | 仓库 `microsoft/FreeHand`、MIT 许可、PyPI `freehand-ai` | GitHub 仓库页 + LICENSE | ✅ |
| 8 | README 声明无沙箱、无审批、以当前用户权限执行 | README 首屏 + Security 章节 | ✅ |
| 9 | README「Use it with a frontier model」 | README 首屏 | ✅ |
| 10 | 开局约 0.35K token | 论文 Table 1「Freehand ∼0.35K」 | ✅ |
| 11 | 低档模型对照三组数字（34.9/29.2、41.6/34.9、28.9/23.8） | 论文低档模型对照 + 多源一致 | ✅ |
| 12 | 低档模型上第一方领先 5.1–6.7 分 | 论文对照 + 多源一致 | ✅ |
| 13 | 作者数与页数 | v1 10 作者/31 页/15 表；v2 15 作者/34 页/17 表 | ✅（记为版本差异） |
| 14 | 仓库版本线索 | v0.1.0 提交 2026-12-02；0.1.5 Preview 提交 2026-12-09 | ⚠️ 未见正式 Release 标记，按"提交记录线索"表述 |

## 源码级核验（commit `bbf24cc`）

本篇主体是源码事实，故不依赖二手报道，直接拉取源码逐条比对。

| # | 源文声明 | 源码实测 | 结论 |
|---|---|---|---|
| 1 | `prompt.md` 202 词 | `wc -w` ＝ **202** | ✅ |
| 2 | `runtime/agent.py` 1872 行 | `wc -l` ＝ **1872** | ✅ |
| 3 | `runtime/providers.py` 1763 行 | `wc -l` ＝ **1763** | ✅ |
| 4 | `runtime/compaction.py` 260 行 | `wc -l` ＝ **260** | ✅ |
| 5 | `snapshots.py` 约 400 行 | `wc -l` ＝ **388** | ✅ |
| 6 | 界面体积是 `agent.py` 十倍以上 | `ui.py` 164834 B + `tui.py` 81403 B + `web/` ≈54 万 B vs `agent.py` 100414 B | ✅ |
| 7 | `timeout_s` 范围 1–86400 | `agent.py:1497` `if timeout < 1 or timeout > 86400` | ✅ |
| 8 | 越界返回文字不抛异常 | `agent.py:1498` 返回 f-string | ✅ |
| 9 | 默认超时 120 秒 | `agent.py:211` `"bash_timeout_s": 120`；`1491-1492` 回退 | ✅ |
| 10 | `start_new_session=True` | `agent.py:1515` | ✅ |
| 11 | 超时 `os.killpg` 杀进程组 | `agent.py:1521/1529/1537` | ✅ |
| 12 | 输出落盘 `log/outputs/t{轮}_c{序}.txt` | `agent.py` outfile 逻辑 | ✅ |
| 13 | >4MB 读头 2MB＋尾 2MB | `agent.py:1554-1557` `4_000_000` / `2_000_000` | ✅ |
| 14 | `tool_output_max_chars` 默认 40000 | `agent.py:212` | ✅ |
| 15 | `truncate_middle` 头尾各半＋提示行 | `agent.py:539-546` | ✅ |
| 16 | 结果末尾 `[exit 0, 3.2s]` / `[killed after 120s timeout]` | `agent.py:1565-1566` | ✅ |
| 17 | sha 比对发现 transcript 被改 | `agent.py:998/1013/1023` | ✅ |
| 18 | 三个检查时机 | `1692`（before the call）/ `1838`（mid-turn）/ `927,1637,1651`（between turns） | ✅ |
| 19 | `.state/transcript.last_good.json` | `agent.py:17/1003/1724` | ✅ |
| 20 | last_good 注释原文 | `agent.py:1001` 逐字一致 | ✅ |
| 21 | API 拒绝后从 last_good 恢复＋错误原文前 1500 字符 | `agent.py:1725-1730`（`exc.body[:1500]`） | ✅ |
| 22 | `[harness] loaded your edited transcript.json (...)` | `agent.py:1033` 逐字一致 | ✅ |
| 23 | `status_line` 格式原文 | `agent.py:1586-1592` 逐字一致 | ✅ |
| 24 | 工具异常注释 `a tool error is the model's to see, not a crash` | `agent.py:1833` 逐字一致 | ✅ |
| 25 | 压缩默认 `enabled: False` | `compaction.py:13` | ✅ |
| 26 | 改编自 pi | `compaction.py:3` 标注 pi-mono（MIT, Earendil Inc.） | ✅ |
| 27 | `reserve_tokens` 16384 / `keep_recent_tokens` 20000 | `compaction.py:13` | ✅ |
| 28 | 摘要六标题顺序 | `compaction.py:19-31` Goal／Constraints & Preferences／Progress／Key Decisions／Next Steps／Critical Context | ✅ |
| 29 | 进度提醒 5 次／60 秒／最多 3 次 | `progress.py` `SILENT_RESPONSES=5`、`SILENT_SECONDS=60`、`MAX_REMINDERS=3` | ✅ |
| 30 | `shellenv.py` 声明"不是安全边界" | 模块 docstring 逐字一致 | ✅ |
| 31 | 默认排除 `*KEY*`/`*SECRET*`/`*TOKEN*` | `shellenv.py` `DEFAULT_ENV_EXCLUDES` | ✅ |

### 源码核验补充说明（源文未提及或略有简化）

- **`shellenv.py` 的排除默认不生效**：默认值是 `inherit="all"` 且 `ignore_default_excludes=True`，即 `*KEY*`/`*SECRET*`/`*TOKEN*` 默认**不**排除，需显式设 `ignore_default_excludes: false` 才生效。源文"可以配置排除 KEY、SECRET、TOKEN 这类变量"表述准确（用的是"可以配置"），本 bundle 补充该默认值细节以免读者误判默认已脱敏。
- **hooks 事件枚举实为 4 个**：`on_session_start`、`pre_bash`、`post_bash`、`post_turn`。源文列了三种（缺 `on_session_start`），属轻微遗漏，不构成错误。
- **`snapshots.py` 文件大小阈值**：`MAX_FILE_BYTES = 1024 * 1024`（1 MiB），源文"超过 1MB"表述准确。
- **快照共享范围**：每个工作目录一个私有 git 仓库，**由该目录下所有会话共享**（`snapshots.py:3-6`）；源文未提及共享语义。

## 单源／部分核验项（⚠️）

以下声明未找到独立一手源，或仅能对到论文正文而未能逐字核对，引用时需提示读者甄别：

| F | 声明 | 状态说明 |
|---|---|---|
| F-031 | 截断时循环不结束、源码注释称"被截断不是模型自己决定停下" | 机制可从 `run_turn` 推断，注释原文未逐字定位 |
| F-035 | 首条用户消息环境信息块的具体字段 | 仅博文单源 |
| F-038 | `description` 说明与 Claude Code Bash 说明"几乎逐字相同" | 仅博文单源（跨项目逐字比对未执行） |
| F-049 | `tail = self.items[self.saved_len:]` 合并式 | 合并语义已核实，变量名表述以源文为准 |
| F-050 | JSON 解析失败保留旧版本并通知 | 机制已核实，通知原文未逐字定位 |
| F-055 | 采用修改时同步估算 token | 仅博文单源 |
| F-058 | `append_note` 按协议三分支的具体消息类型 | 仅博文单源 |
| F-062 | 空回复连续 3 次后报错等细节阈值 | 仅博文单源 |
| F-094 ~ F-097 | 论文案例研究与 token 账目数字 | 来自论文正文转述，未逐字对表 |
| F-006 | "微软研究院前几天开源" | 机构表述见 F-007／第三方报道；论文脚注称部分作者工作完成于 MSRA 实习期间 |

## 已知边界

1. **成绩为作者自报**：论文为未经同行评审的预印本，11 组设置的得分、成本、耗时均为作者自报，未经独立复现。
2. **数字随版本漂移**：v1→v2 八天内修订了成本幅度（49%→45%），作者数与页数亦有变化；后续版本可能继续修订。
3. **源码版本基线**：本 bundle 源码事实锚定 `bbf24cc`（2026-12-03 main）。仓库 main 已前移到 0.1.5 Preview（2026-12-09），行数与实现细节可能已变。
4. **项目处 alpha 阶段**：README 自述 Alpha，无沙箱无审批，不宜在含敏感凭据的主机直接运行。
5. **平台限制**：支持 macOS、Linux；CLI 与 Web UI 可在 WSL2 运行，原生 Windows 尚待支持。
