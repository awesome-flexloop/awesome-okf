---
type: Concept
title: 对象模型与属性模式
description: GithubObject 三基类、Attribute 协议与 _make*Attribute 助手、NotSet/None 三态参数、TYPE_CHECKING 双导入模式
tags: [pygithub, githubobject, attribute, notset, typing]
generated: { by: "agent:workbuddy-hy", at: "2026-12-28T14:10:00+08:00" }
verified: { by: "process:source-snapshot-crosscheck", at: "2026-12-28T14:10:00+08:00" }
status: stable
stale_after: 2027-06-30
---

# 02 对象模型与属性模式

## 三基类分工

PyGithub 中建模 GitHub API 响应数据的类均来自 `github/GithubObject.py` 的三个基类，`GraphQlObject` 为 GraphQL 专属 mixin（F-024、F-013）：

```
GithubObject (ABC)
├── CompletableGithubObject                      # 65 个类：有独立 URL 与端点，支持懒补全
│   └── CompletableGithubObjectWithPaginatedProperty  # 补全/更新请求注入 page 与 per_page
└── NonCompletableGithubObject                   # 101 个类：仅嵌在父响应中，无独立端点
GraphQlObject                                    # 标记 GraphQL 来源，is_graphql() 返回 True
```

`CompletableGithubObject` 覆盖 `Repository`、`Issue`、`Label`、`GistComment` 等有独立端点的资源；`NonCompletableGithubObject` 覆盖 `CommitStats`、`GitAuthor`、`Permissions`、`Reaction`、`Autolink` 等内嵌对象，总是随外层响应完整填充（F-013、F-024、F-035）。

`GithubObject.__init__` 保存 `_requester`，调用 `_initAttributes()` 与 `_storeAndUseAttributes()`；后者先写入 `_api_version`、`_headers`、`_rawData`，再调用 `_useAttributes(attributes)`（F-025）。`raw_data`、`raw_headers`、`api_version`、`requester`、`current_rate_limits`、`rate_limit` 为基类统一暴露的元信息属性（F-023、F-025）。

## Attribute 协议与类型守卫

属性不是裸值，而是实现 `Attribute[T]` 协议的对象，统一暴露 `.value`（F-026）：

| 实现 | 行为 |
|---|---|
| `_ValuedAttribute` | 保存已解析值 |
| `_NotSetType` | 单例 `NotSet`，`.value` 返回 `None`；`remove_unset_items()` 剔除字典中的未设置项 |
| `_BadAttribute` | 读取 `.value` 时抛 `BadAttributeException`，附带实际值、期望类型与转换异常 |

`Opt[T] = T | _NotSetType` 与 `is_defined` / `is_undefined` / `is_optional` / `is_optional_list` 构成参数校验工具箱；`__makeSimpleAttribute` 与 `__makeTransformedAttribute` 在类型不符或转换失败时包装为 `_BadAttribute`，把解析失败推迟到属性读取时刻（F-027）。

`GithubObject` 提供十余个 `_make*Attribute` 助手：`_makeStringAttribute`、`_makeIntAttribute`、`_makeDecimalAttribute`、`_makeFloatAttribute`、`_makeBoolAttribute`、`_makeDictAttribute`、`_makeTimestampAttribute`、`_makeDatetimeAttribute`、`_makeHttpDatetimeAttribute`、`_makeClassAttribute`、`_makeListOfClassesAttribute`、`_makeDictOfStringsToClassesAttribute`，以及按判别键选择联合类型的 `_makeUnionClassAttributeFromTypeKey` / `_makeUnionClassAttributeFromTypeKeyAndValueKey` / `_makeListOfUnionClassesAttributeFromTypeKey`（F-029）。

## 规范属性模式

每个 PyGithub 类实现 `_initAttributes()`（所有字段按字母序初始化为 `NotSet`）与 `_useAttributes()`（按字母序、以 `if "key" in attributes:` 守卫逐键解析），并为每个字段提供 `@property`（F-039、F-075）：

```python
class SomeThing(CompletableGithubObject):
    def _initAttributes(self) -> None:
        self._id: Attribute[int] = NotSet
        self._name: Attribute[str] = NotSet

    @property
    def name(self) -> str:
        self._completeIfNotSet(self._name)
        return self._name.value

    def _useAttributes(self, attributes: dict[str, Any]) -> None:
        if "id" in attributes:  # pragma no branch
            self._id = self._makeIntAttribute(attributes["id"])
        if "name" in attributes:  # pragma no branch
            self._name = self._makeStringAttribute(attributes["name"])
```

类文件内部顺序为：`_initAttributes` → dunder 方法（字母序）→ `@property`（字母序）→ public methods → `_useAttributes`（F-075）。`__repr__` 使用 `get__repr__({...})` 并直接读 `._attr.value`，避免触发懒补全；`CompletableGithubObject.__eq__` 比较类、base_url 与相对 URL，`__hash__` 取 `_url.value` 的哈希（F-034、F-075）。

## NotSet / None / Value：三态参数

PyGithub 用 `NotSet` 区分「调用方未传」与「调用方显式传 `None`」（F-027、F-028）：

| 参数值 | 请求体结果 | 语义 |
|---|---|---|
| `NotSet`（默认） | 键被 `NotSet.remove_unset_items()` 剔除 | 不修改该字段 |
| `None` | 以 `null` 序列化发送 | 清空该字段 |
| 具体值 | 正常序列化 | 设置为该值 |

例如 `create_issue(title, body=NotSet, assignee=NotSet)` 中，`body=NotSet` 不发 `body` 键，`assignee=None` 则发送 `"assignee": null` 以清除指派人（F-028）。

## 双导入模式与循环依赖

`ARCHITECTURE.md` 规定所有模块首部使用 `from __future__ import annotations`，类型注解成为惰性字符串，由此把跨类引用拆成两条路径（F-075）：

| 用途 | 写法 | 导入位置 |
|---|---|---|
| 运行时（构造、`isinstance`、`_makeClassAttribute`、基类） | `github.<File>.<Class>` | `import github.<File>`（模块级） |
| 仅类型注解 | `<Class>` | `if TYPE_CHECKING: from github.<File> import <Class>` |

基类是唯一例外：继承必须在类定义时拿到真实对象，因此 `from github.GithubObject import CompletableGithubObject` 为运行时导入。基础设施（`PaginatedList`、`Requester`、`Consts`、`Attribute`/`NotSet`）同样常规导入（F-075）。

> **注意**：`from __future__ import annotations` 是 PyGithub 上游工程约定，与 SpecWeave 仓库的 Python 红线相反；本包仅作事实记录，不将其外推为本地规则（F-075）。

## 阅读地图

- 补全与条件 GET：[03 懒加载与条件更新](03-lazy-loading.md)
- 端点→类/方法推导：[08 GraphQL 与 OpenAPI 映射](08-graphql-and-openapi.md)
