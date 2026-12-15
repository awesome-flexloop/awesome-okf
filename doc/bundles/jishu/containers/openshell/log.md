# 更新日志

## 2026-12-14

* **初始生成（OKF 知识包 · 知识沉淀链路 R→I→E）**：首次创建 `openshell/` 知识包，以 seven-concepts-cmd 的「知识沉淀」场景链路 `R → I → E` 生成，V（对抗审查）与 C（原子提交）按需未执行。全部事实基于上游仓库的参考检出逐文件核验，共 40 条主题事实（另含 4 条守卫补充条目）。
  * **R（复盘）产物 —— [facts.md](facts.md)**：六节表格登记 F1–F40。分节为工程与仓库结构（F1–F11）、四层架构与中介通道（F12–F20）、策略栈与形式化验证（F21–F27）、身份与凭证（F28–F31）、可观测性与遥测边界（F32–F37）、交付形态与生态（F38–F40），另设「贡献纪律与代码守卫」补充节登记 F40-a…F40-d。每条仅陈述可观测属性或文件内容，不含因果推断，并附仓库相对路径锚点。
  * **I（洞察）产物 —— [insights.md](insights.md)**：6 条四元组洞察（现象 / 根因 / 影响 / 建议）——crate 划分即信任边界编码；策略「声明求可读、执行求不可绕过」的双轨结构；凭证在最后一跳注入；安全评审左移为形式化差异证明；审计价值取决于可与什么 join；发布节奏本身是安全属性。末附「洞察之间的结构关系」表，说明六条之间的依赖与支撑关系。
  * **E（萃取）产物 —— [patterns.md](patterns.md)**：把不可信工作负载的运行面治理提炼为「划定信任边界 → 去能力化 → 内核强制 → 单一中介通道 + 逐连接流控 → 策略声明与派生 → 变更前形式化证明 → 结构化审计 + 代际 join」七步落地法，配 5 条反模式、6 个跨场景迁移与模式边界（不适用情形）。
  * **Concepts 6 篇**：[00 - 四层信任边界与进程拓扑](concepts/00-architecture.md) 四层分工表 + Sandbox Protocol 单连接多流 + 传输由 driver 选择 + 45 个 crate 的命名分层；[01 - 隔离与内核级强制](concepts/01-isolation-enforcement.md) 身份与能力归零 + Landlock + seccomp user notification 四步中介链 + isolation backend 契约；[02 - 策略体系与形式化验证](concepts/02-policy-and-proving.md) 四域约束 + 策略栈四层 + 派生链 + prover 三类风险 + generation join；[03 - 身份、信任链与凭证不落地](concepts/03-identity-and-credentials.md) SPIFFE/SPIRE + 三层信任叠加 + 最后一跳注入 + 三类 credential driver + OIDC 与 JWT-SVID 的主体区分；[04 - 可观测性](concepts/04-observability.md) OCSF 选型 + 七类事件与七个 builder + 五档 severity + 双发 + 代码守卫 + 遥测采集边界；[05 - 扩展面、部署形态与发布节奏](concepts/05-extensibility-and-deployment.md) 四类扩展点 + 进程内/进程外权衡 + `deploy/` 五形态 + 三通道与 N-1 窗口 + 四语言 SDK 版本对齐 + 贡献纪律。
  * **Examples 2 篇**：[01 - 从零跑通](examples/01-quickstart.md) 安装、创建沙箱、进入沙箱验证身份与能力归零、安装 agent、在网关侧观察决策事件、验证拒绝路径的六步闭环，附 6 项验收清单与常见问题表；[02 - 策略变更评审](examples/02-policy-review.md) 提案 → prover 证明 → 逐条复核 → 灰度取 generation → 正查与反查对账的五段流程，附评审模板与常见失败形态表。两篇均不罗列未经验证的 CLI 子命令，命令细节以官方文档站与 `proto/` 契约为准。
  * **References 1 篇**：[信源登记簿](references/index.md) 登记两个上游信源（源码仓库、官方文档站）、锚点书写约定、F1–F40 逐条「事实编号 → 文件锚点 → 复核动作」索引，以及各概念与示例文档的主依据锚点对照表。
* **溯源声明**：全部内容文档在 frontmatter 的 `sources` 字段指向 [references/index.md](references/index.md)，形成「文档 → 信源登记簿 → 仓库文件锚点」三级可追溯链；事实条目不写本机绝对路径，也不记录参考检出的落盘位置。
* **生命周期字段**：内容文档统一 `status: stable`、`stale_after: 2027-06-14`，`generated.by` 与 `verified.by` 分列记录生成与核验通道（事实类为 `process:grep-v`，洞察与模式类为 `process:seven-concepts-v`），两者分离便于追溯。选半年为窗口，是因为上游处于 0.1.x 快速演进期，crate 划分、策略栈分层与发布通道定义均可能调整。
* **落位与域级注册**：本知识包注册于 `doc/bundles/jishu/containers/index.md` 容器生态域，与同域的 `cubesandbox`（AI Agent 安全微沙箱）构成相邻语义；该域分组表新增一行、toctree 新增 `openshell/index`，总索引 [doc/bundles/index.md](../../../index.md) 的束数计数同步更新。
* **边界声明**：本知识包是教程与架构解读，不是 OpenShell 官方文档的替代品；涉及命令参数、proto 字段与版本行为时，以官方文档站与 `proto/` 契约的原文为准。
