---
okf_version: "0.2"
type: domain-index
title: "容器生态"
description: "容器技术生态——OCI 运行时、镜像搬运与构建（Skopeo/Buildah）、存储驱动、Podman 工具链、容器开发环境与 AI 容器配方"
---

# 容器生态

本域存放容器技术相关的开源项目知识包，覆盖容器运行时监控、OCI 规范、镜像搬运与构建（Skopeo/Buildah）、存储驱动、Podman Python/Compose 绑定、容器化开发环境、AI 实验室容器配方等核心组件，构成从底层 OCI 规范到上层开发体验的完整容器生态。

## 域内项目列表

| 项目 | 一句话简介 |
|------|-----------|
| [conmon](conmon/index.md) | 容器运行时监控进程——OCI 容器生命周期管理、日志、TTY 附加等核心功能 |
| [conmon-rs](conmon-rs/index.md) | conmon 的 Rust 重写版本——内存安全、性能优化、现代化实现 |
| [fuse-overlayfs](fuse-overlayfs/index.md) | FUSE 用户态 overlay 文件系统——无根容器（rootless）存储驱动实现 |
| [libocispec](libocispec/index.md) | OCI 运行时规范 C 语言库——解析与生成 OCI 规范配置文件 |
| [olot](olot/index.md) | 容器镜像层操作工具——OCI 镜像层管理与转换 |
| [omlmd](omlmd/index.md) | OCI 模型元数据规范——容器化 AI 模型的元数据标准 |
| [podman](podman/index.md) | Podman 容器引擎本体——daemonless OCI 引擎、Rootless 安全、Quadlet/Kube YAML 系统集成、跨平台远程连接 |
| [podman-py](podman-py/index.md) | Podman Python 绑定——Python 调用 Podman RESTful API |
| [podman-compose](podman-compose/index.md) | Podman Compose 兼容层——Docker Compose 规范的 Podman 实现 |
| [skopeo](skopeo/index.md) | 无守护进程的镜像仓库操作工具——6 种传输格式（containers-storage/dir/docker/docker-archive/docker-daemon/oci）、copy 与 sync 命令家族、多架构 manifest list 处理 |
| [buildah](buildah/index.md) | 无守护进程 OCI 镜像构建工具——working container 生命周期、from→run→commit 流水线、22 个命令四分组、可被 vendored 的 Go API |
| [qm](qm/index.md) | QEMU 虚拟机管理工具——容器中运行虚拟机的管理接口 |
| [toolbox](toolbox/index.md) | 容器化开发环境工具——在容器中搭建隔离的开发与调试环境 |
| [ai-lab-recipes](ai-lab-recipes/index.md) | AI 实验室容器配方——预构建的 AI/ML 工作负载容器镜像与最佳实践 |
| [cubesandbox](cubesandbox/index.md) | 腾讯 AI Agent 安全微沙箱——RustVMM + KVM、60ms 冷启动、E2B 兼容、eBPF 网络与 L7 出向管控 |
| [microsandbox](microsandbox/index.md) | 本地优先 microVM 沙箱运行时——每沙箱独立内核、无守护进程、OCI 兼容、Fork/Snapshot 复用、三条 wire 协议与 generation 抬代 |
| [openshell](openshell/index.md) | AI Agent 安全运行时——内核级沙箱强制、单一中介网络通道、凭证不落地、策略变更形式化验证 |

```{toctree}
:maxdepth: 3

conmon/index
conmon-rs/index
fuse-overlayfs/index
libocispec/index
olot/index
omlmd/index
podman/index
podman-py/index
podman-compose/index
skopeo/index
buildah/index
qm/index
toolbox/index
ai-lab-recipes/index
cubesandbox/index
microsandbox/index
openshell/index
```
