---
okf_version: "0.2"
type: Concept
title: "算力与 GPU：4C/32G 默认、RTX Pro 6000 Blackwell 与 12h/90min 会话预算"
description: "molab 默认每个 notebook 4 CPU + 32 GB RAM；可挂 NVIDIA RTX Pro 6000 Blackwell（96GB VRAM、125 TFLOPS，marimo 口径）；会话最长 12 小时、闲置 90 分钟自动关停；GPU 资格在 blog/docs/微信短帖三处口径不一"
tags: [molab, gpu, rtx-pro-6000, blackwell, compute, session]
sources:
  - id: marimo-blog-reintroducing-molab
    resource: https://marimo.io/blog/reintroducing-molab
    title: "molab, now with GPUs! (Reintroducing molab)"
    author: marimo
    last_modified: 2026-06-01
  - id: marimo-docs-molab
    resource: https://docs.marimo.io/guides/molab/
    title: Run in the cloud with molab — marimo docs
    last_modified: 2026-12-19
  - id: nvidia-rtx-pro-6000
    resource: https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/rtx-pro-6000/
    title: NVIDIA RTX PRO 6000 Blackwell Workstation Edition
---

# 算力与 GPU：4C/32G 默认、RTX Pro 6000 Blackwell 与 12h/90min 会话预算

## 1. 默认算力

| 项 | 值 | 来源 |
|---|---|---|
| CPU | 4 CPUs | F-011（2026-06-01 公告、Colab 对照页一致） |
| 内存 | 32 GB RAM | F-011 |
| 启动速度 | 容器预装 AI/ML/计算科学常用包，会话几秒启动 | F-019、F-021 |
| 运行底座 | CoreWeave Cloud sandboxes | F-015 |

> **口径提示**：默认配置是「4C/32G」，不是无限算力；GPU 是**可选挂载项**，不是在默认配置之上自动赠送（F-011、F-013）。

## 2. GPU：RTX Pro 6000 Blackwell

### 2.1 marimo 公告口径

| 项 | 值 | 事实编号 |
|---|---|---|
| 型号 | NVIDIA RTX Pro 6000 Blackwell | F-012 |
| 显存 | 96 GB VRAM | F-012 |
| 算力 | 125 TFLOPS | F-012 |
| 挂载方式 | 点击 app header 的 notebook specs 按钮切换 | F-013 |
| 典型用途 | 开源模型微调（如 Unsloth 官方 molab notebooks）、世界模型/物理科学计算 | F-004、F-012 |

### 2.2 NVIDIA 官方规格交叉核对

| 项 | NVIDIA 产品页值 | 事实编号 |
|---|---|---|
| 架构 | NVIDIA Blackwell | F-020 |
| 显存配置 | 96 GB GDDR7 with ECC | F-020 |
| 显存带宽 | 1792 GB/sec | F-020 |
| 最大功耗 | 600 W | F-020 |

> **核验说明**：96 GB 显存与 Blackwell 架构在两处一致；**「125 TFLOPS」只出现在 marimo 公告口径中**，NVIDIA 产品页未直接给出该数字（可能对应特定精度），本束不将其升级为 NVIDIA 官方规格（F-012、F-020）。

## 3. 会话预算：12 小时与 90 分钟

| 限制 | 值 | 事实编号 |
|---|---|---|
| 最长运行 | 12 小时（到点 molab 关闭 notebook） | F-014 |
| 闲置关停 | 闲置超过 90 分钟自动关停 | F-014 |
| 微信短帖提醒 | 「单次 12 小时，闲置 90 分钟自动关，存好 checkpoint」 | F-006 |

**这意味着什么**：

- 训练/长计算要按 **12 小时**切段，并周期性把 checkpoint 写到**会被持久化的位置**（文件浏览器上传、`mo.persistent_cache` 或远程存储，见 [05-storage-secrets-and-limits.md](05-storage-secrets-and-limits.md)）；
- 浏览器关掉不等于「暂停计费/暂停计时」——闲置 90 分钟即关停，回来要重开会话（F-014）；
- 不要把「会话还活着」当作「产物已保存」：会话关闭时工作区里不在白名单的内容会被清除（F-047、F-048）。

## 4. GPU 资格：三处口径并不一致

| 来源 | 时点 | 表述 | 事实编号 |
|---|---|---|---|
| marimo 公告《Reintroducing molab》 | 2026-06-01 | 「You can now attach an NVIDIA RTX Pro 6000 Blackwell GPU ... to any notebook」「We're providing molab — GPUs and all — for free, as long as usage is reasonable」 | F-016、F-017 |
| marimo 官方 docs（抓取于 2026-12-19） | 2026-12-19 | 「Select users can attach a GPU to their notebooks ... We grant GPUs to verified academic users, and to others on a case-by-case basis」 | F-018 |
| 微信公众号短帖 | 2026-12-16 | 「molab 直接给 RTX Pro 6000」「点 specs 挂上 GPU」 | F-003、F-005 |

**本束裁决**（derived，F-063）：三处表述并不等价。较早的公告强调「any notebook + 免费」，较新的 docs 强调「select users + 学术验证/逐案审批」，短帖只描述了「有 GPU 可挂」的结果。**可执行结论**：

1. 以你登录后 notebook specs 面板是否出现 GPU 开关为准；
2. 若面板不可用，按 docs 口径（学术用户验证或逐案申请）理解，不要把公告里的「any notebook」当作承诺；
3. 不要为了「拿到 GPU」而虚构身份或绕过地区限制——这属于规则页的违规/封禁范围（F-055–F-058）。

## 5. 快速自检

- [ ] 我是否已读过 `restrictions on use`（尤其地域限制与滥用清单）？
- [ ] 我的任务是否能切成 ≤12 小时、且能在 90 分钟内有交互的段？
- [ ] 我的 checkpoint/产物是否写到了持久化白名单或远程存储？
- [ ] 我是否确认了当前账号在 specs 面板能看到 GPU 开关？
