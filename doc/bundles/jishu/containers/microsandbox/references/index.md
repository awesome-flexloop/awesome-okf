---
type: toctree
title: microsandbox 参考资料
---

# 参考资料

三篇参考文档分别解决「信源是否可核」「事实落在哪」「术语怎么读」三个问题。

| 文档 | 内容 |
|---|---|
| [01 信源地图](01-source-map.md) | 读过的文件清单、每份文件提供哪类事实、版本未钉死的风险 |
| [02 事实锚点索引](02-anchor-index.md) | F-001 ~ F-066 逐条摘要与仓库相对路径锚点 |
| [03 术语表](03-glossary.md) | microVM、guest/宿主、generation、agentd、relay 等术语定义 |

## 使用约定

- 概念与示例文档中的 `（F-0xx）` 标注均可回到 [事实锚点索引](02-anchor-index.md) 查原文摘要与锚点路径。
- 锚点为**文件级**（仓库相对路径），不含行号。原因是本束信源为工作检出快照，行号会随上游提交漂移；文件级锚点虽然定位精度较低，但不会因无关改动失效。
- 事实的 `distance` 统一为 ① 级：直接来自源码仓库内的文件，非二手转述。

```{toctree}
:caption: 参考资料
:maxdepth: 2

01-source-map
02-anchor-index
03-glossary
```
