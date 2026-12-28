---
okf_version: "0.2"
type: reference
title: "信源清单与采集边界"
description: "26 个信源的登记表：1 篇微信原文 + 25 个核验源（主管部门官网、官方媒体、应用商店、企业协议、监管通报、第三方清单），含未采集项与停止规则"
tags: [source-manifest, provenance, wechat, national-apps]
status: draft
stale_after: 2027-06-30
generated:
  by: seven-concepts-cmd+blog-article-to-okf-wiki
  at: "2026-12-28T15:00:00+08:00"
---

# 信源清单与采集边界

## 1. 公开性预检

| 项 | 判定 |
|---|---|
| 内容级别 | 公开内容（Public） |
| 依据 | `mp.weixin.qq.com` 公开文章，URL 无 `share?code=`/`token=`/邀请码等访问控制参数；核验源均为政府/官方/公开站点 |
| 工作流 | 标准工作流：spec 在 `.trae/specs/wechat-national-free-apps-okf-wiki/`，产出在 `projects/awesome-okf-xs/doc/bundles/sheke/personal-growth/wechat-national-free-apps/` |
| 采集日期 | 2026-12-28（单日一次采集） |

## 2. 信源登记表（26 个）

| id | 信源 | 类型 | 支撑事实 | 边界 / 备注 |
|---|---|---|---|---|
| src-001 | [微信文《24个国家级App，别再交智商税，偷偷变强》](https://mp.weixin.qq.com/s/7YuOWRG8lBs6gtCOs9ZjCw) | 原文（自媒体） | F-001~F-013、F-043 | 页面标注「作者提示: 内容由AI生成」；无署名作者、无发布时间；无图片 |
| src-002 | [教育部：智慧中小学 app 正式上线（2022-04-27）](https://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202204/t20220427_622308.html) | 主管部门官网 | F-014、F-016 | 一手公文 |
| src-003 | [国家中小学智慧教育平台](https://www.zxx.edu.cn/) | 平台官网 | F-015 | 首页导航快照（2026-12-28） |
| src-004 | [国家数字图书馆 App 官方下载页](https://app.nlc.cn/nlcapp/nlcdown.html) | 官方页面 | F-017、F-019 | 版本号 V7.1.0 为采集时点值 |
| src-005 | [App Store：国家数字图书馆](https://apps.apple.com/cn/app/id411870595) | 应用商店 | F-018 | 评分 2.0 / 989 个评分为采集时点值 |
| src-006 | [国家开放大学终身教育平台](https://le.ouchn.cn) | 平台官网 | F-020 | 首页「最热课程 TOP20」快照 |
| src-007 | [国开官网：央视《新闻联播》关注国开推进教育数字化](https://www.ouchn.edu.cn/News/mtbd/8ff14584f5d6447aa8aa88e2b0d3105d.htm) | 国开官网转官方媒体 | F-021 | 「62 万门」为报道时点值 |
| src-008 | [国开校方：国家终身教育公共服务模式创新和实践探索](https://cms.pt.ouchn.cn/publish/szfndgmgxhzsjydmscxhsjts/zccl/24279408f36c44f8b8c5f7ac9007396d.htm) | 国开校方材料 | F-022 | 同一材料并列两个平台，用于区分「终身教育平台」与「国家终身教育智慧教育平台」 |
| src-009 | [央视新闻：总台音频客户端「云听」上线（2020-03-04）](https://news.cctv.com/2020/03/05/ARTIJ4JOwJx87h2yDREf3W2P200305.shtml) | 官方媒体 | F-023、F-024 | 上线报道，含「知识付费」业务表述 |
| src-010 | [央广网：云听的声音新媒体布局（2022-04-13）](https://www.cnr.cn/yggg/ygdt/20220413/t20220413_525794450.shtml) | 官方媒体 | F-025 | 装机量、节目时长为 2022-04 时点值 |
| src-011 | [App Store：中国法律服务网](https://apps.apple.com/cn/app/id1364280507) | 应用商店 | F-026 | 开发者字段为「中华人民共和国司法部」；评分 2.6 / 113 个评分为时点值 |
| src-012 | [12348 中国法律服务网 APP 用户协议及隐私政策](https://www.12348.gov.cn/sfbMobile/app/page/home/help/help.html) | 官方页面 | F-027 | 页面标题含「12348」 |
| src-013 | [武汉江汉区：三大平台公共法律服务事项清单及服务指南](https://www.whjhq.gov.cn/openness/grassroots/6603421/40825138.html) | 政府办事指南 | F-028 | 用于说明 12348 是热线号码、www.12348.gov.cn 是网络平台 |
| src-014 | [国博：国博App正式上线（2021-05-26）](https://www.chnmuseum.cn/zx/gbxw/202105/t20210526_250075.shtml) | 馆方官网 | F-029 | 上线时间：2021-04 公测、2021-05 正式上线 |
| src-015 | [国博：APP 小程序导览](https://www.chnmuseum.cn/cg/dlfw/zhdl/) | 馆方官网 | F-030 | 写明「国博官方出品」 |
| src-016 | [国博：App 和小程序下载访问量达 1200 万（2023-11-17）](https://www.chnmuseum.cn/zx/gbxw/202311/t20231117_265467.shtml) | 馆方官网 | F-031 | 动态数字，时点 2023-11 |
| src-017 | [全历史个人信息保护政策](http://www.allhistory.com/Staticpage/speedPersonalAgreement) | 企业协议 | F-032 | 运营主体：北京完美知识科技有限公司 |
| src-018 | [全知识用户服务协议](https://www.allhistory.com/staticpage/userServiceAgreement) | 企业协议 | F-033 | 与 src-017 主体一致 |
| src-019 | [中国经济网：完美世界实控人池宇峰之APP被通报（2025-09-16）](http://finance1.ce.cn/stock/gsgdbd/202509/t20250916_2477290.shtml) | 监管通报（媒体转述） | F-034 | 通报发布 2025-09-10；检测期 2025-07-30~08-31；未见复查结论 |
| src-020 | [中国日报：洪恩宣布收购全知识及万词王业务和资产（2026-06-01）](https://cnews.chinadaily.com.cn/a/202606/01/WS6a1d54bba310942cc49af729.html) | 官方媒体/公司公告 | F-035 | 对价 6,700 万元 / 合计 9,400 万元 |
| src-021 | [百度百科：全知识](https://baike.baidu.com/item/%E5%85%A8%E7%9F%A5%E8%AF%86/61971217) | 三级信源 | F-036 | 仅用于「2024 年更名」背景，不与一手源同权重 |
| src-022 | [学习强国：App 启动鸿蒙原生应用开发](https://article.xuexi.cn/articles/index.html?art_id=15877536444810137989) | 官方平台 | F-037 | 含「中共中央宣传部主管」「海量、免费」表述 |
| src-023 | [学习强国隐私政策](https://h5.xuexi.cn/page/protection-policy/index.html) | 官方平台 | F-038 | 服务提供者：中央宣传部宣传舆情研究中心 |
| src-024 | [学习强国：登上国庆彩车](https://article.xuexi.cn/articles/index.html?art_id=9017673920207475794) | 官方平台 | F-039 | 含「2019 年 1 月 1 日正式上线」 |
| src-025 | [央广网：总台「央视频」正式上线（2019-11-20）](https://www.cnr.cn/jx/2011jxfw/bwzg/20191120/t20191120_524866187.shtml) | 官方媒体 | F-040 | 含「首个国家级 5G 新媒体平台」 |
| src-026 | [什么值得买：同题清单《24个国家级免费学习APP 0元悄悄变强》](https://post.m.smzdm.com/zz/p/ad74ll3x/) | 第三方清单 | F-041、F-042 | 标题 24 个、实列 23 项（人工点数）；仅作「同题清单也存在数字不符」的旁证，不证明微信文取材于此 |

## 3. 采集方式与验证手段

- 原文：通过网页抓取取得正文全文（含文末标签与「作者提示: 内容由AI生成」提示行），未取得作者与发布时间。
- 核验源：WebSearch 检索后逐条阅读返回的页面正文/摘要，记录 URL、发布主体、时间戳与原文措辞；应用商店以开发者/提供者字段为准。
- 交叉规则：同一事实以「主管部门官网 > 官方媒体 > 企业协议 > 应用商店 > 第三方」排序取信；第三方（百科、清单站）只作背景，不进正文结论。

## 4. 未采集与停止规则

| 项 | 状态 | 说明 |
|---|---|---|
| 微信文作者、发布时间 | not-collected | 页面未显示；不推测、不编造 |
| 原文配图 | 无 | 正文无图片 |
| 9 个 App 的实机安装与登录体验 | not-collected | 本包未在手机端下载安装；「主体/口径」核验不以安装为前提 |
| 全知识 2025-09 通报后的整改复查结论 | not-collected | 未检索到公开复查结论；正文只写「通报时点」，不推断现状 |
| 各 App 当前版本号 / 评分数 | time-bound | 只作采集时点值，不写入结论性判断 |

**停止规则**：核验过程中未遇到需要绕过访问控制、登录或付费墙的来源；未使用任何需要登录的页面。

## 5. 冲突处理

- 「24 个」vs 9 个：以正文逐条点数为准（9），标题数字记入 E-2。
- 「全是官方出品」vs 全历史：以企业协议 + 应用商店开发者/运营主体为准，记入 E-1。
- 「全免费」vs 云听：以总台上线报道「知识付费」表述为准，记入 E-3。
- 两个「终身教育平台」：按国开校方材料区分 le.ouchn.cn（国开）与 lifelong.smartedu.cn（教育部，2024-12-27 上线），本包只评前者（与原文「国家开放大学主办」对应）。
