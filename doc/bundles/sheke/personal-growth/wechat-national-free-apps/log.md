---
okf_version: "0.2"
type: log
title: "变更日志"
description: "《24个国家级App》微信文核验知识包的建包、核验与门禁记录"
tags: [log, changelog, wechat, national-apps]
status: flagged
stale_after: 2027-06-30
---

# 变更日志

## 2026-12-28

- 新建知识包 `sheke/personal-growth/wechat-national-free-apps`：微信公开文章《24个国家级App，别再交智商税，偷偷变强》（页面标注「作者提示: 内容由AI生成」）经 25 个核验源（主管部门官网、官方媒体、应用商店、企业协议、监管通报）逐条回源。
- 方法论：seven-concepts-cmd 场景 4（知识沉淀），链路 R → I → E → V → C。
- 事实台账 F-001~F-043（43 条，双份登记：spec `facts.md` 与 `references/article-source.md` 编号一致连续）；26 个信源；P0 核验 18 项（12 ✅ / 2 ⚠️ / 3 ❌ / 1 ℹ️）；勘误 E-1~E-3（全历史非国家级 / 24 个实为 9 个 / 云听非全免费）；四视角对抗审查 11 条攻击全部采纳；4 条四元组洞察；1 个 L2 模式（官方 App 三步验真法）。
- 新增单文件离线可视化学习站 `visual-wiki.html`：38,992 字节；外部资源引用 0；内联 JS `node --check` 通过；8 个标签页 / 8 个面板；localStorage 键 `wechat-national-free-apps-wiki-v1`。
- 归入 `sheke/personal-growth` 分组：personal-growth 19→20 束；sheke 109→110 束；全库 810→811 束（域 9 / 组 65 不变）；同步 `doc/bundles/index.md`、`sheke/index.md`、`sheke/personal-growth/index.md`、`doc/index.md`、`README.md`。
- 门禁记录（2026-12-28 实跑）：
  - `scripts/check-bundles-index.py` → 通过（9 域 / 65 组 / 811 束，frontmatter、计数行、节标题、分组表、toctree 五面一致）
  - `scripts/check-toctrees.py` → 通过（index.md 的 toctree 引用有效、内容文档可达）
  - `scripts/check-asset-baseline.py` → 通过（总索引 811 与 `doc/index.md`、`README.md` 规模数字一致；行尾归一残差 +0）
  - `scripts/check-utf8.py` → 通过（全仓 md 均为有效 UTF-8）
  - `check-links.py --path doc/bundles/sheke/personal-growth/wechat-national-free-apps`（在子模块根执行）→ 通过（本地引用全部存在）
  - `visual-wiki.html` → 外部资源引用 0；`node --check` 退出码 0；tab 8 / tabpanel 8
- 未执行 git 提交与推送；变更保留在工作树等待用户授权。
- 到期复核：2027-06-30 前复核 9 个 App 的运营主体、免费口径与全知识归属变更（见 spec `tasks.md` 第 8 项）。
