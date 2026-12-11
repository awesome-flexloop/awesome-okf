---
okf_version: "0.2"
type: Log
title: "变更日志"
description: "Freehand 知识包的生成、核验、审查与索引接入记录。"
tags: [freehand, changelog, okf]
generated: { by: "blog-article-to-okf-bundle", at: "2026-12-11T11:00:00+08:00" }
verified: { by: "process:seven-concepts-v", at: "2026-12-11T11:00:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: source
    resource: /references/article-source.md
  - id: verify
    resource: /references/verification.md
---

# 变更日志

## 2026-12-11 · 首次生成

### 工作流

方法论编排（七概念）场景 4「知识沉淀」链路 **R → I → E → V → C**，由 `blog-article-to-okf-wiki` 技能执行七阶段工作流。

### R 阶段：事实采集与核验

- **敏感度预检**：URL 无访问控制参数（`from=industrynews`、`color_scheme=light` 为展示参数）→ **公开内容** → 标准工作流。
- **信源获取**：WebFetch 一次取回全文（本次未被微信反爬拦截）。
- **信源距离预判**：第三方综述＋作者一手读码；论文成绩属作者自报 → 成效数字全部按 P0 处理。
- **事实登记**：F-001 ~ F-098（88 条 `page_fact` ＋ 10 条 `author_claim`）。
- **源码级核验（本篇特色）**：因文章主体是源码事实，直接拉取 `bbf24cc` 的 `prompt.md`、`runtime/agent.py`、`runtime/providers.py`、`runtime/compaction.py`、`snapshots.py`、`runtime/shellenv.py`、`hooks.py`、`meter.py`、`runtime/progress.py`，逐条比对行数、词数、函数体、注释原文与配置默认值。**31/31 项全部通过**。
- **P0 核验**：14 项，12✅／1⚠️／1❌。

### I 阶段：骨架与归属

- **操作可复现性两问**：第一问为否（无端到端可照做的安装／配置／调用流程）→ **不设 `examples/`**。
- **归属判定**：`jishu/ai/frameworks/`（主线实体为 Freehand 框架本身；分组内已有 `firecrawl`、`llama-cpp-local-inference` 博文转化先例与 `microsoft-agent-framework` 同类束）。
- **三层拆分**：5 篇 concepts。

### E 阶段：信源先行生成

- `references/article-source.md` 由 spec `facts.md` **机械生成**（脚本 `gen_article_source.py`），从构造上保证双份 F 编号集合严格一致。
- 生成顺序：references → concepts → 各 index → 根 index → log。
- 11 个文件：5 concepts ＋ 2 references ＋ 3 index ＋ 根 index ＋ log。

### V 阶段：审查与门禁

**四视角对抗审查发现的修复**：

1. **成本数字双口径**——F-017 源文写 49%（对应 arXiv v1），而 v2 已修订为 45%。已在 overview 正文、index 顶部提示块、verification 勘误三处落实双口径并标注时点。
2. **"5.1 分" vs "5.1%"**——多个中文二手源把论文 "5.1 points" 写成"提分 5.1%"，属口径漂移。bundle 一律采用论文原文口径，并在 verification 中记录已拦截。
3. **`shellenv.py` 默认值补充**——`*KEY*`/`*SECRET*`/`*TOKEN*` 的排除默认**不生效**（`ignore_default_excludes=True`），源文"可以配置排除"表述准确但易被误读为默认已脱敏，已在 concepts/03 显式补充。
4. **hooks 事件数**——源码枚举实为 4 个（含 `on_session_start`），源文列 3 个；已在 concepts/03 与 facts 标注。
5. **快照共享语义**——私有快照仓库由该工作目录下所有会话共享，源文未提；已在 concepts/03 补充。

**机械门禁**（`invoke gates.*` 依赖 `invocations` 未安装，按技能规定执行手动等效验证）：

- [x] 三级 toctree 完整，条目逐一对应存在文件
- [x] 相对链接全部可达，绝对路径协议零出现
- [x] UTF-8 strict 解码无乱码
- [x] 双份 F 编号集合相等且连续（F-001~F-098，两侧均 98 条）
- [x] 三级计数同步（frameworks 104／ai 320／jishu 565／total 764）
- [x] 敏感路径零残留（家目录绝对路径用 `~/` 替代）
- [x] frontmatter 字段齐备，sources 含博文＋论文＋源码三信源
- [x] 勘误已在正文落实（正文呈现双口径，非仅源文数字）

### C 阶段

子模块 `projects/awesome-okf-xs` 内提交 bundle 与索引 → 主仓库提交 spec → 主仓库更新子模块指针。未 push。

### 已知限制

- `invoke gates.toctrees` / `gates.utf8` 未运行（环境缺 `invocations` 依赖），已按技能规定执行手动等效验证。
- 论文版本可能继续修订，`stale_after: 2027-03-31` 前需复查是否出 v3。
