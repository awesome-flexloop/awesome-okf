# 更新历史

## 2026-12-23

- 新建 `ath-maas/` 组织级单 anchor 知识包：对 ATH-MaaS（原 AIDC-AI）2026-12-23 快照的 37 个公开仓库做全景可视化教程。session `sc-20261223-ath-maas`，链路 `R→I→E→V`，C 未获授权不提交。
- 信源稳定性（G0）：源仓库位于本机不纳入版本控制的实验区（操练场），按 AGENTS 约定不作为受跟踪文档信源；全部改为 GitHub origin URL + 短 commit hash 登记，包内不出现任何本地实验区路径与 `file:///` 地址。
- R 阶段：37 仓逐仓登记分支、HEAD、末次提交日期、许可、文件数与 `.py` 数（`references/source-inventory.md`）；事实台账 F-001～F-112（`references/facts.md`）；关键计数全部脚本统计。
- I 阶段：四条四元组洞察 I-1～I-4（薄仓库厚价值 / 统一与专精双轨 / 评测即产品 / 入口集成决定采纳），写入 `concepts/06-patterns-and-insights.md`。
- E 阶段：先写 references 三篇，再分批写 concepts 7 篇与 examples 2 篇，最后写 3 个子索引、根索引与本日志；全文 20 个 Mermaid 图块。
- V 阶段独立复核：用 Python（`os.walk` / `git ls-files -z` / `re`）重算 19 项计数断言，全部与 R 阶段一致；期间发现并修正两处口径：
  - `.py` 受跟踪数：按 `git ls-files` 文本输出 `endswith(".py")` 得 2,651，改用 `-z` NUL 分隔得 **2,653**（含非 ASCII 路径被 git 加引号导致尾部为 `py"`），事实表采用 2,653；
  - 磁盘可见文件：PowerShell 初计 6,050，`os.walk` 逐仓复算为 **6,049**；与受跟踪 6,059 的差额 10 = Marco-Voice 5 个 skip-worktree + flashinfer 5 个 submodule gitlink。
- 修正事实表两处细节：Ovis `docs/` 文件清单（F-065）、Ovis-Image 模块清单（F-067）；补登 Ovis 的 `ovis/serve` 与 `ovis/train` 结构（F-111、F-112）。
- 同步父级索引：`jishu/ai/ecosystems` 134→135 束、19→20 目录；`jishu/ai` 345→346；`jishu` 594→595；全库 803→804（域 9 / 组 65 不变）；同步 `doc/bundles/index.md`、`jishu/index.md`、`jishu/ai/index.md`、`jishu/ai/ecosystems/index.md`、`doc/index.md`、`README.md` 与 `doc/_search/okf-userdict.txt` 检索词表。
- 用户未要求提交；本次不执行 git add / commit / push。
- 边界：所有 benchmark 分数、加速倍数、显存要求均为 README 自述，未独立复现；examples 命令摘自 README，未实机执行；外部链接未做可达性检查。
- 门禁记录见下方“验证结果”段。

### 验证结果

| 检查 | 命令（工作目录 `projects/awesome-okf-xs`） | 结果 |
|---|---|---|
| UTF-8 | `python scripts/check-utf8.py` | 通过：14,535 个文件均为有效 UTF-8 |
| toctree | `python scripts/check-toctrees.py` | 通过：全部 `index.md` 引用有效，所有内容文档均可达 |
| 总索引五面对账 | `python scripts/check-bundles-index.py` | 通过：9 域 / 65 组 / 804 束，frontmatter、计数行、节标题、分组表、toctree 一致 |
| 资产基线 | `python scripts/check-asset-baseline.py` | 通过：`total_bundles` 804，残差 +0，`.spec/` 泄漏守卫通过 |
| 链接与 frontmatter | `python <repo>/.agents/scripts/docs-metadata/check-links.py --paths doc/bundles/jishu/ai/ecosystems/ath-maas <6 个父级索引> README.md --check-frontmatter-paths` | 通过：23 个文件 / 334 内联 / 288 本地 / 46 外部（未查外链）；frontmatter 路径字段全部有效。首跑报 1 处断链（`concepts/00-org-overview.md:113` 指向 `pixelle-video` 束少了 `../` 一层），改为 `../../../products/pixelle-video/index.md` 后复跑通过 |
| Sphinx 解析 | `sphinx-build -b dummy -E -q doc <临时输出> <本包 17 篇 md>`（conda py314，Sphinx 9.2.0） | 退出码 0；构建日志 357 行、354 条告警全部来自其他既有束，**本包命中 0 条**（`ath-maas` 路径 0 次）；另在隔离最小工程（myst_parser）单独重建本包，17 篇全部入 toctree，无本包内部告警，仅 5 条指向兄弟束相对链接的 `myst.xref_missing`（隔离副本不含兄弟束，属预期） |
| G0 文本核查 | 全文检索本地实验区路径、file 协议地址、本机盘符路径 | 无实际路径或地址；说明性文字仅以否定形式提及“不引用”；全部信源为 GitHub URL + 短 commit |

统计口径：17 个 Markdown 文件（7 概念 + 2 示例 + 3 references + 3 子索引 + 根索引 + 本日志）；20 个 ```` ```mermaid ```` 图块；事实 F-001～F-112 连续编号。

### 编排日志

```text
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S0 | event=CMD_START | session=sc-20261223-ath-maas | msg=方法论编排开始：ATH-MaaS 组织全景 OKF 教程 | ctx={"scenario":"knowledge","topic":"ath-maas","depth":"standard"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S2 | event=CHAIN_SELECTED | session=sc-20261223-ath-maas | msg=知识沉淀按 R-I-E-V 推进，C 等待明确授权 | ctx={"chain":"R-I-E-V","commit_authorized":false}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=R1 | event=CONCEPT_COMPLETED | session=sc-20261223-ath-maas | msg=37 仓信源台账与 112 条事实已落盘 | ctx={"repos":37,"with_commits":35,"empty":2,"facts":112}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G1 | event=GATE_PASSED | session=sc-20261223-ath-maas | msg=事实表为纯客观记录并标注证据级别 | ctx={"facts":112}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=I1 | event=CONCEPT_COMPLETED | session=sc-20261223-ath-maas | msg=四条四元组洞察已形成 | ctx={"insights":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G2 | event=GATE_PASSED | session=sc-20261223-ath-maas | msg=四条洞察含陈述/证据/反常识/行动 | ctx={"insights":4}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=E1 | event=CONCEPT_COMPLETED | session=sc-20261223-ath-maas | msg=候选模式 E-1 已形成（L1-draft，教学推演） | ctx={"patterns":1,"maturity":"L1-draft"}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=G3 | event=GATE_PASSED | session=sc-20261223-ath-maas | msg=模式含触发场景/核心步骤/7 条反模式/迁移推演 | ctx={"anti_patterns":7}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=V1 | event=CONCEPT_COMPLETED | session=sc-20261223-ath-maas | msg=19 项计数断言独立重算一致，修正 2 处口径 | ctx={"assertions":19,"corrections":2}
[CMD-LOG] | level=INFO | cmd=seven-concepts | step=S99 | event=CHAIN_COMPLETED | session=sc-20261223-ath-maas | msg=R-I-E-V 知识包落盘完成，未提交 | ctx={"files":17,"facts":112,"insights":4,"patterns":1,"commit_authorized":false}
```