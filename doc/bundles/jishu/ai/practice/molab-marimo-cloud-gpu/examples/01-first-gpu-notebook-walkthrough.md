---
okf_version: "0.2"
type: Example
title: "纸面演练 1：从合规预检到挂载 GPU 的首次上手"
description: "按微信短帖的六步路径，补齐合规预检、资格确认、会话预算与产物落点——纸面演练，未实测"
tags: [molab, marimo, gpu, walkthrough, paper-drill]
---

# 纸面演练 1：从合规预检到挂载 GPU 的首次上手

> **状态**：纸面演练（未注册、未实测）。界面与菜单名称来自官方 docs（2026-12-19 抓取），可能变化。
> **依据**：F-003–F-006（短帖路径）、F-011–F-014（算力与会话）、F-045–F-049（存储）、F-055–F-058（限制）。

## 0. 前置：合规预检（不可跳过）

| 检查 | 判定 | 依据 |
|---|---|---|
| 我的账户/所在地是否在官方地域限制名单内？ | 名单含 China / Hong Kong / Macau 等 | F-057 |
| 我的用途是否是「在 marimo notebook 中交互式计算」？ | 挖矿、代理穿透、文件托管、非交互任务、SSH 远程控制、替代 UI 均属违规/可终止 | F-055、F-056 |
| 我是否接受 12h 会话与 90min 闲置关停？ | 不接受则不适合 | F-014 |
| 我是否接受「>1GB 文件不保存、工作区其余内容关停即清」？ | 不接受则必须改用远程存储 | F-046–F-048 |

> 任一不满足：停止，不要注册或迁移工作负载。

## 1. 注册与新建 notebook

1. 打开 `https://molab.marimo.io/notebooks`（Discover 页，F-007）；
2. 按短帖路径：在 `molab.marimo.io` 注册 → 新建 notebook（F-005）；
3. 可选：先打开 Discover 页的入门教程（Welcome / Markdown / Plotting / SQL / Interactive UI / Google Drive）熟悉 marimo 编辑器（F-008）。

**产物/预期**：一个可编辑的 marimo notebook（纯 `.py`，F-023）。

## 2. 确认算力与挂载 GPU

1. 查看 notebook specs：默认应为 **4 CPU + 32 GB RAM**（F-011）；
2. 点击 app header 的 **notebook specs** 按钮，查看 GPU 开关是否可用（F-013）；
3. 若可用：挂载 **NVIDIA RTX Pro 6000 Blackwell（96 GB VRAM）**（F-012）；
4. 若不可用：按 docs 口径（select users / verified academic / case-by-case）理解，不要尝试规避（F-018、F-055）。

**验证方式（纸面）**：在 notebook 中打印设备信息确认 GPU 可见（例如 `import torch; torch.cuda.get_device_name(0)`，需环境已装 torch；是否预装以实际环境为准，F-019）。

## 3. 写第一个单元格

1. 写一段最小代码（如打印版本、生成一个小图）；
2. 观察 marimo 的响应式行为：修改上游单元格，依赖单元格自动重跑或标记 stale（F-022）；
3. 试用交互 UI（slider/dropdown）或 SQL 单元格（F-008）。

## 4. 会话预算与产物落点

| 项 | 动作 | 依据 |
|---|---|---|
| 会话上限 | 记下开始时间；12 小时到点会被关闭 | F-014 |
| 闲置关停 | 不要长时间无交互；闲置 >90 分钟自动关 | F-014 |
| 代码 | `notebook.py` 及源文件自动持久化 | F-047 |
| 数据/小产物 | 通过文件浏览器上传（<1GB） | F-045、F-047 |
| 密钥 | 放 Secrets panel / `.env`（精确命名，不随 fork 复制） | F-049 |
| 大产物 | 写远程存储（HF repo / Google Drive / S3 兼容） | F-051–F-052 |

## 5. 导出与本地复现

- 下载 notebook 目录，或把 notebook URL 交给本地 `marimo edit`（F-062、F-029）；
- 本地运行会在你机器上执行任意 Python 代码——**只运行信任的 notebook**（F-029）。

## 6. 收尾清单

- [ ] 合规预检四项全部通过；
- [ ] 已确认 specs 面板的 GPU 可用性（可用/不可用/需申请）；
- [ ] 关键产物不在 scratch 目录，而在白名单或远程存储；
- [ ] 密钥只存在于 `.env`/Secrets panel；
- [ ] 没有把 notebook 用于非交互任务或替代 UI。
