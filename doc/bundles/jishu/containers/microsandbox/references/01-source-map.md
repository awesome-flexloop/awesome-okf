---
type: Reference
title: microsandbox 信源地图
description: 本束引用过的每份仓库文件的定位、提供的事实类别，以及「未钉版本」这一口径风险与补救方式
tags: [microsandbox, 信源, 源地图, 版本口径]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/tree/791e45a37241fe8f51c895d2658150e79b5d1b78"
    title: microsandbox 本地只读检出
    distance: 1
---

# microsandbox 信源地图

## 一、信源根

| 项 | 取值 |
|---|---|
| 上游仓库 | <https://github.com/superradcompany/microsandbox>（核对提交 `791e45a37241fe8f51c895d2658150e79b5d1b78`） |
| 读取方式 | 只读源码快照；不修改上游仓库，下列路径均为仓库相对路径 |
| 版本口径 | **未钉 tag**：本次核对提交为 `791e45a37241fe8f51c895d2658150e79b5d1b78` |
| 距离 | ① 级（源码仓库内原始文件） |

## 二、逐份文件清单

| 文件 | 提供的事实类别 | 对应事实 |
|---|---|---|
| `README.md` | 产品定位、六类负载、平台前提、启动口径脚注、CLI 与 Sandboxfile 示例、五语言示例、安装渠道、许可与致谢 | F-001 ~ F-022、F-064、F-065 |
| `AGENTS.md` | Project Map（三字母根与共享 crate）、受保护沙箱存储、Host Path Handling、Protocol Shape Freeze、Backward Compatibility Review、Rust 布局与风格、构建说明、Validation、提交与分支、文档规范 | F-023 ~ F-040、F-057 ~ F-063 |
| `docs/getting-started/introduction.mdx` | 官方定位陈述、Why 七条、用例枚举、五语言最小示例 | F-001、F-012、F-016 ~ F-021 |
| `crates/protocol/VERSIONING.md` | 双协议独立版本化、外层帧格式、generation 8–13、control 端点双栈分派、演进六规则、夹具与验证命令、已知未解兼容案例 | F-041 ~ F-056、F-066 |
| `COMPATIBILITY.md` | 兼容性总述与历史例外（与 `AGENTS.md` 的兼容章节互为正本） | F-036 ~ F-040 |

## 三、未覆盖但已确认存在的部分

以下内容在仓库中存在，但本束未逐份精读，因此不构成事实来源，仅作为后续扩写入口：

| 路径 | 预期内容 | 未读原因 |
|---|---|---|
| `crates/image/MATERIALIZATION.md` | 镜像到根盘的物化流程 | 与第 04 篇「镜像来源」重叠度高，本轮按需跳过 |
| `EXEC_IO_SPEC.md` | 执行 IO 的详细规范 | 已在 `VERSIONING.md` gen 10 一节覆盖默认限额与分块，细节留待扩写 |
| `docs/sandboxes/*.mdx` | 快照、网络、secrets 等专题页 | README 与 AGENTS 已覆盖结论层，专题页用于补实现细节 |
| `crates/*/src/**` | 具体实现 | 本束定位为「教程级解读」，不做逐行源码注释 |

## 四、版本口径风险与补救

| 风险 | 表现 | 补救 |
|---|---|---|
| 未钉 tag | 上游提交后，正文中的「当前 generation 为 13」可能过期 | 本束所有协议类结论都注明「当前」，并在 `stale_after` 收紧为半年 |
| 行号漂移 | 若采用行级锚点，无关提交即可使锚点失效 | 锚点统一采用文件级路径，牺牲精度换取稳定性 |
| beta 状态 | 接口与文档可能大改（F-005） | 概念层结论以「纪律」「结构」为主，避免绑定具体 API 名称 |
| 平台差异 | 所有性能/行为结论均受平台前提约束（F-006） | 示例篇统一声明「未实跑」，不输出任何实测数字 |

## 五、若要升级为「钉版本」信源

需要补三步（本轮未执行）：

1. 在源仓库执行 `git describe --tags --always` 与 `git rev-parse HEAD`，把 tag 与 commit 写进本页与 [事实锚点索引](02-anchor-index.md) 首段。
2. 用 `git ls-tree -r HEAD -- name-only` 固化文件清单，确认本页第二节的路径在当前版本仍存在。
3. 若需要行级锚点，以固化 commit 为基准重新取行号，并把「行号对应 commit」写进每条事实。
