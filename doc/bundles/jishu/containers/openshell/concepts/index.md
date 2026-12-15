# 核心概念

本目录按「从边界到机制再到证据」的学习路径组织 OpenShell 的核心概念：先建立四层信任边界与进程拓扑，再深入隔离与内核级强制，随后拆解策略体系与形式化验证，接着看身份、信任链与凭证不落地，再读可观测性设计，最后到扩展面、部署形态与发布节奏。

* [00 - 四层信任边界与进程拓扑](00-architecture.md) —— gateway 控制面 / compute driver 供应层 / sandbox 不可信层 / supervisor 可信中介；OpenShell Sandbox Protocol 的单连接多流模型；45 个 crate 的命名分层与归属判读法。
* [01 - 隔离与内核级强制](01-isolation-enforcement.md) —— 单一非 root 身份与零 capability、Landlock 文件系统约束、seccomp user notification 中介网络、isolation backend RPC 契约与 unix socket / TCP / vsock 三种传输。
* [02 - 策略体系与形式化验证](02-policy-and-proving.md) —— 文件系统 / 网络 / 进程 / 凭证四域约束；策略栈四层与 Cedar 派生；prover 的三类风险标记、`openshell-prover` CLI 与 policy generation join。
* [03 - 身份、信任链与凭证不落地](03-identity-and-credentials.md) —— SPIFFE ID 映射、SPIRE Broker 签发的 sandbox JWT-SVID、mTLS bundle 与 OIDC 刷新、credential driver 三种后端与端点级注入。
* [04 - 可观测性：OCSF、OpenTelemetry 与遥测边界](04-observability.md) —— OCSF v1.8.0 七类事件与七个 builder、五档 severity、安全发现双发、决策事件代际 join、匿名遥测的采集边界与三种关闭方式。
* [05 - 扩展面、部署形态与发布节奏](05-extensibility-and-deployment.md) —— compute driver / credential driver / supervisor middleware / gateway interceptor 四类扩展点；`deploy/` 五种形态；Dev / Pre-release / Stable 三通道与 N-1 支持窗口；四语言 SDK 与版本对齐。

```{toctree}
:hidden:
:maxdepth: 7

00-architecture
01-isolation-enforcement
02-policy-and-proving
03-identity-and-credentials
04-observability
05-extensibility-and-deployment
```
