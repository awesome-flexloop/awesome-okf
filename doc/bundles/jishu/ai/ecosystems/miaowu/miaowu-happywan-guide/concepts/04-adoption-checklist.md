---
type: Concept
title: 采用清单：试用前确认、引用分层与复核触发
description: 把 HappyWan 公告转成可执行清单——10 条采用动作（T-001–T-010）：核对模型是否出现、按界面确认积分、记录参数与版本、分层引用、避开过期活动与未证实数字
tags: [meoo, miaowu, happywan, adoption, checklist, verification]
generated:
  by: seven-concepts-cmd
  at: "2026-12-16T12:30:00+08:00"
status: draft
stale_after: "2027-06-08"
sources:
  - id: S1
    resource: https://mp.weixin.qq.com/s/campQ_Dg374pUvJKRc6JdA
    title: HappyWan 全球首发接入 Meoo，一次生成一个故事！（微信公众号「秒悟Meoo」，2026-12-08）
  - id: S2
    resource: https://docs.meoo.com/changelog
    title: 秒悟更新日志 - Meoo 官方文档
  - id: S3
    resource: https://docs.meoo.com/features/models
    title: 支持模型介绍 - Meoo 官方文档
  - id: S5
    resource: https://docs.meoo.com/pricing
    title: 订阅套餐&积分说明 - Meoo 官方文档
---

# 采用清单：试用前确认、引用分层与复核触发

## 1. 采用清单（T-001–T-010）

| # | 动作 | 判定 / 产出 | 依据 |
|:--:|---|---|---|
| T-001 | 先看信源分层表：这篇公告能证明什么、不能证明什么 | 一句话选层：入口类可引用 / 效果类待实测 | [03 可信度与边界](03-claims-and-boundaries.md) |
| T-002 | 选入口：单点视频走「素材制作直连」；嵌入已有应用走「构建对话」 | 一行入口记录 + 截图/会话 ID | F-020–F-021 |
| T-003 | 核对模型下拉是否出现 HappyWan；注意官方模型页未收录 | 有 → 记录实际选项与档位标签；无 → 暂缓并按 `S2` 查上线状态 | F-009、`S3`、核验项 7 |
| T-004 | 引用能力时按证据分层写：官方日志印证 / 公告单源 / 未披露 | 每条结论带口径限定词 | 核验项 5–14 |
| T-005 | 参数确认：分辨率、比例、时长以界面当前值为准；不要写死 1080P/9:16/27 秒 | 记录一次实际设置快照 | F-010、核验项 7–10 |
| T-006 | 检查活动时效：截止 2026-12-14，取证日 2026-12-16 已过期 | 不在对外文案中写「现有福利」 | F-012、F-024、核验项 17 |
| T-007 | 落盘格式：F 编号连续、page_fact / author_claim 分开、`status: flagged`、`stale_after` = 发布后 6 个月 | 可复核台账 | 本束 `references/source-ledger.md` |
| T-008 | 发布公告三问：更新日志是否印证？模型页是否同步？定价页是否同步？ | 三问表见 [patterns.md](../patterns.md) | 核验项 5–8 |
| T-009 | 构建对话写法：指代对象 + 指定模型 + 动作 + 结果校验（参考「点单首页…用 HappyWan 模型重新生成视频」） | 一条可复制指令 | F-011 |
| T-010 | 复核触发：模型页补录 / 定价页补行 / 官方样片或第三方评测 | 到点重跑核验项 7–11、14、16、18 | [verification.md](../references/verification.md) |

## 2. 试用前必须确认的五件事

- [ ] 账号/工作区里「素材制作 → 视频生成」模型下拉确实出现 **HappyWan**（公告配图是 2026-12-08 快照）；
- [ ] 发送前看到**预计消耗积分**（直连模式界面显示，`S4`）；若不显示或数值异常，停止并记录；
- [ ] 记录本次实际参数（分辨率 / 比例 / 时长 / 是否带音频）与参考素材数量，不引用公告的 70 上限当保证；
- [ ] 保存生成结果、提示词、参考素材与耗时，作为自己的一手数据（本束没有样片）；
- [ ] 对外引用时保留「据 Meoo 更新日志 / 公告声称（单源）」限定，且标注查阅日期 2026-12-16。

## 3. 对外引用模板（三句版）

> 据 Meoo 官方更新日志（2026-12-16 查阅），Meoo 于 2026-12-08 上线 HappyWan 与 HappyWan-Prime 视频生成模型，公告称单次最长可生成 45 秒、支持精准编辑与数十种语言；可通过「素材制作 → 视频生成」或构建应用对话指定使用。**价格积分、70 个参考素材上限与实测效果尚未在官方模型页/定价页或第三方评测中得到印证，引用时请注明为厂商单源口径。**

## 4. 关联

- 反向核对：[verification.md](../references/verification.md)（19 项 P0）
- 可迁移方法：[patterns.md](../patterns.md)（发布公告三验）
- 知识地图与迁移实践：[knowledge-map.md](../references/knowledge-map.md)
