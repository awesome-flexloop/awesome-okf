---
okf_version: "0.2"
type: group
title: "⚙️ 技术"
description: "技术知识超类——开源项目源码中文教程按技术生态分组：人工智能与大模型、文档工程、构建与包管理、通信与网络、容器、机器学习、数据科学、可视化、Rust/Python 语言核心、Web 开发、终端渲染、云厂商开放 API SDK、基础设施即代码"
---

# ⚙️ 技术

本域是全部技术类知识包的超类，按技术生态组织为 **19 个分组**，覆盖开源项目源码解读、语言核心、构建工具链、文档工程、开发与协作、智能驾驶、物联网、系统基础设施、云应用部署、云厂商开放 API SDK 与 AI 应用生态。递归束数以[知识包总索引](../index.md)为准，不再将历史一级目录计数当作全量束数。

> 💡 **浏览建议**：19 个组按主题归纳为 7 大类，先找大类再进具体组，效率更高。

## 域内分组导航

### 🤖 AI 与大模型

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [🤖 人工智能与大模型（ai）](ai/index.md) | [递归束数](../index.md) | AI 与大模型应用生态，347 束按读者意图归为六大类：ecosystems 厂商社区生态 · frameworks 框架与代码库 · practice 工程实践与行业洞察 · products 产品工具 · models 模型多模态 · learning 学习教程 |

### 📚 文档与数据工程

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [📚 文档工程（document）](document/index.md) | 111 | Sphinx · PyData Sphinx Theme · Sphinx Book Theme · MyST · Jupyter Book · Jupyter · KaTeX 文档工程与交互式计算生态 |
| [📊 数据科学（data）](data/index.md) | 18 | PyData 科学计算全栈——NumPy/pandas/matplotlib/NetworkX/Pillow/Plotly/Dash/PyTables/SymPy · Dolt 版本化数据库 · dh DoltHub CLI · Dolt MCP Server |
| [📐 可视化与创意编程（viz）](viz/index.md) | 5 | 3Blue1Brown 生态——ManimGL 动画引擎 · 视频场景 · 字幕工具链 · React 官网 · Anime.js×Three.js 适配器 |

### 🔨 构建与语言核心

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [🔨 构建与包管理（build）](build/index.md) | 18 | Conda 生态 · scikit-build · CMake · 通用开发工具（Ninja/Copier/PyInvoke/Nuitka/mise 等） |
| [🐍 Python 语言核心（python）](python/index.md) | 3 | CPython 解释器核心架构 · Python 3.14 标准库新特性 · free-threading（no-GIL）系统教程 |
| [🦀 Rust 语言核心（rust）](rust/index.md) | 3 | rustc 编译器流水线 · Cargo 构建系统 · RFC 设计决策 |

### 📡 通信与系统底层

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [📡 通信与网络（comm）](comm/index.md) | 18 | ZeroMQ 消息栈 · SSH 远程控制 · Protocol Buffers 序列化 · FFI/IDL/TVM FFI 与接口概念辨析 · WiFi 安全审计（wifit3） · Windows 移动热点共享出口（windows-mobile-hotspot） |
| [📦 容器生态（containers）](containers/index.md) | 17 | OCI 运行时 · 存储驱动 · Podman 工具链 · AI 容器配方 |
| [🧠 机器学习（ml）](ml/index.md) | 12 | ONNX 标准/转换器/编译器/推理后端 · Apache TVM 深度学习编译器 · CAFFE · PyTorch 张量布局 · TVM TIRx 编译基础层 |
| [🖥️ 系统与基础设施（systems）](systems/index.md) | 5 | WSL 子系统中文教程 · WSL 自定义发行版构建 · PowerShell 5 困境防御 · openKylin kylin-wlcom Wayland 合成器（wlroots 0.17）源码精读 |

### 🔧 开发与协作工具

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [🔧 开发与协作（dev）](dev/index.md) | 11 | Git 版本控制 · GitHub 平台（Gist/Actions/MCP Server/PyGithub）· 开源实践（参与/项目准备/README 模板）· public-apis 公共 API 清单 · Plane 开源项目管理平台自托管教程 · 钉钉工作区 CLI（命令契约/静态管线/Agent 集成）· SkylineVPN CLI 发行工程（双寻址拓扑/双哈希/泄漏扫描/发布门）· SkylineVPN 规则清单仓（gfwlist 编译/父后缀归约/日期 tag + latest 双通道） |
| [💻 终端渲染（terminal）](terminal/index.md) | 3 | Textualize 终端生态（rich/textual）、OpenTUI 终端 UI、argcomplete CLI 补全 |
| [🌐 Web 开发（web）](web/index.md) | 3 | FastAPI · GraphQL · HTML 声明式局部更新 |
| [🖥️ GUI 桌面开发（gui）](gui/index.md) | 6 | Qt/PyQt 桌面开发（Qt for Python 官方机制 · PyQt5 实战）· tkinter 标准库生态（tkinter GUI 设计 · tkinter 手册 · tkinterx 扩展库） |

### 🚗 智能物联网

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [🚗 智能驾驶与无人驾驶（autonomous）](autonomous/index.md) | 4 | Autoware 安装与基础 · ROS2 概念 · DDS 与 QoS · 数据集/术语/资源生态 |
| [🏠 物联网（IoT）](iot/index.md) | 12 | Home Assistant 源码解读 · TuyaOpen IoT SDK · 向日葵远控产品矩阵 · 贝锐生态 · 厂商与工具横向对比 · 星辰300 端侧 AI 资讯核验 · 嵌入式周报·第三期资讯核验 · openTPU 加速器源码精读 · HWE Bench LLM 硬件基准源码精读 · RTX Spark Windows本地AI PC概念教程 · McuBuddy MCU 调试 MCP 工具博文核验 |

### 🏗️ 基础设施即代码与云应用部署

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [🏗️ 基础设施即代码与云应用部署（iac）](iac/index.md) | 2 | SST 源码与官方文档教程——应用模型、Pulumi 执行路径、provider/组件、runtime、资源链接与 Live/Mosaic 开发边界；微信云托管官方文档教程——资源模型、发布单灰度、调用身份透传、生态集成、计费口径与安全迁移边界 |

### ☁️ 云厂商开放 API

| 分组 | 束数 | 一句话简介 |
|------|------|-----------|
| [☁️ 云厂商开放 API SDK（cloud）](cloud/index.md) | 1 | 腾讯云 Python SDK（tencentcloud-sdk-python）源码精读——TC3 签名、凭证提供链、重试/熔断、httpx 异步栈与代码生成产品层 |

---

## 全量分组索引

```{toctree}
:hidden:
:maxdepth: 7

ai/index
document/index
build/index
comm/index
containers/index
ml/index
data/index
viz/index
rust/index
web/index
python/index
terminal/index
dev/index
autonomous/index
gui/index
iot/index
iac/index
systems/index
cloud/index
```
