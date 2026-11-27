---
okf_version: "0.2"
type: log
title: "生成日志"
description: "MAGI-2 bundle 的生成、核验与门禁记录"
---

# 生成日志

## 2026-11-27（新增）

- **触发**：用户 `/七概念` + 博文 URL + 「生成 okf wiki 教程」，场景判定为「知识沉淀」（R→I→E→V→C）。
- **敏感度预检**：`mp.weixin.qq.com/s/JkZM9s6tC_Wz5MKeYcccxw` 无 `share?code=`/`token=` 访问控制参数 → 公开内容，标准工作流。
- **R 阶段**：微信反爬预判后直接用 browser 提取 `#js_content`（5375 字），核对标题/账号/发布时间；拉取官方博文、Preview 博文、研究页、官网、LibTV 官网与 GitHub 组织页。登记 F-001~F-045（page_fact / author_claim / verified / media_report 四类）。
- **P0 核验**：18 项 —— ✓ verified 7、◐ 口径限定 4、○ media 1、△ single-source 6。无核心声明核验失败，故 `status: stable`。
- **I 阶段**：操作可复现性两问均否 → 不设 `examples/`；三层知识地图 + 3 条四元组洞察写入 `references/knowledge-map.md`。
- **E 阶段**：信源先行——`references/article-source.md` → `verification.md` → `knowledge-map.md` → `concepts/00~05` → 各级 `index.md` → 本文件。
- **V 阶段**：四视角审查 + 机械门禁等效验证（见下）。
- **产物路径**：`projects/awesome-okf-xs/doc/bundles/jishu/ai/models/magi-2/`。

### 束归属说明

归属 `jishu/ai/models/`（模型能力与多模态组），与 odyssey3、mainecoon、audiox-turbo、minit2i 同组；单篇博文不新建分组。互链 `libtv-shortdrama`（分发平台）、`odyssey3`（同期视频/世界模型）。

### 勘误与口径处理

1. **发布时间双口径**：官方博文 2026-11-24（PT）= 北京 11-25 凌晨，与博文「今天凌晨」一致，不判错。
2. **「独家上线 LibTV」加地域限定**：官网同时列国际入口 VidMuse（Official Partner）。
3. **「远低于 Seedance 2.5 Flash」与 LibTV 首页「SD2.5 单秒最低 0.16 元」冲突**：判定为刊例价 vs 活动价口径混用，降级 single-source，正文不采信。
4. **「尺寸最大的视频模型」降级为作者判断**：480B 为官方规格，「最大」无公开排名支撑。
5. **「GAGA-1」待核**：官方研究页无同名条目，仅有 daVinci-MAGIHuman 技术报告，保留并标注。

### V 阶段审查记录

四视角对抗审查（魔鬼代言人 / 新人 / 老板 / 未来）已执行，采纳 4 项修正：

1. **魔鬼代言人 → 价格口径**：初稿直接引用「便宜 90%」，改为「刊例价对刊例价」并新增四种价格口径表与「可用秒成本」算法。
2. **新人视角 → 20 素材误读**：新增「20 个不是 20 张图」的配额表，明确 10 图 / 5 视频 / 5 音频。
3. **老板视角 → 选型可执行性**：新增「接入五问清单」与成本估算示例。
4. **未来视角 → 开源表述**：全篇区分「已开源（MAGI-1/Preview）」与「计划开源（MAGI-2）」，禁止写成既成事实。

### 门禁状态

- **`invoke gates.*` 未执行**：本环境缺少 `invocations` doc 依赖，按 Skill §7 走**手动等效验证**，不声称「gates 通过」。
- **手动等效验证结果**：
  - UTF-8 严格解码（`UTF8Encoding($false,$false)`）全部新增 .md 通过，无 BOM、无替换字符。
  - 双份 F 编号：spec `facts.md` 与 `references/article-source.md` 均为 45 行，编号集合 F-001~F-045 完全一致且连续。
  - toctree：bundle 根 / concepts / references 三级均含 `{toctree}`，条目逐一 Test-Path 通过；models 组索引表格行 = toctree 条目 = 实际束数 = 13。
  - 相对链接：全部 Markdown 相对链接 Test-Path 通过；绝对路径式链接零出现。
  - 官方脚本 `check-links.py` / `repo-check.py mermaid` 未作为门禁证据：两者会过滤 git 未跟踪文件，本次产出尚未提交且位于子模块内，扫描结果为 0 文件（假通过），故改用手工正则 + YAML/Mermaid 结构校验。
  - 计数同步：models 13 / ai 316 / jishu 560 / total 758。
  - 敏感路径：家目录绝对路径与含盘符的本机路径零出现（仅使用相对路径与远程 URL）。

## 待办

- [ ] MAGI-2 权重仓库上线后复核「开源」状态，更新 F-027 与 05 篇。
- [ ] `platform.sand.ai` 定价页可访问后补官方 API 计费口径。
- [ ] AA 榜单可抓取后复核「图生视频登顶」媒体报道。
- [ ] 子模块与主仓原子提交（本次未执行，待用户确认）。
