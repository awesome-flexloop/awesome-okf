# 实战示例

本目录包含 4 篇实操文档，覆盖「装起来 → 跑起来 → 改 C 扩展 → 发轮子」的完整链路。每篇都可独立执行，不必按序。

## 环境与测量

* [安装、验证与基准测量](install-and-verify.md) — 三平台安装、三层状态验证、GIL 回退排查脚本、单线程开销与多线程扩展性的可复现测量方法。

## 代码改造

* [纯 Python 并行实战](pure-python-parallel.md) — 从串行到 6.3x 加速的四步改造：分片、线程池、返回局部结果、并发测试；含三个反模式与实测对照表。

## C 扩展

* [C 扩展迁移三步法](c-extension-porting.md) — `Py_mod_gil` 声明、借用引用审计、临界区保护共享状态；完整 C 代码、TSAN 验证、Windows 编译坑。
* [abi3t 轮子发布](abi3t-wheels.md) — 编译目标选择、不透明 `PyObject` 改造、`PyModExport_*` 入口、wheel 标签与三大构建工具配置。

```{toctree}
:hidden:
:maxdepth: 7

install-and-verify
pure-python-parallel
c-extension-porting
abi3t-wheels
```
