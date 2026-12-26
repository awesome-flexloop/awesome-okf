# 更新日志

## 2026-12-26

- 新建 `ai-human-boundary` 知识包：以「人和人之间的事情，AI 永远做不了的」为命题，按七概念场景 4（知识沉淀）R→I→E→V 链路完成多信源研究综述。
- 事实层：F-001 至 F-042 共 42 条连续编号（共情与语言 8 / 信任与担责 7 / 互惠与共同承诺 3 / 时间与古典 7 / 承诺与修复 4 / 在场与照护 5 / AI 陪伴证据与风险 8），S-01 至 S-35 共 35 个信源，A/B/C 三级核验分级；11 条 P0 重点核对。
- 概念层：`concepts/` 10 篇（00 三层边界框架 → 01 共情悖论 → 02 信任与担责 → 03 互惠与共同承诺 → 04 时间与共同历史 → 05 承诺宽恕修复 → 06 在场与身体 → 07 反面与代价 → 08 实践自检 → 09 可迁移模式）；`knowledge-map.md` 给 42 条事实归组与四条四元组洞察。
- E 阶段：萃取两个 L1 模式——「四问边界法」「工具位—当事人位分置」，各含触发场景、核心步骤、4 条反模式、检验标准与跨领域迁移示例。
- V 阶段：四视角对抗审查 9 个攻击点，实际采纳 5 处改写（01 章改写、04 章对照表、06 章反例对照、07 章支持面先行、00 章"永远"立场声明），记录于 `references/verification.md`。
- 归入 `sheke/personal-growth` 分组：分组索引 17→18 束；`sheke` 域 107→108 束；知识包总索引 frontmatter `total_bundles` 804→805，并同步正文计数、mermaid 节点、域节标题、分组表行、`doc/index.md`、`README.md`。
- 机械门禁（2026-12-26 实跑，py314）：
  - `scripts/check-toctrees.py` → 通过（全部 index.md 引用有效，所有内容文档可达）
  - `scripts/check-bundles-index.py` → 通过（9 域 / 65 组 / 805 束，五面一致）
  - `scripts/check-utf8.py` → 通过（14553 个文件均为有效 UTF-8）
  - `scripts/check-asset-baseline.py` → 通过（总索引 805 束与 `doc/index.md`、`README.md` 规模数字一致，行尾归一残差 +0）
  - 相对链接复核（`check-links.py --path doc/bundles/sheke/personal-growth/ai-human-boundary --check-frontmatter-paths`，在子模块根执行）→ 通过（18 个 md / 60 个本地引用 0 断链 / 18 个 frontmatter 路径字段有效）
  - F/S 编号集合回查（自写脚本）→ F-001~F-042 连续、S-01~S-35 连续，未定义引用为空，S 编号全部被引用
  - YAML frontmatter 解析 → 18 个文件全部可解析
  - 未验证：`invoke gates.all` 因环境缺 `invocations` 依赖无法运行；未执行 Sphinx 全量构建
- 未执行 git 提交或推送（提交动作交还用户授权）。
