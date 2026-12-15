---
type: Concept
title: 工程规范与校验门
description: Conventional Commits 与签名提交、Rust 文件强制分节顺序、macOS 构建签名要求、以及六类提交前校验命令
tags: [microsandbox, 工程规范, Rust, clippy, codesign, CI, 提交规范]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/AGENTS.md"
    title: 仓库 AGENTS.md（Rust Layout And Style / Validation / Commits / Documentation And Examples 四节）
    distance: 1
---

# 工程规范与校验门

> **一句话结论**：这个仓库把「风格」写成了可机检的硬规则（文件内分节顺序、`missing_docs` 警告、clippy `-D warnings`），把「构建」写成了带平台的强制步骤（macOS 必须重签名），因此它的规范文档可以直接当提交前检查表用。

本篇覆盖 **F-057 ~ F-063**。

## 一、提交与分支

| 规则 | 内容 | 依据 |
|---|---|---|
| 提交信息 | Conventional Commits | F-057 |
| 签名 | `git commit -S`（签名提交） | F-057 |
| 分支 | 不得直接提交到 `main` | F-057 |

签名提交与「不直提 main」共同约束的是**可追溯性**：跨语言、多 crate 的仓库里，一个改动往往要同步多处，签名让「谁改的、在哪台机器上改的」可核，禁止直提让每次改动都有审查窗口。

## 二、Rust 文件的分节顺序

规范强制单个 Rust 文件内部的分节顺序：（F-058）

```
Constants → Types → Methods → Trait Implementations → Functions → Macros → Re-Exports → Tests
```

两条配套细节值得单独记：

1. **每节之间用 100 个短横线分隔**，形成可机检、可视化的一致性。
2. **`Re-Exports` 必须放在 `Tests` 之前**——这是为了规避 `clippy::items_after_test_module` 告警。也就是说，这条顺序不是审美偏好，而是**被 lint 反向约束**的结果。

配套的布局约定：（F-059）

| 约定 | 内容 |
|---|---|
| 目录布局 | `lib/lib.rs` + `bin/main.rs`（库与二进制分离） |
| 文档警告 | `#![warn(missing_docs)]` |

`missing_docs` 强制公共项必须有文档，这与第 03 篇「协议常量必须可见」相呼应——协议 generation 常量、帧上限这类数字若没有文档，后续维护者无法判断能否修改。

## 三、平台相关的构建步骤

macOS 本地构建有一个不可省略的后处理步骤：（F-060）

```bash
codesign --entitlements msb-entitlements.plist --force -s - build/msb
```

原因是 microVM 需要虚拟化相关 entitlement，而本地增量构建不会自动签名。这条规则的价值在于它解释了一类高频故障：**「代码没问题、编译通过、但一运行就失败」在 macOS 上常常是签名/entitlement 问题**，不是逻辑问题。

## 四、六类校验命令

`AGENTS.md` 的 Validation 一节给出的命令可按「语言栈」分组：（F-061、F-062）

| 栈 | 命令 | 判什么 |
|---|---|---|
| Rust 格式 | `cargo fmt --all -- --check` | 只检查不修改 |
| Rust 静态 | `cargo clippy --workspace --all-targets -- -D warnings` | 告警即错误 |
| Rust 测试 | `cargo test --workspace` | 全工作区 |
| 任务入口 | `just build` / `build-msb` / `build-agentd` / `setup` / `install` | 构建与安装 |
| Python SDK | `uv sync --group dev` → `uv run maturin develop --release` → `uv run pytest` → `ruff` | 绑定编译 + 测试 + 风格 |
| Node | `npm ci` / `build` / `test` / `typecheck` | 双实现侧 |
| Go | `go test -count=1 .` 与 `-tags "smoke microsandbox_ffi_path"` | 默认与冒烟标签 |

三条观察：

- **`-D warnings` 是关键**：clippy 默认只是提示，加上 `-D warnings` 才成为门禁。这也是第二节「Re-Exports 放在 Tests 之前」存在的直接原因。
- **`go test -count=1`** 显式禁用测试缓存，避免「缓存命中即通过」的假绿。
- **`-tags "smoke microsandbox_ffi_path"`** 表示冒烟测试需要显式开启，默认不跑——这通常意味着它依赖真实的 FFI 路径或平台能力。

## 五、文档规范

文档侧的四条规则：（F-063）

| 规则 | 内容 |
|---|---|
| SDK 参考页 | **不用表格** |
| 示例 | 折叠进 `<Accordion title="Example">` |
| Rust 示例 | 顶部导入所需类型 |
| 迁移文档 | 扩既有版本指南，**不新开页** |

第一条与第三条来自同一个经验：SDK 参考页的读者是「复制粘贴型使用者」，表格会迫使他们横向扫读，折叠示例则让他们直接拿到可运行片段。第四条是信息架构纪律——**迁移指南按版本聚合，不按话题分叉**，否则读者需要同时打开多页才能完成一次升级。

## 六、洞察

**工程规范的可执行性来自「每条规则都有一个能失败的检查」。**

- **现象**：分节顺序由 clippy 告警兜底（F-058），公共文档由 `missing_docs` 兜底（F-059），格式与静态检查用 `--check` 与 `-D warnings`（F-061），Go 用 `-count=1` 关闭缓存（F-062）。
- **根因**：规范若不绑定检查，就退化为「新人须知」；而跨语言仓库的贡献者背景差异大，靠口头约定无法收敛。
- **影响**：代价是每次新增规则都要同时增加一条检查，规则数量与 CI 时长同步上升；收益是「风格争议」从评审环节前移到工具环节，评审只讨论设计。
- **建议**：写规范时逐条问「这条能否被机器判为违反」；不能的改写成可判形式，或明确标为「约定」而非「规则」，避免二者混在一起导致整体可信度下降。

## 七、小结

三句话：**格式与风格全部绑定到会失败的命令**；**macOS 构建失败先怀疑签名而非逻辑**；**文档按读者任务组织，迁移指南按版本聚合**。
