# 更新日志

## 2026-12-01

**初始生成**（新建，非覆盖）。开工前已核对目标目录不存在，且工作区存在他方未提交 WIP（见下方「并发说明」）。

- 由微信公众号公开文章《手把手教你把Skill挂上支付宝挣钱，好手艺不该只有免费开源。》（2026-11-27）转化；路线 `chaptered-summary`（深度摘要 + 原创改写），非逐字转录。
- 落地 17 篇 Markdown：`index.md`、`log.md`、`concepts/`（index + 8 篇）、`references/`（index + 5 篇）；不设 `examples/`。
- 事实台账 F-001～F-068 共 **68 条**，连续无跳号；根 index、分组归档行、台账标题、本页四处表述一致。
- 外部核验：独立信源 1 个（腾讯新闻 2026-11-29），同源转载／改写 3 个不计入；20 项 P0 结论 ✅1 / ⚠️10 / ⭕1 / ❌1；`status: flagged`，`stale_after: 2027-01-31`。
- 索引接入：分组导航表加行、分组 toctree 追加、分组 description 束数 47→48、域导航行 47→48、总索引 sheke 节 97→98、mermaid 97→98、分组表 industry 47→48；全局 frontmatter／计数行／README／`doc/index.md` 按目录树真值对齐 762。

### 七概念链路执行记录（CMD-LOG）

```
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261201-skillpay-okf-wiki | msg=方法论编排开始：微信博文转 OKF Wiki 教程 | ctx={"scenario":"knowledge","topic":"skillpay-skill-monetization","depth":"deep"}
[CMD-LOG] | step=S1 | event=SCENARIO_DETECTED | msg=命中场景4知识沉淀（创作文档+深度研究+学习） | ctx={"matched":["沉淀","教程","洞察","学习"]}
[CMD-LOG] | step=S2 | event=CHAIN_SELECTED | msg=R→I→E→V→C，depth=deep，V 强制 | ctx={"chain":["R","I","E","V","C"]}
[CMD-LOG] | step=R1 | event=CONCEPT_COMPLETED | msg=68 条事实登记 + 20 项 P0 核验 + 勘误四清单 | ctx={"facts":"F-001~F-068"}
[CMD-LOG] | step=G1 | event=GATE_PASSED | msg=事实层无因果推断词，作者观点显式标注，数字/日期/URL 完整 | ctx={"g1":"pass"}
[CMD-LOG] | step=I1 | event=CONCEPT_COMPLETED | msg=3 条四元组洞察，证据均引用 F 编号 | ctx={"insights":3}
[CMD-LOG] | step=G2 | event=GATE_PASSED | msg=每条含陈述/证据/反常识/行动，维度不重叠 | ctx={"g2":"pass"}
[CMD-LOG] | step=E1 | event=CONCEPT_COMPLETED | msg=模式「交付边界先行」+ 3 层知识拆分 + 信源先行生成 | ctx={"pattern":"交付边界先行","maturity":"L1"}
[CMD-LOG] | step=G3 | event=GATE_PASSED | msg=触发边界/6 步/5 反模式/检验标准/跨场景迁移齐备，标注单案例 | ctx={"g3":"pass"}
[CMD-LOG] | step=V1 | event=CONCEPT_COMPLETED | msg=四视角 7 条实质意见，采纳 6 条并回写正文，修正后回归 | ctx={"adopted":6,"total":7}
[CMD-LOG] | step=V | event=GATE_PASSED | msg=V 门四视角全覆盖，采纳数≥2 | ctx={"v":"pass"}
[CMD-LOG] | step=A1 | event=CONCEPT_COMPLETED | msg=原子化为 8 篇 concepts + 5 篇 references，单篇 500–5000 字符 | ctx={"docs":17}
[CMD-LOG] | step=G4 | event=GATE_PASSED | msg=单一职责，交付物可独立验证（门禁 + 链接实解析） | ctx={"g4":"pass"}
[CMD-LOG] | step=S99 | event=CHAIN_COMPLETED | msg=全链路完成 | ctx={"gates":["G1","G2","G3","G4","V"]}
```

### 并发与计数口径说明（重要）

开工前 `git status` 显示工作区含**他方未提交 WIP**：`README.md`、`doc/bundles/index.md`、`doc/bundles/jishu/ai/index.md`、`doc/bundles/jishu/ai/models/index.md`、`doc/bundles/jishu/index.md`、`doc/index.md` 六个已改文件，以及 `seed-audio-1-5/`、`molt-mixture-of-loops-transformer/` 两个未跟踪 bundle。HEAD 为 `8a13a329`。

**开工基线（我动手前）**：`check-bundles-index.py` 3 处漂移，全部指向 jishu（frontmatter 760 vs 树 761、节标题 562 vs 563、分组表 562 vs 563）；`check-toctrees.py` 15 处断链／孤儿，全部位于 `molt-mixture-of-loops-transformer/`；`check-utf8.py` 通过。按「基线先测、按规则类型计数比差额」判为**他方存量**，不归因本包。

**执行期间发生并发写入**：另一会话把总索引 frontmatter 由 760 改为 761、把 README／`doc/index.md` 对齐 761、把 jishu 技术域改为 563，并补完 `molt-mixture-of-loops-transformer/` 的 concepts 与父级 toctree（`jishu/ai/practice/index.md` 新增改动）。结果：本包第一次批量替换在断言 `total_bundles: 760` 时命中 0 次而**主动中止**（前两个分组索引文件已写入），`check-toctrees.py` 随之由 15 处转为 0 处。这不是匹配错误，而是目标值被并发改写；处理方式是用当前磁盘真值重新测量，不盲目重试。

**最终口径**：工作区写**目录树真值**（762 束 = 他方 WIP 计入后的 761 + 本束 1），五面一致；提交时（本轮**未执行提交**）应按「HEAD + 仅本束增量」隔离暂存，避免把他方 WIP 带入本束提交。计数文件一律用**字节级精确替换 + 唯一命中断言**修改，不整文件重写、不翻行尾（本仓 `eol=lf`，实测 6 个索引文件均 LF/no-BOM）。

**最终门禁**：`check-bundles-index.py` EXIT=0（9 域／65 组／762 束，五面一致）、`check-toctrees.py` EXIT=0、`check-utf8.py` EXIT=0（13771 文件）。本包引入的新增问题数为 0。

### 规范与门禁记录

- 启动协议：根 `AGENTS.md` 三锚点回读通过 → `projects/AGENTS.md` → `projects/awesome-okf-xs/AGENTS.md`（嵌套优先），内容敏感度预检判定 Public，落点 `doc/bundles/`。
- 规范：OKF v0.2 frontmatter、`rules/frontmatter.md`（`okf_version` 仅根 index）、`global-core-rules.md` §3 bundle 导航完整性、文件名为 ASCII kebab-case。
- 未建主仓 `.trae/specs/` 三件套：用户只指定 bundle 落点，且子项目规范自治、保持轻量；事实台账唯一真值源即 `references/article-source.md`，因此**无双份 F 编号漂移风险**。此决策在此留痕。
- 门禁实测（项目 venv `./.venv/Scripts/python.exe`，Python 3.14）：`invoke gates.toctrees` / `gates.bundles` / `gates.utf8` 三道均 EXIT=0。`gates.redline` 因 `tasks/gates.py` 硬写 `python -m pytest` 而 venv 与系统 python 均未安装 pytest 无法执行，本包 0 个 `.py` 文件故红线不适用；另以 AST 等价扫描全仓 79 个 `.py` 自证（5 处命中全在 `.temp/`、`doc/_ext/`、教程示例等既有存量）。`gates.assetbaseline` EXIT=1，失败项为「工作区归一后字节与 HEAD 残差 +298435 超过容差」，系提交前在途内容（他方 WIP + 本包 17 篇）成残差，脚本自身要求「先提交或 stash 工作区变更再复跑」，属预期状态，不作本包质量判据。
- 自建机械自检：内联 Markdown 链接 86 条 0 失败、toctree 条目 16 条 0 失败、F-001～F-068 连续无跳号且全包引用最大 F-068 无越界／无未定义编号、17 篇全部 LF / no-BOM / 无敏感路径、8 篇概念页字符数均在 500–5000、frontmatter 字段齐备。
- 口径修正留痕：初稿把 `00`～`07`（8 篇）手写为「7 篇教程／共 16 篇」，机械比对 `rglob('*.md')` 得 17 篇后，已同步修正根 index、log、知识地图、concepts/index、对抗审查与分组索引共 9 处，全包 0 残留。
