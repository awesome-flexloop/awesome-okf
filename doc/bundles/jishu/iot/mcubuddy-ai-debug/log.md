# 生成日志（Log）

> 本日志记录《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》OKF 知识包的生成过程、质量门与决策依据，供后续维护者审计与复核。方法论链路：**seven-concepts-cmd 七概念元编排（场景 4 知识沉淀，R→I→E→V→C）→ blog-article-to-okf-wiki 七阶段工作流**。CMD-LOG session：`sc-20261211-mcubuddy-ai-debug`。

## 2026-12-11：初始版本（R→I→E→V）

### R 阶段：信源先行与事实采集

- **内容敏感度预检（阶段 0）**：公开内容（`mp.weixin.qq.com/s/c_shHosWQDH80qzt-Ru3Gg` 公开推文，URL 参数仅 `from=industrynews` / `color_scheme=light`，无 `code=` / `token=` / 邀请码，无登录墙/验证码/付费墙）→ 标准工作流，bundle 入 `jishu/iot/`。
- **对象**：公众号「二进制人生」《McuBuddy：专为 MCU 开发打造的开源 AI 调试助手》（2026-12-09 19:02，原创，IP 属地广东）。
- **信源定性**：**技术自媒体对开源项目的介绍性综述**（信源距离第三类"第三方综述"）。作者未声称亲手实测；项目方为开源项目自述（第一方文档，MIT，基于 `SolarWang233/mcudbg` 延续）。
- **提取方式**：WebFetch 首次即成功返回全文（八节完整）。注：Skill 文档记载 `mp.weixin.qq.com` 常被 WebFetch 反爬（13/13 拦截、建议改用 browser_use），本次属**例外**，如实记录。
- **官方源采集**：WebFetch 六个官方文档 + PyPI 页面——README、Tool Reference、Generated Tool Catalog、Support Matrix、Architecture、CHANGELOG、PROJECT_GUIDE、PyPI。
- **事实登记**：F-001 ~ F-066 连续编号（无跳号）。A~G 为博文（46 条，F-001~F-046），H 为官方源核验补充（20 条，F-047~F-066）。分类约定：O=客观事实（博文叙述）｜V=作者观点/判断｜S=官方/第三方口径。
- **P0 权威核验**：以官方仓库文档与 PyPI 页面为权威源，形成 V1~V15 十五项声明簇。
  - 结论：**✅ 12 / ⚠️ 3 / ❌ 0**。
  - ⚠️ 三项全部源于**官方自身在不同版本/不同文档间的口径漂移**，非博文错误：
    - V12：probe-rs 能力范围——main（0.6.1）称覆盖 Flash 与 RTT，PyPI 0.5.1 页面称「does not yet cover Flash, RTT, SWO」（F-059 / F-061）。CHANGELOG 0.6.0 可解释差异（0.6.0 才加入 probe-rs 的 ESP32 flashing / RTT capture）。
    - V13：两条安装路径——博文与 README main 给 `pip install "McuBuddy @ git+..."` + `"command": "McuBuddy"`；PyPI 给 `pip install McuBuddy`（0.5.1）+ `{"command":"python","args":["-m","McuBuddy"]}`（F-012 / F-060）。
    - V14：官方文档内部计数漂移——`tool-reference.md` 的 Core tools 列表 18 项（缺 `get_runtime_config`），生成目录 `default` 段 19 项（F-052 / F-054）。
  - 关键 ✅：本地 stdio-only 定位（V1）、19 个默认工具（V2）、7 工具集与无聚合 profile（V3）、启动时固定（V4）、四后端（V5）、MCP 非硬件协议（V6）、Keil Windows 依赖（V7）、两块重点验证板 + 两个预检配置（V8）、五类安全分级（V9）、只读≠零影响（V10）、五类边界分类（V11）、Alpha + MIT（V15）。
  - **本文无成效数字**（无提效倍数/节省工时），故无营销数据可核；本包亦不引入任何效率承诺。

### I 阶段：骨架判定

- **操作可复现性两问**：① 有读者可照做的安装/配置/代码/调用流程？→ **是**（pip 安装命令、MCP 配置 JSON、`MCUBUDDY_TOOLSETS` 环境变量、只读检查提示词、HardFault 排查提示词、Keil 六步）；② 流程经作者实测、具备可复现性？→ 博文作者未声称实测，但官方文档给出**带版本号、带步骤顺序、带输入输出**的完整流程（Python 3.10+、19 工具、工具调用序列、`doctor()` → `read_stopped_context()` 等），可独立复现 → **两问皆"是"，设 `examples/`**。
  - 与 `riscv-automotive`（产业评论、无操作流程、无 examples）形成对照：本文是**工具上手类**内容，examples 有真实承载。
  - **但如实标注**：三个示例均声明"本包未实测"，流程来自博文与官方文档。
- **归属**：`jishu/iot/mcubuddy-ai-debug/`。判定依据：① 主线实体是 MCU 板级调试工具，属嵌入式/IoT 工具链；② `jishu/iot` 已有「📰 端侧 AI 资讯（博文核验）」板块与 `embedded-weekly-03` / `xingchen-300-edge-ai` / `rtx-spark` / `riscv-automotive` 四个同品类先例；③ 单篇博文不新建分组。
- **三层拆分**：是什么（00）→ 解决什么问题（01）→ 怎么组织（02）→ 边界在哪（03）；可演练内容入 `examples/`（01 安装配置 / 02 首次只读检查 / 03 HardFault 排查）。
- **status 裁决**：0 ❌、核心声明全部成立，但无独立硬件实测且存在三处官方版本漂移 → **draft**，**不置 flagged**；`stale_after: 2027-06-30`。

### E 阶段：bundle 生成（信源先行顺序）

references/article-source → references/verification → references/index → concepts/00 → concepts/01 → concepts/02 → concepts/03 → concepts/index → examples/01 → examples/02 → examples/03 → examples/index → index.md → log.md，共 14 个文件。所有具体声明挂 F 编号；三处 ⚠️ 在正文保留双口径并指向核验报告；官方自述的"已验证"在 index 与 concepts/03 显式限定为项目方登记记录。

### V 阶段：机械门禁与索引接入

- **gates 环境说明**：仓库 `scripts/` 下存在 `check-toctrees.py` / `check-utf8.py` / `check-bundles-index.py` / `check-section-anchors.py` / `check-asset-baseline.py`；`pyproject.toml` 声明 `invocations>=4.0` 但仓库根**无 `tasks.py`**，故 `invoke gates.*` 不可用。本会话以**脚本直跑（Python 3.14）+ 手动等效核验**执行，未谎报"invoke gates 通过"。

| # | 门禁项 | 方法 | 结果 |
|---|--------|------|------|
| 1 | 双份 F 编号集合 | spec `facts.md` ↔ `references/article-source.md` 正则 `^\|\s*F-(\d{3})\s*\|` 集合比对 | ✅ 各 66、集合相等、F-001~F-066 连续、0 重复 |
| 2 | 每级 index 含 toctree | 4 个 index.md 的 toctree 块条目数与文件存在性 | ✅ 根 4 / concepts 4 / examples 3 / references 2，缺失 0 |
| 3 | toctree 导航完整性 | `scripts/check-toctrees.py` | ✅ 通过（全部 index.md 引用有效，所有内容文档均可达） |
| 4 | 相对链接可达 | 正则提取 + 路径存在性（14 文件） | ✅ 0 断链 |
| 5 | UTF-8 strict | `scripts/check-utf8.py`（本包 14 文件 / 全 doc 13818 文件） | ✅ 两级均通过 |
| 6 | frontmatter 必需字段 | 逐文件解析 frontmatter 顶层键（log.md 除外） | ✅ 13 文件均含 okf_version/type/title/description/generated/status |
| 7 | 敏感信息零残留 | grep 检索 `file` 协议绝对路径 URI 与家目录绝对路径前缀 | ✅ 0 命中 |
| 8 | 计数与索引接入 | `jishu/iot/index.md` 导航+toctree；`scripts/check-bundles-index.py` 五面计数对账 | ✅ 9 域 / 65 组 / 765 束，五面一致 |
| 9 | 概念页原子化门 | 字符数区间 500–5000 | ✅ concepts 4 页 2482–3752 字符、examples 3 页 2367–2974 字符 |

- **基线对照**：为区分「本包引入的漂移」与「存量漂移」，先在 `git archive HEAD` 干净树跑 `check-bundles-index.py`（764 束，五面一致通过），确认工作区的 3 处 +1 漂移全部由本包新增 1 束引入，随后按目录树真值同步 `bundles/index.md`（total_bundles 764→765、计数行、jishu 节标题 565→566、iot 分组行 11→12）与 `jishu/index.md`（iot 行 10→12），复跑至通过。
- **生成物计数复核**：`tool-catalog.generated.md` 按工具集逐行计数（build_flash 16 / default 19 / diagnose 11 / experimental 6 / logs 11 / probe 51 / rtos 4），合计 118，与 F-053 登记值一致。

- **四视角对抗审查**：
  - **魔鬼代言人**：博文是否把项目方自述当成了独立结论？→ 是的风险存在。已在 index 顶部、concepts/03、examples 导航三处显式声明"本包不含独立硬件实测"；核验报告开篇即声明信源距离与核验目标边界。✅
  - **新人视角**：术语门槛——CFSR/HFSR、DWARF、CMSIS-SVD、UV4.exe 对非嵌入式读者是黑话。→ concepts/01 用"四个证据层"表格给每个术语配了"提供什么/依赖什么"；concepts/00 用四层架构图先建立整体印象。✅
  - **老板视角**：投入产出——本包能回答"该不该试"吗？→ concepts/03 末尾加了「一张边界速查表」，6 行覆盖"能做/部分能做/不能做"，并给出依据 F 编号。✅
  - **未来视角**：版本漂移会持续。→ index 的 stale_after 段列出四条提前复核触发条件（PyPI 与 main 收敛或分叉、default 工具数变化、脱离 Alpha、出现独立第三方实测）。✅
  - **采纳修正**：审查后补入 ① examples 导航页的"接了电机/继电器先读哪一节"提示；② concepts/03 的边界速查表；③ 核验报告清单 ② 中"104 vs 118"的双口径说明（104 为 0.5.0 历史快照、118 为当前生成目录计数）。

### 索引接入与计数

- `jishu/iot/index.md`：「📰 端侧 AI 资讯（博文核验）」板块新增 `mcubuddy-ai-debug` 表行 + toctree 条目。
- `bundles/index.md`：`total_bundles` 764→765、计数行、jishu 节标题 565→566、iot 分组行 11→12 并在说明列追加本包。
- `jishu/index.md`：iot 分组行束数 10→12 并在说明列追加本包。
  - ⚠️ 其中含一处**存量漂移修正**：基线（HEAD）时 `jishu/index.md` 的 iot 行写 10、`bundles/index.md` 写 11，而目录树实际为 11 束；`check-bundles-index.py` 只对账 `bundles/index.md` 五面，不覆盖 `jishu/index.md` 分组表，故该漂移此前未被拦截。本次按目录树真值一并修正为 12，非本包引入。
- 全部同步后 `check-bundles-index.py` 五面对账通过（9 域 / 65 组 / 765 束）。

## 文件清单

| 文件 | 说明 |
|------|------|
| index.md | 包入口（okf_version 0.2，性质声明 + 四个要点 + 导航 + 信任与生命周期 + 8 条已知边界） |
| log.md | 本文件 |
| concepts/index.md | 概念地图与四条学习路径 |
| concepts/00-what-it-is.md | 定位与四层架构（F-006~F-008、F-019~F-024、F-064） |
| concepts/01-evidence-first.md | 证据优先与五类边界（F-009、F-010、F-025~F-032、F-045、F-066） |
| concepts/02-tool-surface-and-safety.md | 19 工具 / 7 工具集 / 5 类操作（F-014~F-018、F-033~F-039、F-052~F-054、F-063、F-065） |
| concepts/03-limits-and-boundaries.md | 验证范围与版本漂移（F-040~F-046、F-055~F-062） |
| examples/index.md | 示例导航 |
| examples/01-install-and-configure.md | 两条安装路径与 MCP 配置（F-011~F-018、F-042、F-060） |
| examples/02-first-readonly-check.md | 首次只读检查提示词（F-027、F-036、F-039、F-066） |
| examples/03-hardfault-diagnosis.md | HardFault 排查（F-025~F-032、F-037、F-038、F-042） |
| references/index.md | 参考资料索引 |
| references/article-source.md | 8 个信源登记 + F-001~F-066 全部事实 |
| references/verification.md | V1~V15 十五项 P0 核验 + 口径四清单 + 残余不确定性 |

## 已知遗留

1. **无独立硬件实测**：所有硬件能力结论来自项目方自述文档与 `validation/*.json` 登记记录，本包未复现。
2. **示例未实测**：三个 examples 的提示词模板与工具序列未经真实硬件环境验证。
3. **版本口径未冻结**：main（0.6.1）与 PyPI（0.5.1）在 probe-rs 能力、安装命令、MCP 配置三处描述不同。
4. **官方文档内部计数漂移**：`tool-reference.md` 18 项 vs 生成目录 19 项，本包以生成物为准。
5. **gates 未以 invoke 运行**（仓库缺 `tasks.py`），以 `scripts/*.py` 直跑 + 手动等效核验代偿。
6. **子模块提交待执行**：当前为未提交工作区状态，按约定拆分为子模块与主仓两次原子提交（主仓提交含 submodule 指针变更）。
