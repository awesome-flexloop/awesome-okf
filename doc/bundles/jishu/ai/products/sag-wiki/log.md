# 变更日志

## 2026-11-27 · v1.0.0 初始版本

**信源**：微信公众号「机器学习AI算法工程」2026-11-26《再见RAG，AI知识库还得是SAG2，轻量易用，极速索引，精准检索》+ arXiv 2610.22588（v2）+ GitHub `Zleap-AI/SAG-Wiki` + npm registry + release v0.4.6 资产。

**流程**：七概念 R→I→E→V→C（knowledge 场景）编排，走 `blog-article-to-okf-wiki` 七阶段工作流。

- **R**：59 条事实登记（F-001~F-059），20 项 P0 核验。信源距离判定为「第三方工具箱性评述 + 厂商产品介绍」。
- **I**：骨架判定两问皆「是」（有 Node 18+ 安装、`sag` 命令序列、可验收的搜索/问答流程），设 `examples/` 三篇；归属判定落在 `jishu/ai/products/`（既有 43 个产品型束，语义匹配「AI 产品与终端工具」）。
- **E**：信源先行——先写 `references/`，再写 `concepts/`、`examples/`，根 `index.md` 最后写。
- **V**：四视角审查 + 机械门禁（见下）。
- **C**：显式文件清单提交，不 push。

**核验结果**：20 项 P0 → 15 ✅ / 1 ⚠️ / 4 ❌。

**勘误**（正文已按正确值呈现）：

1. E-1 MuSiQue R@5 旧值 80.04% → 80.36%（论文 Table 1）
2. E-2 EnterpriseRAG 文档 R@10 81.10% → 81.12%
3. E-3 EnterpriseRAG 建库 8 分 32 秒 → 652.8 秒（10 分 52.8 秒，24 核 Linux）
4. E-4 `sag api mcp config` → 官方无此命令；MCP 为应用内六工具，不开放 HTTP
5. E-5 「51 万份」/「511,962」→ 论文 511,959（口径）
6. E-6 「高 15.55 个百分点」为 R@5 口径（R@10 为 12.86）
7. E-7 BM25 基线 54.41/71.50/86.90 → 论文 54.50/71.58/86.95

**V 阶段机械门禁（依赖不可用，执行手动等效清单）**：

- [x] UTF-8 严格 roundtrip：新增 14 个 .md 文件以 `UTF8Encoding($false,$true)` 严格解码通过
- [x] 双份 F 编号一致：`facts.md` 与 `article-source.md` 正则提取集合相等（F-001~F-059 连续）
- [x] 三级 toctree 完整：根/子目录 index 均含 toctree，条目逐一 Test-Path 通过
- [x] 相对链接全可达：Markdown 相对链接逐一校验；无 file 协议绝对路径
- [x] 三级计数同步：`products/index.md` 43→44、`jishu/ai/index.md` 316→317、`bundles/index.md` 758→759 / 560→561 / 316→317（开工时已有并发新增 `magi-2` 束，基线已含其递增，本次仅 +1）
- [x] 敏感信息零残留：无家目录绝对路径、无 API Key 值
- [x] frontmatter 完整：okf_version/type/title/description/tags/generated/verified/status/stale_after/sources 齐备，sources 含博文 + 论文 + 仓库 + 发布页
- [x] 勘误落实：verification.md 中 ❌ 项在正文均呈现正确值

> `invoke gates.*` 未执行：本环境未安装 `.[doc]` extra 依赖，按 Skill §7 走手动等效验证并在本日志注明，**不声称 gates 通过**。

**已知缺口**：

- 三个示例的命令来自官方文档，未实机逐条运行。
- 「前 OpenAI 研究员」仅博文单源，正文降级为「TypeSafe AI 的 Diogo Almeida（博文称其曾任 OpenAI 研究员）」。
- 25.87 MiB 数据库体积仅博文单源，论文未列。
