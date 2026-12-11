# 信源参考

本目录登记 Freehand 知识包的事实来源与核验记录。

## 文档

* [事实登记簿（F-001 ~ F-098）](article-source.md) - 博文全文事实编号登记，由 spec `facts.md` 机械生成，双份编号集合严格一致。
* [核验报告与勘误](verification.md) - 14 项 P0 一手源核验、1 项版本滞后勘误（成本 49%→45%）、31 项源码级逐条比对与已知边界。

## 信源清单

| 编号 | 信源 | 类型 | 覆盖 |
|------|------|------|------|
| S1 | [微信博文《拆了微软 Freehand 的源码》](https://mp.weixin.qq.com/s/FZgH5kh6kFSTKNRW6ICLDw) | 第三方综述／源码阅读笔记（2026-12-10） | 全文事实与作者观点 |
| S2 | [arXiv:2612.02442v1](https://arxiv.org/abs/2612.02442v1) | 预印本 v1（2026-12-01） | 摘要口径（49% lower cost）、作者数、页数 |
| S3 | [arXiv:2612.02442v2](https://arxiv.org/abs/2612.02442v2) | 预印本 v2（2026-12-09） | 摘要口径（45% lower cost）、Table 1 审计数字 |
| S4 | [microsoft/FreeHand @ bbf24cc](https://github.com/microsoft/FreeHand/tree/bbf24cc) | 源码（按 commit 固定） | 行数、词数、函数体、注释原文、配置默认值 |
| S5 | [microsoft/FreeHand 仓库首页](https://github.com/microsoft/FreeHand) | 仓库 README / LICENSE / 提交记录 | 许可证、PyPI 包名、无沙箱声明、版本线索 |

```{toctree}
:hidden:
:maxdepth: 2

article-source
verification
```
