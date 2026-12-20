---
okf_version: "0.2"
type: Concept
title: "存储、密钥与限制：持久化白名单、1GB 上限、滥用清单与地域限制"
description: "2026-08-26 起 molab 只持久化源码、文件浏览器上传（<1GB）、.env 与 mo.persistent_cache；>1GB 文件不保存；restrictions 页列滥用清单、可终止行为与地域限制（含 China/Hong Kong/Macau），封禁后 14 天内申诉"
tags: [molab, storage, secrets, restrictions, compliance, persistent-cache]
sources:
  - id: molab-storage-policy
    resource: https://marimo.io/pages/molab/storage
    title: Storage on molab
    last_modified: 2026-08-26
  - id: marimo-blog-seamless-storage
    resource: https://marimo.io/blog/seamless-storage-in-molab
    title: Seamless storage in molab
    author: marimo
    last_modified: 2026-08-26
  - id: molab-restrictions
    resource: https://molab.marimo.io/pages/molab/restrictions
    title: molab restrictions on use
    last_modified: 2026-12-04
  - id: marimo-docs-molab
    resource: https://docs.marimo.io/guides/molab/
    title: Run in the cloud with molab — marimo docs
    last_modified: 2026-12-19
---

# 存储、密钥与限制：持久化白名单、1GB 上限、滥用清单与地域限制

## 1. 存储政策（2026-08-26 起）

2026-08-26 起创建的新 notebook 只持久化「源码文件 + 通过文件浏览器上传/创建且小于 1GB 的文件」（F-045）；此前创建的 notebook 保留旧行为（F-050）。

### 1.1 会跨会话保留的内容（白名单）

| 内容 | 说明 | 事实编号 |
|---|---|---|
| 代码 | `notebook.py` 与任意深度的其他源文件（包布局可继续工作） | F-047 |
| 文件浏览器上传的文件 | 无论放在哪里；molab 记录精确路径并在下次会话带回 | F-047 |
| `.env` | 通过 sidebar 的 Secrets panel 写入并自动加载；**不随 fork 复制**；文件名必须精确为 `.env`（`secrets.env` 视为普通数据并随 fork 复制） | F-049 |
| `mo.persistent_cache` 缓存 | 受 molab 裁量限额（大小、持久时长等可能变化） | F-047、F-053 |

### 1.2 会被清除的内容

- 工作区里的其他内容一律视为 scratch，在 notebook 关闭时清除（F-048）；
- **大于 1 GB 的文件在 teardown 时不会保存**——仍可在会话中使用（典型如 HuggingFace 模型/数据集），但关闭后不保留（F-046）；
- 虚拟环境、PyTorch checkpoint、解压归档、模型缓存等都不在白名单内（F-048）。

> **为什么重要**：会话 12 小时到点或闲置 90 分钟关停后（F-014），只有白名单内容还在。训练产物如果只写在工作区目录，**关停即丢**。

## 2. 推荐的数据策略

### 2.1 小数据：文件浏览器上传

把数据拖进 marimo 文件浏览器，是最直接的「附加数据到 notebook」方式（F-047）。

### 2.2 昂贵计算：`mo.persistent_cache`

```python
@mo.persistent_cache
def embed_corpus(model_id: str, revision: str, texts: tuple[str, ...]):
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(model_id, revision=revision)
    return model.encode(list(texts))
```

- 按函数体与参数缓存计算结果；可缓存紧凑表示而非数百 MB 中间产物（F-053）；
- 缓存文件受限额约束，**不能当永久存储**（F-047）。

### 2.3 大数据/需跨 notebook 复用：远程存储

超出限额或需跨 notebook 共享数据时，连接自有远程存储（Google Drive、Hugging Face、S3 兼容）（F-051）：

- molab 默认带 **fsspec**；**gdrive-fsspec** 随镜像提供；HuggingFace 可直接用 `hf://datasets/...` 配合 polars 延迟扫描，只拉取查询涉及的行列（F-052）；
- 结果值得长期保留时，写到自己的仓库（如 HuggingFace repo）比留在 sandbox 更可靠：每个 checkpoint 都是一次可回退的提交（F-052）。

### 2.4 密钥：`.env` + Secrets panel

- 在 sidebar 的 Secrets panel 添加，marimo 写入 `.env` 并自动加载（F-049）；
- `.env` 不随 fork 复制——可分享 notebook 与数据而不泄露凭据（F-049）；
- 也可把 token 放 `.env` 再用 `python-dotenv` 读取（F-049 相关）。

## 3. `restrictions on use`（更新于 2026-12-04）

### 3.1 滥用行为（账号可被无通知封禁）

以下行为被列为 abuse（F-055）：

- 挖掘加密货币（mining cryptocurrency）；
- 连接远程代理或以其他方式把 molab 计算暴露给外部流量；
- 文件托管、媒体服务或其他与 molab 交互式计算无关的 web 服务；
- 运行拒绝服务攻击；
- 密码破解；
- 制作深度伪造（deepfakes）；
- 制作任何主观上有问题的媒体内容；
- 下载种子或 P2P 文件共享；
- 向第三方转售计算；
- 转售、代理或再暴露 molab 的 AI 端点；
- 规避滥用执法。

> 微信短帖的「别挖矿搞穿透」对应上表前两条（F-006、F-055），但完整清单远不止这两条。

### 3.2 可能导致 notebook 无警告终止的行为

- 远程控制（如 SSH）；
- 绕过 marimo 编辑器、改用替代用户界面（如 ComfyUI）；
- 把 notebook 用于非交互式作业（F-056）。

### 3.3 地域限制

官方页面明确：**来自某些国家和地区的账户不被允许**，名单包含 **China、Hong Kong、Macau**（以及 Afghanistan、Belarus、Burma (Myanmar)、Cambodia、Central African Republic、Congo (Democratic Republic)、Cuba、Haiti、Iran、Iraq、Lebanon、Libya、Nicaragua、North Korea、Russia、Somalia、Sudan、Syria、Ukraine（Crimea、Donetsk、Luhansk、Kherson、Zaporizhzhia 地区）、Venezuela、Zimbabwe）（F-057）。

- 违规账号可能被封禁，包括「从受限国家/地区创建账户」（F-057）；
- 被封禁后 **14 个日历日**内可提交申诉；逾期账号与关联数据永久删除（F-058）。

> **本束立场**：以上仅为官方规则的中文转述，不构成任何规避地域限制或封禁的建议。位于受限地区的读者请遵守平台规则，选择本地或其他合规算力。

## 4. FAQ 与定位边界

| 问题 | 官方回答 | 事实编号 |
|---|---|---|
| molab 免费吗？ | 官方 FAQ 称免费；2026-06-01 公告称 public preview 期间免费，前提是 usage reasonable | F-016、F-059 |
| 可以当通用计算沙箱吗？ | 不可以；molab 面向 marimo notebook 的创建与分享，用作 generic computational sandbox 可能导致账户终止 | F-059 |
| molab 与 WASM playground 的关系？ | WASM playground 经 Pyodide 在浏览器运行，计算与包支持有限；molab 用服务器提供完整 Python 能力 | F-060 |
| 包怎么装？ | 内置包管理器，import 时自动安装缺失包；可在 sidebar 指定版本 | F-061 |
| 怎么把 notebook 拿到本地？ | 下载按钮下载 notebook 目录，或把 notebook URL 传给 `marimo edit` | F-062 |

## 5. 合规自检清单

- [ ] 我所在地区不在官方地域限制名单内（名单以抓取时点为准，可能更新）；
- [ ] 我的用途属于「在 marimo notebook 中交互式计算」，不是挖矿、代理穿透、文件托管、非交互批处理、SSH 远程控制或替代 UI；
- [ ] 我没有转售/代理/再暴露 molab 的 AI 端点；
- [ ] 我把需要保留的产物写到文件浏览器上传、`mo.persistent_cache` 或远程存储；
- [ ] 我没有把 >1GB 的模型/数据集当作会持久化的资产；
- [ ] 我的密钥只放在 `.env`/Secrets panel，且 notebook 中无明文密钥。
