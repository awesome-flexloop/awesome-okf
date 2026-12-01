---
type: reference
title: "S1～S8 信源清单与抓取记录"
description: "八条信源的分层定义、实际可达状态、抓取路径与限制；含公众号正文不可得与 arXiv HTML 不可用的完整记录"
tags: [source-manifest, provenance, fetch-log, evidence-limit, source-layering]
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:35:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-01T12:00:00+08:00"
status: stable
stale_after: 2027-06-01
---

# S1～S8 信源清单与抓取记录

> **分层原则**：一手只认论文 PDF 全文、官方摘要页与页面元信息；媒体/第三方解读一律二手；由线索推得的结论标「推断」并 `flagged`。本束**不把任何二手内容称为「公众号原文」**（E-3）。

| 编号 | 信源 | 层级 | 实际可达状态 | 本束用途 |
|------|------|------|--------------|----------|
| **S1** | 微信公众号「亲爱的数据」《字节跳动：重新思考Loop Transformer底层》（2026-11-28）<br>`https://mp.weixin.qq.com/s/k4Zvm4SqqL4gvK65w-PT3Q` | 一手（元信息）/ 抓取记录 | ⚠️ **正文不可得**：返回扫码拦截页 | 仅标题、账号、日期、URL、导语四句（F-001～F-008） |
| **S2** | *Mixture-of-Loops Transformer*, arXiv:2611.34923v1 **PDF 全文**（2026-11-25） | **一手** | ✅ 本地下载 1,130,425 字节并全文提取为 135,482 字符 Markdown | 机制、公式、Table 1/9、Fig. 2、§5、§6 及全部数字核验 |
| **S3** | arXiv:2611.34923v1 官方摘要页（检索结果中的完整 abstract 与提交元数据） | **一手** | ✅ 摘要、作者、提交时间、分类、DOI 可取 | 论文身份与摘要口径（F-009～F-014） |
| **S4** | 科技区角 / 机智流《字节 Mixture-of-Loops Transformer：让循环 Transformer 推理持平标准模型且词元效率达 1.7×》（2026-11-26）<br>`https://www.x-techcon.com/article/212815.html` | 二手 | ✅ 全文可取 | 中文机制叙述、图注、算力账、GLM-5.4 对照（F-017、F-023、F-041、F-047、F-048） |
| **S5** | AGI Hunt《MoLT: Passing KV Instead of Residuals Cuts Looped Transformer Decoding to Non-Looped Latency》<br>`https://agihunt.info/en/papers/2611.34923` | 二手（批判性） | ✅ 检索结果含要点与局限清单 | 消融数字、局限 L-6～L-10、E-1 的 CE 口径（F-050～F-054） |
| **S6** | 智柴论坛《[论文] Mixture-of-Loops Transformer》 | 二手 | ✅ 检索结果含中文摘要 | 摘要口径交叉核对；未作为独立事实来源 |
| **S7** | Papers.Data.Code 「Mixture-of-Loops Transformer」条目 | 二手 | ✅ 检索结果含要点 | 关键结果交叉核对；未作为独立事实来源 |
| **S8** | `https://github.com/hustvl/MoLT`（论文所列代码地址） | 未核验 | ⚠️ **仅登记 URL，未抓取** | 溯源登记；不宣称已开源可复现（U-1） |

## 抓取路径与限制（完整记录）

| 步骤 | 动作 | 结果 |
|------|------|------|
| 1 | 网页抓取工具读取公众号 URL | 仅返回标题与导语四句，正文截断 |
| 2 | 普通浏览器 UA 抓取该 URL 的 HTML（2,933,466 字节） | 页面可见文本仅 129 字，为「微信扫一扫可打开此内容，使用完整服务」拦截页；`js_content` 只出现在脚本中，无 `rich_media_content` |
| 3 | 换微信客户端 UA 重抓（2,924,333 字节） | 同上，仍为拦截页 |
| 4 | 解析 HTML 内 `cgiDataNew.content_noencode` | 字段存在，但内容等于导语摘要，不是正文 |
| 5 | 抓取 `https://arxiv.org/html/2611.34923v1` | 返回 "No HTML for '2611.34923v1'" |
| 6 | 抓取 `https://arxiv.org/pdf/2611.34923v1` | ✅ PDF 有效，本地全文提取成功 |
| 7 | 用论文 PDF 全文机械核对关键数字 | `1.7×`、`0.75`、`2.1`、`996.6`、`232.8`、`1.50%`、`2.01×`、`1.99×`、`219.2`、`110.1`、`58.4`、`43.6`、`0.42%`、`3.15M`、`66.3`、`78.3`、`1.28`、`1.51`、`7,168`、`73.8`、`1,974`、`1,467.5` 等均在正文中命中 |
| 8 | 按同仓其他会话记录的成功路径重抓（Chrome UA + `Accept-Language: zh-CN` + `Referer: https://mp.weixin.qq.com/`） | 仍为扫码拦截页（2,924,384 字节），无 `js_content` 标签 |
| 9 | 再加完整 `Accept`、`sec-ch-ua` 与原始 `from=industrynews&color_scheme=light` 参数 | 仍为扫码拦截页（2,924,531 字节）；确认**该链接本身处于风控状态**，非请求头缺失 |

> **口径说明**：步骤 1～4 及补做的 8～9 共同确认，S1 正文不可得是本链接的**风控状态**而非抓取方法问题；该缺口已升格为束首页第一条边界声明与 [06 篇](../concepts/06-limits-and-boundary.md) 的 U-3。arXiv 摘要页的网页直取被本次环境的安全策略拒绝，改由检索结果与 PDF 全文替代，**未反复重试**。步骤 8～9 是针对同仓成功路径的一次验证性复核，非无限重试。

## 同源判定（推断，flagged）

S4 的摘要与 S1 导语**逐字一致**，且 S4 发布日期（2026-11-26）早于 S1（2026-11-28），据此**推断两者同源或转载关系**（F-056）。由于 S1 正文不可得，无法逐段比对全篇，本判定**不是已证实事实**；本束因此把 S4 的技术内容全部按二手登记，不使用「原文全文」表述。

## 信源距离与冲突处置

- **S2 / S3** 为同一论文的一手两面，冲突时以 PDF 全文为准；
- **S4 / S6 / S7** 为中文转述，用于补齐图注与叙述，数字须回到 S2 核对；
- **S5** 提供批判性局限，与 S2 §5 一致部分标「一手 + 二手」，仅 S5 出现的标「二手登记」；
- **S1** 只承担入口与元信息，不承担任何技术结论。

四条口径差异裁决（E-1～E-4）与五类未核验项（U-1～U-5）见 [06 篇](../concepts/06-limits-and-boundary.md)；P0 核验与对抗审查见 [verification.md](verification.md)。
