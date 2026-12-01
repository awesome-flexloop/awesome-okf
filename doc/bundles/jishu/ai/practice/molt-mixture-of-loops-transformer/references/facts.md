---
type: reference
title: "F-001～F-056 事实清单（MoLT 教程）"
description: "六组共 56 条客观事实登记，逐条标注信源编号与证据层级；R 阶段产出，经 G1 门（无因果词、连续编号、可追溯、口径一致）检查"
tags: [facts, molt, source-traceability, g1, r-phase, okf-wiki]
generated:
  by: workbuddy/seven-concepts-cmd
  at: "2026-12-01T11:30:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-01T12:00:00+08:00"
status: stable
stale_after: 2027-06-01
sources:
  - id: arxiv-2611-34923
    resource: https://arxiv.org/abs/2611.34923v1
    title: "Mixture-of-Loops Transformer（一手论文）"
---

# F-001～F-056 事实清单

> **采集时间**：2026-12-01　**采集方式**：S1 页面 HTML 两次抓取（普通 UA / 微信 UA）；S2 arXiv PDF 下载后本地全文提取；S3 官方摘要页检索结果；S4～S7 网页检索与交叉比对；S8 仅登记 URL。
> **层级约定**：`一手` = 论文 PDF 全文 / 官方摘要页 / 页面元信息；`二手` = 媒体或第三方解读；`推断` = 由可核验线索推得、未直接证实；`抓取记录` = 本次抓取行为与其返回的客观状态。
> **G1 自检**：56 条连续编号 F-001～F-056；全部为可验证的客观陈述，无因果推断词、无主观评价；每条挂信源编号；关键数字、URL、版本、日期完整。信源定义见 [source-manifest.md](source-manifest.md)，核验与对抗审查见 [verification.md](verification.md)。
> **口径一致性**：束首页、concepts 索引、本页、verification.md、log.md 五处均声明 **56 条**（F-001～F-056）。

---

## A. 入口文章与信源状态（F-001～F-008）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-001 | 公众号文章标题为《字节跳动：重新思考Loop Transformer底层》，页面标注发布时间 2026-11-28、发布地浙江 | S1 | 一手（页面元信息） |
| F-002 | 页面 `cgiDataNew` 中 `nick_name` 为「亲爱的数据」，`user_name` 为 `gh_21ef81fb8e58` | S1 | 一手 |
| F-003 | 文章 URL 为 `https://mp.weixin.qq.com/s/k4Zvm4SqqL4gvK65w-PT3Q`，请求带 `from=industrynews` 与 `color_scheme=light` 参数 | S1 | 一手 |
| F-004 | 导语写明「前面我们讨论 Looped Transformer，主要关注的是哪些层应该循环、应该循环多少次，以及如何降低循环带来的计算开销」 | S1 | 一手 |
| F-005 | 导语提出「两个 Loop 之间，究竟应该传递什么信息」 | S1 | 一手 |
| F-006 | 导语写明「传统循环 Transformer 传递的是 Hidden State（隐藏状态），MoLT 则尝试把 Attention 中的 KV 作为跨循环传递的记忆」 | S1 | 一手 |
| F-007 | 导语写明该改动「可能改变循环模型的计算依赖关系，进而改变训练和推理的执行方式」 | S1 | 一手 |
| F-008 | 以普通浏览器 UA 与微信客户端 UA 两次抓取该 URL，服务端均返回「微信扫一扫可打开此内容」拦截页；HTML 内 `content_noencode` 字段仅含 F-004～F-007 的导语文本，不含正文 | S1 | 抓取记录 |

## B. 论文身份（F-009～F-016）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-009 | 论文标题 *Mixture-of-Loops Transformer*，编号 arXiv:2611.34923v1 | S2、S3 | 一手 |
| F-010 | 提交历史记录 `[v1] Wed, 25 Nov 2026 18:58:53 UTC (553 KB)` | S3 | 一手 |
| F-011 | 作者共 6 人：Lianghui Zhu、Shijie Wang、Xinggang Wang、Jinze Bai、Bo Wang、Xiang Bai | S2 | 一手 |
| F-012 | Shijie Wang 标注 `†Project Lead`；通讯邮箱 `xgwang@hust.edu.cn` | S2 | 一手 |
| F-013 | 署名单位为华中科技大学（Huazhong University of Science & Technology）、字节跳动 Seed（ByteDance Seed）、多伦多大学（University of Toronto） | S2 | 一手 |
| F-014 | 学科分类 `cs.LG`、`cs.CL`；DOI `10.48550/arXiv.2611.34923` | S3 | 一手 |
| F-015 | 论文首页与摘要列出代码地址 `https://github.com/hustvl/MoLT` | S2 | 一手 |
| F-016 | 结论段写明 "We will release the full implementation of MoLT" | S2 | 一手 |

## C. 问题、背景与谱系（F-017～F-023）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-017 | 标准 Transformer 一次前向中每层执行一次；循环 Transformer 让同一组共享权重的层反复多轮 | S4、S2 §1 | 二手 + 一手 |
| F-018 | 传统反馈接口为 loop residual：把上一轮输出直接传入下一轮残差流 | S2 §1 | 一手 |
| F-019 | 论文 §1 列出两堵墙：多轮结果反复压进同一残差流造成信息稀释；当前词元依赖自己上一轮输出，推理须顺序跑完 N 轮且 KV 缓存膨胀 N 倍 | S2 §1 | 一手 |
| F-020 | 论文 §2 列出跨深度权重共享的早期工作 Universal Transformer、ALBERT | S2 §2 | 一手 |
| F-021 | 论文 §2 列出 DenseFormer、MoDA、Attention Residuals（缓解信息稀释）与 YOCO、Universal YOCO、DeepSeek CED、LPT、PLT（压缩 KV / 降延迟） | S2 §2 | 一手 |
| F-022 | Table 1 以「循环输入 / 序列 KV / 同位置 depth KV / 解码器 / 每词元解码遍历数」五列对比 MoDA、Feedback Transformer、LCKV、Recurrent Transformer、LPT、PLT、Universal YOCO、DeepSeek CED 与 MoLT 三形态 | S2 Table 1 | 一手 |
| F-023 | 中文解读以智谱 GLM-5.4（2026-11-22）作同期对照，列 750B、28 层两轮循环、门控渐进更新、KV cache 全局共享加滑窗、稀疏注意力索引复用 | S4 | 二手（厂商口径） |

## D. 方法：算子、三形态、训练与解码（F-024～F-036）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-024 | MoLA 让每层查询在**同一个 softmax** 内联合读 sequence KV 与 depth KV，由注意力分数决定各来源权重，无独立跨循环门控 | S2 §3.2 | 一手 |
| F-025 | 论文 §3.2 对 Query / Key 逐头做 affine RMS QK normalization 并配 RoPE；已写入的 depth key 保留写者的归一化与旋转，读取时不再处理 | S2 §3.2 | 一手 |
| F-026 | MoLT-R 保留跨循环残差流；depth KV 含当前循环更早层与上一轮所有层在**同位置 t** 的局部 KV；不增加参数 | S2 §3.1 | 一手 |
| F-027 | MoLT-R 在 Table 1 中的每词元解码遍历数为 `N`，持久序列 KV 缓存为 N 份 | S2 Table 1、S4 | 一手 + 二手 |
| F-028 | MoLT-KV 每轮循环从原始词元嵌入重新开始（embedding restart），不承接上一轮残差 | S2 §3.1 | 一手 |
| F-029 | MoLT-KV 的跨循环 memory KV 严格限于更早位置 `j < t`；当前位置由当前循环局部 KV（含本层自身 KV）补齐 | S2 §3.1 | 一手 |
| F-030 | 论文 §1 写明 embedding restart 与严格前缀掩码共同消除 same-position cross-loop dependence | S2 §1 | 一手 |
| F-031 | Loop Forcing：每一轮挂 next-token 预测损失，反馈轮从前序轮严格前缀 memory KV 并行前向，把 T 步串行递推压缩为 N 次并行遍历 | S2 §3.4 | 一手 |
| F-032 | 多轮目标写作 `L = Σ_{r=1..N} α_r L_r`，`α_r = w_r / Σ_k w_k`；U-MoLT 每个被监督轮次均运行解码器与预测头 | S2 §3.4 | 一手 |
| F-033 | MoL 单遍解码：生成新词元时跳过前序轮、只单遍穿过共享堆叠，读缓存前缀 memory KV 并追加新记忆，把有效深度延伸到训练循环轮数之外 | S2 §1、§3.5 | 一手 |
| F-034 | MoL-Hybrid 解码：预填充用 1 轮或 2 轮并行前向（记为 MoL-Hybrid-1 / -2）建前缀记忆，生成阶段切回单遍 MoL | S2 §3.5 | 一手 |
| F-035 | U-MoLT 把 L 层拆为 `L_E` 层循环 MoLT 编码器（建记忆）与 `L_D` 层因果、纯交叉注意力 MoLT 解码器（读预测），解码器处于编码器循环之外 | S2 §3.3 | 一手 |
| F-036 | U-MoLT 解码器每层以独立 per-layer KV 投影从归一化编码器输出 `z^r` 读取信息；推理可跳过中间循环与非末尾位置的解码器计算而不改变下一词元预测 | S2 §3.3 | 一手 |

## E. 实验与数字（F-037～F-048）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-037 | 400B token 从头预训练沿用 OLMo3 管线，覆盖 700M 稠密、1.5B 稠密、3B MoE（激活 660M），统一 4,096 上下文 | S4、S2 §4 | 二手 + 一手 |
| F-038 | 3B MoE 上 10 域平均困惑度 13.99 → 13.24（-0.75），10 任务平均准确率 60.1% → 62.2%（+2.1 个百分点），10 域与 10 任务全部占优 | S4、S2 Fig.2 | 二手 + 一手 |
| F-039 | 700M 上 10 任务平均准确率：MoLT-R 59.2%、U-MoLT 59.1%、OLMo3 56.6%；论文 §5 记 MoLT-R / U-MoLT 分别提升 2.6 / 2.5 个百分点 | S4、S2 §5 | 二手 + 一手 |
| F-040 | 700M / 400B 配对实验中，U-MoLT 仅增 1.50% 参数，在 232.8B 词元处追平 OLMo3 跑满 400B 的验证 CE 终点，对应 1.7× 验证 CE 词元效率 | S4、S2 §1 | 二手 + 一手 |
| F-041 | 同一配对实验总训练 FLOPs 为基线 2.01×、墙钟时长 1.99×（219.2 小时 vs 110.1 小时）、峰值活跃显存高 34%（58.4 vs 43.6 GiB） | S4 | 二手 |
| F-042 | S 规模（约 113M、3B 词元）做 32 组组件消融；去掉同位置局部 KV 后纯严格前缀反馈的表现不如单轮基线 | S4、S2 §4.2 | 二手 + 一手 |
| F-043 | U-MoLT 消融中解码器独立重投影（`re-proj.`）在所有匹配组一致优于共享投影与自注意力；论文 §5 记 self 相对 re-proj. 抬高 CE 0.014–0.021，shared 差 0.009–0.018 | S2 §5、S4 | 一手 + 二手 |
| F-044 | Qwen3.5-0.8B-Base 共 24 层（18 层 Gated DeltaNet + 6 层全注意力），改造为 12 层编码器 + 12 层解码器，新增 3.15M 参数（0.42%，752.39M → 755.54M） | S2 §4、S4 | 一手 + 二手 |
| F-045 | 100B token 续训后 U-MoLT-CT1 / CT2 在全部 11 域 CE 低于原架构 Qwen3.5-CT；CT1 在 66.3–78.3B 词元区间追平基线终点，各域 1.28–1.51×、平均 1.4×，CT1 平均 CE 比 CT2 低 0.003 | S2 §4、S4 | 一手 + 二手 |
| F-046 | 单张 H20、BF16、batch size 1、S 规模约 113M、4,096 词元预填充 + 64 步解码：OLMo3 固定 1 轮 1,000.6 ms；Loop OLMo3 1,974.3 ms；MoLT-R 1,976.8 ms；MoLT-KV 1,980.1 ms；U-MoLT 固定 2 轮 1,467.5 ms；MoL-Hybrid-1 989.5 ms；U-MoLT MoL-Hybrid-2 996.6 ms | S2 Fig.2(b)、S4 | 一手 + 二手 |
| F-047 | MoL-Hybrid 相对固定 2 轮降时：MoLT-KV 49.2%–50.0%，U-MoLT 32.1%–32.6% | S4 | 二手 |
| F-048 | 中文解读记 7,168 个续写词元核验中**困惑度**变化 −0.012 到 +0.039；批判性解读记相对固定 2 轮解码 **CE** 变化 −0.0005 到 +0.0014 | S4、S5 | 二手（两指标并列，见 E-1） |

## F. 局限、开放问题与核验状态（F-049～F-056）

| 编号 | 客观陈述 | 信源 | 层级 |
|------|----------|------|------|
| F-049 | 论文 §5「Scaling to larger models」写明算力限制使缩放实验止于 700M / 1.5B 稠密与 3B MoE，更大容量与预算下的增益演化仍为开放问题 | S2 §5 | 一手 |
| F-050 | 延迟实测集中于约 113M 的 S 规模、单卡 batch size 1；批判性解读指出解码时间约 0.97 s 与架构几乎无关，疑为开销主导 | S5 | 二手 |
| F-051 | 批判性解读记纯 MoL 预填充在 MoLT-KV、4,096 词元下约 73.8 秒，Hybrid 为必需 | S5 | 二手 |
| F-052 | 批判性解读记 Hybrid 与空缓存 sweep 并非严格等价，质量仅在 8 个窗口（7,168 目标）上核验 | S5 | 二手 |
| F-053 | 论文 §4 与批判性解读记：Qwen GDN 混合骨干下，只读编码器投影的 CT2 落后保留解码器状态递推的 CT1，且不能严格单位置预填充跳过 | S2 §4、S5 | 一手 + 二手 |
| F-054 | 批判性解读记基线主要为同预算 OLMo3，缺与 PLT、LoopFold 等其他循环设计的同设置对比 | S5 | 二手 |
| F-055 | 论文 §5 提出三段式「非循环编码器—循环中间颈部—交叉解码器」（非正式称 "giraffe" 网络），初步实验中仅循环中间颈部取得更强验证表现，系统性研究留待未来 | S2 §5 | 一手 |
| F-056 | 中文解读的摘要与公众号导语逐字一致，其发布日期 2026-11-26 早于公众号 2026-11-28 | S1、S4 | 推断（同源判定，flagged） |
