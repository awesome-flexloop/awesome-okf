# microsandbox Bundle 更新日志

## 2026-12-14 - 初始版本

### 新增

- 初始化 microsandbox OKF Wiki Bundle 结构（锚点束：`concepts/` + `examples/` + `references/`）
- **concepts/** 概念文档（7 篇）：
  - `01-what-is-microsandbox.md` - 定位、适用负载与平台前提（启动口径的平台限定）
  - `02-architecture-and-crates.md` - `sdk/`／`crates/`／`packages/` 三字母根与共享 crate、`agentd`
  - `03-protocol-and-generations.md` - 三条 wire 协议、帧格式、generation 8–13、六条演进规则
  - `04-snapshot-fork-and-lifecycle.md` - fork／snapshot／detached 的语义边界与常见误判
  - `05-protected-storage-and-secrets.md` - `sbx/guest-state/` → `/.msb` 单点导出与 secrets 注入纪律
  - `06-sdk-surface-and-compatibility.md` - 五语言 SDK 形态、兼容地板与 8 方向复核
  - `07-engineering-conventions.md` - 提交规范、Rust 分节顺序、macOS 签名、四类校验命令
  - `index.md` - 概念索引与学习路径
- **examples/** 示例文档（2 篇）：
  - `01-cli-quickstart.md` - 六条安装渠道与 `msb` 命令序列（run／exec／fork／snap／tree）
  - `02-sdk-and-sandboxfile.md` - Sandboxfile YAML 与 TS／Rust／Python／Go／Ruby 最小片段
  - `index.md` - 示例索引（含「未在本环境实跑」声明）
- **references/** 参考文档（3 篇）：
  - `01-source-map.md` - 读过的文件清单、每份文件提供哪类事实、未钉 tag 的风险
  - `02-anchor-index.md` - F-001 ~ F-066 逐条摘要与仓库相对路径锚点
  - `03-glossary.md` - 术语表与易混淆对照
  - `index.md` - 参考索引与锚点使用约定
- **根文件**：
  - `index.md` - Bundle 主页（问题背景、五条洞察、三条主线导航、E 阶段可迁移要点与反模式）
  - `log.md` - 本更新日志

### 基于源码版本

- 上游源码：<https://github.com/superradcompany/microsandbox>；本次核对提交：`791e45a37241fe8f51c895d2658150e79b5d1b78`（快照未另钉 tag，以该完整提交哈希为版本口径）
- 事实编号：F-001 ~ F-066（共 66 条），逐条锚点见 `references/02-anchor-index.md`
- 核心信源：`README.md`、`AGENTS.md`、`crates/protocol/VERSIONING.md`、`docs/getting-started/introduction.mdx`、`COMPATIBILITY.md`
- 锚点口径：**文件级**仓库相对路径，不含行号；行号会随上游提交漂移，故不承诺行级稳定
- 生命周期：`status: draft`（上游自述 beta + 信源未钉 tag）、`stale_after: 2027-06-14`
- 执行边界：示例文档中的命令与代码取自官方文档，**未在本工作区实跑**（当前环境为 Windows 且不具备 WHP 条件）
