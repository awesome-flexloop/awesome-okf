# 变更记录

## 2026-12-01

- 新建 bundle `molt-mixture-of-loops-transformer`，归入 `jishu/ai/practice/`（工程实践、方法论与行业洞察），新增 1 束。
- 按七概念方法论编排（场景4 知识沉淀，`depth=deep`，链路 `R→I→E→V→A→C`）产出：F-001～F-056 共 **56 条**事实、3 条四元组洞察、1 个 L1 可迁移模式「接口先于算子」、7 条四视角对抗意见（采纳 6 条）。
- 文件集：束首页 1、concepts 8 + 索引、examples 2 + 索引、references 3 + 索引、log 1。
- 信源：S1 公众号页面元信息（**正文受扫码拦截页限制未获取**）、S2 arXiv:2611.34923v1 PDF 全文、S3 官方摘要页、S4～S7 二手解读、S8 代码地址仅登记。关键数字均回 PDF 全文机械核对。
- 索引同步（**工作区目录树真值**）：首轮 `total_bundles` **761**，`jishu/` **563**、`jishu/ai/` **319**、`practice/` **36**（目录 34）。相对 HEAD（759 / 561 / 317），本束贡献 `+1`；并发在途的 `seed-audio-1-5`（models `+1`）与 `skillpay-skill-monetization`（补齐 `index.md` 后 sheke `+1`）由各自作者对齐后续接复核真值为 **762 / 563 / 319 / practice 36 / 34 / sheke 98**。`practice/index.md` 表格与 toctree 各增本束一行；本会话只叠加本束增量，未追改他方计数，未触碰 `models/index.md`。
- 门禁基线（改动前实测）：`check-bundles-index.py` 绿（9 域 / 65 组 / **759** 束）；`check-toctrees.py` 存量红 9 处，全部位于他方并发 WIP `jishu/ai/models/seed-audio-1-5/`。
- 交付复测与续接复核：`check-bundles-index.py` ✅ 绿（762 / 65 / 9 五面一致）；`check-toctrees.py` 限定本束 ✅ `EXIT=0`、**全量亦 ✅ `EXIT=0`**（首轮 13 处红全在 `skillpay-skill-monetization/`，对方补齐后消解，本束始终 0 处）；`check-utf8.py` ✅ 绿（13771 文件）；机械自检 ✅ 双解析 0 失败、F 编号连续、五处口径同为 56。`check-asset-baseline.py` 为提交后判门，工作区残差随并发写入增长至 **+299708**，同刻逐项归因差额 **0**（50 个未跟踪 WIP md 297019 B，本束占 18 / 95872 B；9 个共享索引增量；3439 个存量 CRLF 文件归一扣除）。明细见 [verification.md](references/verification.md) §七。
- **git 提交延后**：门禁已全绿，但 3 个并发 WIP 均未进 HEAD（HEAD 停在 `8a13a329`）、共享计数文件被多方修改。按「不代改他方 WIP / 全量索引不随知识包入库 / 提交前重验 HEAD」纪律，本会话不代提交；否则单独提交本束会造成提交态「HEAD 声明 759 束 / 树 760 束」的计数红。待三方 WIP 收口后按 verification.md §七 的五步收口。

### 复核要点（`stale_after: 2027-06-01` 前）

1. 查 arXiv:2611.34923 是否出 v2 及后续修订，核对摘要数字与架构描述是否变化；
2. 查 `hustvl/MoLT` 仓库是否已发布完整实现、许可证与可运行性（当前 U-1 未核验）；
3. 回原表核对 E-1：7,168 词元核验究竟是 PPL 还是 CE、表号与统计方法（当前两口径并列未裁决）；
4. 查是否出现更大模型 / 更大 batch 的延迟复现，验证 996.6 ms 持平结论的适用范围；
5. 查是否出现与 PLT、LoopFold 等同设置对比，以及独立第三方复现；
6. 若公众号原文后续可获得，补做 S1 与 S4 的逐段比对，更新 F-056 同源判定（当前为 `flagged` 推断）。

### 已知未核验项

U-1 仓库内容 / U-2 核验原表 / U-3 公众号正文 / U-4 GLM-5.4 厂商数字 / U-5 后续版本与独立复现。详见 [06 篇](concepts/06-limits-and-boundary.md) §四。
