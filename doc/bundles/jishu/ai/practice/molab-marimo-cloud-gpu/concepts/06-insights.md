---
okf_version: "0.2"
type: Insight
title: "四条四元组洞察：免费福利帖与平台规则页之间的信息差"
description: "I-1 免费 GPU 福利帖省略了地域与用途限制；I-2 GPU 资格口径随时间漂移；I-3 12h/90min 会话预算与 1GB 持久化白名单共同决定「必须外置 checkpoint」；I-4 marimo 的纯 .py 与 pair 设计让云端 notebook 可被 agent 与 Git 工作流接管"
tags: [molab, marimo, insight, compliance, session-budget]
---

# 四条四元组洞察：免费福利帖与平台规则页之间的信息差

> 每条洞察按「现象 → 根因 → 影响 → 建议」四元组书写；`F-NNN` 指向 [source-ledger.md](../references/source-ledger.md)。

## I-1 福利帖只讲「免费给 GPU」，没讲「谁能用、能用来干什么」

- **现象**：微信短帖用一段话给出「注册 → 新建 → 挂 GPU → 12h/90min → 存 checkpoint → 别挖矿搞穿透」（F-001–F-006）；官方 `restrictions on use` 页却列出 11 类滥用行为、3 类可终止行为，以及包含 **China / Hong Kong / Macau** 的地域限制名单（F-055–F-057）。
- **根因**：社交平台的「福利帖」以动作可达性为目标，天然省略合规前置；平台规则页以滥用防控为目标，两者信息粒度不同。短帖的「别挖矿搞穿透」只覆盖了滥用清单的前两条（F-006、F-055）。
- **影响**：读者按短帖直接注册可能因地域限制被封禁（申诉窗口仅 14 天，逾期数据永久删除，F-058），或把 notebook 当通用沙箱/批处理机而触发终止（F-056、F-059）。
- **建议**：任何「免费算力/免费 API」类信息，先读官方规则页的滥用清单与地域限制，再评估是否可用；本束因此把合规放在 [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md) 并前置到 [00-overview.md](00-overview.md) 的「阅读前必知」。

## I-2 GPU 资格是三处口径不一的「移动靶」

- **现象**：2026-06-01 公告称 GPU 可挂到 any notebook、public preview 期间免费（F-016、F-017）；2026-12-19 的官方 docs 写「Select users… verified academic users, and to others on a case-by-case basis」（F-018）；2026-12-16 的微信短帖写「直接给」（F-003）。
- **根因**：public preview 的供给策略会随资源与风控收紧而调整，公告、docs、第三方推荐各自停留在不同时间切片。
- **影响**：把旧公告当承诺会误判可用性；把短帖当保证会浪费注册与迁移成本。
- **建议**：以**登录后 notebook specs 面板的实际可用性**为地面真相；引用时标注时点；把「资格/地域/配额」列入任何免费资源评估的前置核验（见 [07-transferable-pattern.md](07-transferable-pattern.md) 的「查资格」）。

## I-3 12h/90min 会话预算 + 1GB 持久化白名单 = 产物必须外置

- **现象**：会话最长 12 小时、闲置 90 分钟自动关停（F-014）；2026-08-26 起只有源码、文件浏览器上传（<1GB）、`.env` 与 `mo.persistent_cache` 会持久化，>1GB 文件不保存（F-045–F-048）。
- **根因**：平台把「工作区」定位为临时 scratch，把「可复现资产」收敛到源码、显式上传物与缓存；GPU 时代的模型/数据集体积又普遍超过 1GB（F-046）。
- **影响**：长训练若把 checkpoint 写在工作区目录，关停即丢；把 HuggingFace 缓存当持久资产也会失效。
- **建议**：训练循环内置「每 N 步写 checkpoint 到远程存储（HF repo/S3/Drive）」；小产物用文件浏览器上传；昂贵中间结果用 `mo.persistent_cache`（F-051–F-053）。

## I-4 marimo 的纯 `.py` + pair 设计把云端 notebook 变成 agent 可接管的 Git 资产

- **现象**：marimo notebook 存为纯 Python、可脚本执行/可 app 部署、可 pytest、可跨 notebook 导入（F-023、F-026、F-028）；molab 提供 marimo pair 把 Claude Code/Codex/OpenCode 接到运行中的 notebook（F-030），并支持 GitHub 作为 source of truth（F-037）。
- **根因**：传统 `.ipynb` 的 JSON 结构与隐藏状态不利于 diff、review 与 agent 编辑；marimo 以纯 `.py` + 响应式 DAG 把 notebook 拉回软件工程工作流。
- **影响**：云端 notebook 不再是一次性草稿——可以本地开发、push、云端同步运行，也可以让 agent 写单元格、装包、操作 widget（F-030、F-037）。
- **建议**：把 molab 当作「marimo notebook 的云端运行面」而非通用沙箱；用 GitHub 同步 + session JSON 提交做可复现分享（F-037、F-038），用 pair 做 agent 协作（F-030）。
