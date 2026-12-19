---
okf_version: "0.2"
type: Reference
title: "信源台账与事实清单（F-001–F-046）"
description: "Meoo 超级创作者激励计划束的全部编号事实：1 个信源（微信公众号「秒悟Meoo」2026-12-18 文章）+ 46 条事实（45 条主源 + 1 条 derived 复算），按主题分 6 组，逐条标注来源、定位与状态"
tags: [meoo, miaowu, source-ledger, facts]
sources:
  - id: wx-incentive
    resource: https://mp.weixin.qq.com/s/33hSb-fzA1bmnLN1stQvIQ
    title: Meoo 超级创作者激励计划来了，免费领 Max 会员！
    author: 秒悟Meoo
    last_modified: 2026-12-18
---

# 信源台账与事实清单

## 1. 信源

| source_id | 标题 | 作者/账号 | 发布时间 | 资源 | 采集方式与局限 |
|---|---|---|---|---|---|
| wx-incentive | Meoo 超级创作者激励计划来了，免费领 Max 会员！ | 秒悟Meoo | 2026-12-18 17:05:35 UTC+08:00 | https://mp.weixin.qq.com/s/33hSb-fzA1bmnLN1stQvIQ | 2026-12-19 公开抓取；WebFetch 返回空，改用 curl + 浏览器 UA 取到 `div#js_content` 正文；**单源**，无第三方交叉核验 |

## 2. 事实清单

状态说明：`verified` = 可从文章元数据/正文直接核对的身份类事实；`single-source` = 来自该文章的唯一自述（本束未做第三方或实操验证）；`derived` = 本束据原文分项推算。

### 2.1 公告身份与活动概述

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-001 | 文章标题为《Meoo 超级创作者激励计划来了，免费领 Max 会员！》 | identity | wx-incentive | 页面标题 / `og:title` | verified |
| F-002 | 发布账号为微信公众号「秒悟Meoo」，文章公开可访问 | identity | wx-incentive | 页面账号名 | verified |
| F-003 | 发布时间为 2026-12-18 17:05:35（UTC+08:00） | identity | wx-incentive | 正文前元信息 | verified |
| F-004 | 活动名称为「Meoo 超级创作者激励计划」 | page_fact | wx-incentive | 导语段 | single-source |
| F-005 | 面向 OPC、独立开发者或 AI 应用创作者 | page_fact | wx-incentive | 导语段 | single-source |
| F-006 | 可凭已有作品申请 | page_fact | wx-incentive | 导语段 | single-source |
| F-007 | 入选后免费获 1 个月 Meoo Max 会员，并有机会获官方流量扶持等权益 | page_fact | wx-incentive | 导语段 | single-source |
| F-008 | 产品已在其他 AI 应用开发平台完成，也可导入 Meoo 继续迭代 | page_fact | wx-incentive | 导语段 | single-source |

### 2.2 权益与 Max 能力

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-009 | 权益一：免费 1 个月 Meoo Max 会员 | page_fact | wx-incentive | 「超级创作者的权益」① | single-source |
| F-010 | Max 会员包含 20 万订阅积分 | page_fact | wx-incentive | 权益①段 | single-source |
| F-011 | 每日登录可额外领取 2,000 积分 | page_fact | wx-incentive | 权益①段 | single-source |
| F-012 | 每月最高可获得 26 万积分 | page_fact | wx-incentive | 权益①段 | single-source |
| F-013 | 权益二：专人指导项目导入，帮已有项目导入 Meoo 继续开发和迭代 | page_fact | wx-incentive | 权益②段 | single-source |
| F-014 | 权益三：优秀作品有机会获得 Meoo 官方渠道推广 | page_fact | wx-incentive | 权益③段 | single-source |
| F-015 | Max 支持绑定独立域名、移除水印和导出源码 | page_fact | wx-incentive | 权益段末补充句 | single-source |
| F-016 | 审核通过获赠 1 个月个人 Max 会员，每人限领一次 | page_fact | wx-incentive | 「申请流程」③ | single-source |

### 2.3 申请资格

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-017 | 作品须为原创应用 | page_fact | wx-incentive | 「我们需要怎样的创作者」段 | single-source |
| F-018 | 申请人须为原创应用的创作者或维护者 | page_fact | wx-incentive | 同段 | single-source |
| F-019 | 作品须可以正常访问 | page_fact | wx-incentive | 同段 | single-source |
| F-020 | 条件一：作品已有真实用户，可提供后台访问量、用户数据等证明 | page_fact | wx-incentive | 条件 1 | single-source |
| F-021 | 条件二：作品已产生商业收入，可提供收入记录 | page_fact | wx-incentive | 条件 2 | single-source |
| F-022 | 条件三：作品在持续更新和迭代，可提供版本更新记录 | page_fact | wx-incentive | 条件 3 | single-source |
| F-023 | 符合以上任意一项条件即可申请 | page_fact | wx-incentive | 条件引导句 | single-source |
| F-024 | 未开始商业化的产品也欢迎申请：填表附作品链接，介绍产品/解决的问题/进展，团队综合评估 | page_fact | wx-incentive | 「资格」段末 | single-source |

### 2.4 申请流程与审核

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-025 | 三步完成申请：进入活动页 → 填写申请表 → 等待审核 | page_fact | wx-incentive | 「如何申请加入激励计划」 | single-source |
| F-026 | 点击文末「阅读原文」进活动页，点击「申请加入激励计划」 | page_fact | wx-incentive | 步骤① | single-source |
| F-027 | 申请表字段：微信号、作品名称、原项目链接、项目介绍、一张相关证明截图 | page_fact | wx-incentive | 步骤② | single-source |
| F-028 | 证明截图可为后台访问数据、收入记录或版本更新记录 | page_fact | wx-incentive | 步骤② | single-source |
| F-029 | 提交材料须注意遮挡个人隐私信息 | page_fact | wx-incentive | 步骤②末句 | single-source |
| F-030 | 审核通常需要 3–5 个工作日 | page_fact | wx-incentive | 步骤③ | single-source |
| F-031 | 审核通过后即可获赠 1 个月个人 Max 会员 | page_fact | wx-incentive | 步骤③ | single-source |

### 2.5 项目导入三步

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-032 | 导入适用于在其他 AI 应用开发平台完成的产品或开发到一半的项目 | page_fact | wx-incentive | 「项目导入」引导段 | single-source |
| F-033 | 步骤一：在原平台下载有权使用的项目源码包 | page_fact | wx-incentive | 导入① | single-source |
| F-034 | 如需保留订单、报名记录等业务数据，请另行导出 | page_fact | wx-incentive | 导入① | single-source |
| F-035 | 步骤二：电脑端「网页应用」下选择「导入代码」，按来源上传兼容代码包 | page_fact | wx-incentive | 导入② | single-source |
| F-036 | 导入时按需配置登录、数据库和文件存储等服务 | page_fact | wx-incentive | 导入② | single-source |
| F-037 | 步骤三：导入后一键部署 | page_fact | wx-incentive | 导入③ | single-source |
| F-038 | 导入后 Meoo 会创建一个新项目 | page_fact | wx-incentive | 导入③ | single-source |
| F-039 | 原网站仍可正常使用 | page_fact | wx-incentive | 导入③ | single-source |
| F-040 | 用户账号和密码不会随代码自动迁移 | page_fact | wx-incentive | 导入③ | single-source |
| F-041 | 导入后在 Meoo 持续迭代 | page_fact | wx-incentive | 导入③ / 引导段 | single-source |
| F-042 | 导入过程中遇到问题可获专人指导 | page_fact | wx-incentive | 导入段末 | single-source |

### 2.6 传播与行动号召

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-043 | 欢迎转发给身边做独立开发、尝试 AI 创业的朋友 | page_fact | wx-incentive | 结语段 | single-source |
| F-044 | 欢迎在评论区留下作品链接与最近在做的内容 | page_fact | wx-incentive | 结语段 | single-source |
| F-045 | 文末再次以「阅读原文」引导申请 | page_fact | wx-incentive | 结尾行动句 | single-source |

### 2.7 推算项

| F | claim | type | source_id | locator | status |
|---|---|---|---|---|---|
| F-046 | 按 20 万 + 2,000 × 30 = 260,000（= 26 万）复算，与「每月最高 26 万」自洽；26 万为满勤上限 | derived | wx-incentive | F-010、F-011、F-012 推算 | derived |

## 3. 统计

| 类别 | 条数 |
|---|---|
| verified（身份类） | 3（F-001–F-003） |
| single-source（主源自述） | 42（F-004–F-045） |
| derived（推算） | 1（F-046） |
| **合计** | **46** |
