---
okf_version: "0.2"
type: Example
title: "桌面端 30 分钟上手：加文件夹 → 快速搜索 → 引用问答"
description: "从下载安装到三层能力逐个验证的桌面端流程：建库、快速搜索、配置决策模型、深入检索、引用回原文，附每步验收与常见故障"
tags: [sag-wiki, desktop, quickstart, install, citation]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T17:01:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/ehM-VehwK1fD4XaCRaTakw
  - id: official-readme
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/README-CN.md
  - id: release
    url: https://github.com/Zleap-AI/SAG-Wiki/releases/latest
  - id: folders-doc
    url: https://github.com/Zleap-AI/SAG-Wiki/blob/main/docs-site/content/docs/folders.mdx
---

# 示例 00：桌面端 30 分钟上手

> 命令与界面路径以官方 README / 文档站为准（F-032~F-041）。**本示例未在作者机器上逐条实跑**，界面文案可能随版本微调，以你安装的 v0.4.6+ 为准。

## 前置条件

1. macOS（Apple Silicon 或 Intel）或 Windows x64 一台。
2. 一个你想检索的本地文件夹，**先确认里面没有不该外发的敏感文件**——深入检索会把片段发给模型服务。
3. 可选：决策模型 API Key（只在做深入检索/问答时需要）。

## 第一步：安装并建库

1. 打开 https://github.com/Zleap-AI/SAG-Wiki/releases/latest ，下载对应安装包：

```text
macOS:   SAG-Wiki-<version>-macOS-arm64.dmg   （Intel 选 x86_64）
Windows: SAG-Wiki-<version>-Windows-x64-setup.exe
```

2. macOS 拖入 Applications；Windows 双击安装。默认不需要管理员权限。
3. 打开应用，左侧切到「文件夹」，点「文件夹管理」旁的 **+**，选择资料目录。

**验收**：侧栏底部显示索引进度；文件列表出现文件即说明扫描开始。首次建库会自动创建 `Documents/sag-wiki/clippings` 并把 `Documents/sag-wiki` 加入管理（F-037）——这是给网页剪藏用的，不影响你自己的目录。

**注意**：原文件不会被复制或移动（F-056）。大目录首次索引需要时间，已建好的文件可以边建边搜。

## 第二步：先用快速搜索确认索引

在搜索框输入一个你确定存在的关键词（人名、函数名、专有名词）。

**验收**：结果里能看到文件路径与高亮片段。这一步不需要任何 API Key，也不调用模型（F-038）。

如果搜不到：

1. 看文件列表里该文件的状态是「可搜索」「增强等待中」还是「增强失败」。
2. 纯扫描 PDF 必须等 OCR 完成才可搜；增强失败时已提取的文字仍可搜。
3. 检查是不是被 `.gitignore` / `.sagignore` 排除了（F-052）。

## 第三步：配置决策模型，启用深入检索

进入 **设置 → 模型设置**：

| 字段 | 填法 |
|------|------|
| 决策模型 | 默认 Jev 服务（地址与模型名可保留默认值） |
| 鉴权 | 默认 Bearer + API Key；本地自建服务选「无需鉴权」 |
| 自定义地址 | 如 `http://127.0.0.1:8000/v1`，也接受完整 `/systemone`、`/decisions` 接口 |

密钥在输入框内隐藏显示，不要截图或粘贴到聊天里（F-034）。

**验收**：用一句需要跨文件推理的问题做深入检索，例如「收购了 B 公司的企业，其 CTO 后来去了哪个项目？」——应能命中多份文档的关联段落（F-020、F-021）。

**常见错误**：决策模型和回答模型填了同一供应商就复用地址。两者接口不同，不能互换（F-039）。

## 第四步：配置回答模型，做引用问答

同一设置页配置回答模型与 API Key，然后切到「问答」：

1. 直接提问；输入 `@` 可把范围限定到某个文件或目录。
2. 回答下方出现引用条目。
3. 点击引用 → 打开原文并高亮证据段落（F-041）。

**验收**：随便点两条引用，确认高亮段落确实支撑了那句话。这就是「可追溯」的实际含义（F-029）。

## 第五步（可选）：减少图片干扰

大量附图但只想检索文字的 DOCX/PPTX：**设置 → 文件设置** 打开「Office 仅提取文字」（默认关闭）。开启后跳过图片和内嵌对象，图片里的文字不会识别（F-057）。

## 验收清单

- [ ] 文件夹已加入，索引状态为就绪
- [ ] 快速搜索能命中已知关键词，且未配置任何 Key
- [ ] 深入检索能跨文件找到第二跳证据
- [ ] 问答回答带引用，点击可回原文高亮
- [ ] 关闭应用后重新打开，索引与配置仍在（共用 `sag.sqlite`，F-036）

## 故障对照

| 现象 | 处理 |
|------|------|
| 扫描 PDF 搜不到 | 等 OCR/表格增强完成；或安装 Docling 组件 |
| 目录加了但没文件 | 看忽略规则、文件类型设置；用 CLI `sag list` / `sag check` 交叉验证 |
| 深入检索报鉴权失败 | 检查决策模型 Key 与鉴权方式；自建服务选「无需鉴权」 |
| 提示数据库来自更新版本 | 保留数据目录，升级到兼容版本，**不要删索引**（F-057） |
| 问答答非所问 | 先用快速搜索确认证据在库里，再怀疑回答模型；召回≠正确（F-049） |
