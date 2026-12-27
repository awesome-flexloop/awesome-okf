# 更新日志

## 2026-12-26

- 新建 `gray-means-ai-boundary` 知识包：以「在具体场景解决具体问题的灰色手段，是 AI 替代不了的」为命题，按七概念场景 4（知识沉淀）R→I→E→V 链路完成多信源研究综述。
- 事实层：F-001 至 F-048 共 48 条连续编号（局部与默会知识 7 / 灰的形态与社会结构 9 / AI 已越过的能力线 8 / 真实场景里的失灵 10 / 当事人资格与法律边界 9 / 代价与中文语境 5），S-01 至 S-34 共 34 个信源，A/B/C 三级核验分级；13 条 P0 重点核对。
- 概念层：`concepts/` 10 篇（00 把话说清 → 01 规则为何留缝 → 02 四种形态 → 03 关系与人情 → 04 默会知识 → 05 当事人资格 → 06 AI 已越过的线 → 07 反面与代价 → 08 实践自检 → 09 可迁移模式）；`knowledge-map.md` 给 48 条事实归组与四条四元组洞察。
- E 阶段：萃取两个 L1 模式——「灰白黑三色分诊法」「地图—行者分置」，各含触发场景、核心步骤、4 条反模式、检验标准与跨领域迁移示例。
- V 阶段：四视角对抗审查 10 个攻击点，实际采纳 6 处改写（00 章定义与三色表、05 章三问与硬事实、06 章先列支持面、07 章代价与红线前置、08 章 8 问检查表、09 章灰→白迁移），记录于 `references/verification.md`。
- 归入 `sheke/personal-growth` 分组：分组索引 18→19 束；`sheke` 域 108→109 束；知识包总索引 frontmatter `total_bundles` 805→806，并同步正文计数、mermaid 节点、域节标题、分组表行、`doc/index.md`、`README.md`、`doc/_search/okf-userdict.txt`。
- 机械门禁（2026-12-26 实跑，py314）：
  - `scripts/check-toctrees.py` → 通过（全部 index.md 引用有效，所有内容文档可达）
  - `scripts/check-bundles-index.py` → 通过（9 域 / 65 组 / 806 束，五面一致）
  - `scripts/check-utf8.py` → 通过（14571 个文件均为有效 UTF-8）
  - `scripts/check-asset-baseline.py` → 通过（总索引 806 束与 `doc/index.md`、`README.md` 规模数字一致，行尾归一残差 +0）
  - 相对链接复核（`check-links.py --path doc/bundles/sheke/personal-growth/gray-means-ai-boundary --check-frontmatter-paths`，在子模块根执行）→ 通过（18 个 md / 61 个本地引用 0 断链 / 18 个 frontmatter 路径字段有效）；父分组索引 `personal-growth/index.md` 19 个本地引用 0 断链
  - F/S 编号集合回查（自写脚本）→ F-001~F-048 连续、S-01~S-34 连续，未定义引用为空，S 编号全部被引用
  - YAML frontmatter 解析 → 18 个文件全部可解析
  - 未验证：`invoke gates.all` 因环境缺 `invocations` 依赖无法运行；未执行 Sphinx 全量构建
- 未执行 git 提交或推送（提交动作交还用户授权）。
