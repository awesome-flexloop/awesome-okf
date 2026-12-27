---
type: log
title: "变更日志"
description: "抖音开放 CLI 与抖音百宝箱知识包的建包、核验与门禁记录"
tags: [log, changelog]
status: draft
stale_after: 2027-01-31
---

# 变更日志

## 2026-12-27

- 新建知识包 `jishu/ai/products/douyin-open-cli`：两篇微信公开文章（元盛达AI 图片消息、花叔实测文）经官方 CDN 安装指南与开源仓库 `huashu-douyin-kit`（README / SKILL / 经验文件 / 能做与不能做）交叉核验。
- 事实台账 F-001~F-092（92 条）；P0 核验 18 项（11✅ / 5⚠️ / 2❌）；勘误 E-1~E-4；四视角对抗审查 9 条攻击全部采纳；四条四元组洞察；三个 L1 模式。
- 新增单文件离线可视化学习站 `visual-wiki.html`（无外部请求，交互数据仅存浏览器 localStorage）。
- 归入 `jishu/ai/products` 分组：products 45→46 束；`jishu/ai` 346→347 束；`jishu` 595→596 束；全库 806→807 束（域 9 / 组 65 不变）；同步 `doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/products/index.md`、`doc/index.md`、`README.md` 与 `doc/_search/okf-userdict.txt`。
- 门禁记录（2026-12-27 实跑）：
  - `scripts/check-bundles-index.py` → 通过（9 域 / 65 组 / 807 束，五面一致）
  - `scripts/check-toctrees.py` → 通过（全部 index.md 引用有效、所有内容文档可达）
  - `scripts/check-asset-baseline.py` → 通过（总索引 807 束与 `doc/index.md`、`README.md` 规模数字一致；未跟踪新增 14 个 md 与 4 个修改 md 按在途产物排除，行尾归一残差 +0）
  - `scripts/check-utf8.py` → 通过（14585 个文件均为有效 UTF-8）
  - `check-links.py --path doc/bundles/jishu/ai/products/douyin-open-cli`（在子模块根执行）→ 通过（14 个 md、64 个本地引用全部存在；初跑发现 1 处相对路径越界已修复）
  - frontmatter YAML 逐文件解析 → 14/14 通过（根 index 带 `okf_version: "0.2"`，其余文件无该字段）
  - `visual-wiki.html` → 单文件 30,101 字节；外部资源引用 0；内联 JS `node --check` 通过；8 个标签页 / 8 个面板
  - Sphinx 全量 dummy 构建 → 未完成（全库 1.4 万 md 解析耗时过长，已中止），未作为验收证据
- 未执行 git 提交与推送；变更保留在工作树等待用户授权。
