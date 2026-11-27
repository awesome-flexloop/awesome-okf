---
okf_version: "0.2"
type: Example
title: "Linux 无桌面方案：网页服务、HTTP API 与内置 MCP"
description: "在服务器上只装 CLI：起网页服务用浏览器访问、创建 API Key 供业务调用、理解 /v1 三个端点与内置 MCP 六工具的边界"
tags: [sag-wiki, linux, http-api, mcp, server, access-code]
generated: { by: "blog-article-to-okf-wiki:E", at: "2026-11-27T17:02:00+08:00" }
status: stable
stale_after: 2027-03-31
sources:
  - id: blog
    url: https://mp.weixin.qq.com/s/ehM-VehwK1fD4XaCRaTakw
  - id: official-readme
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/README-CN.md
  - id: api-design
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/docs/zh-CN/CLI%E4%B8%8EHTTP_API%E8%AE%BE%E8%AE%A1.md
  - id: mcp-doc
    url: https://raw.githubusercontent.com/Zleap-AI/SAG-Wiki/main/docs/zh-CN/SAG%E5%86%85%E7%BD%AEMCP%E5%B7%A5%E5%85%B7.md
---

# 示例 02：Linux 无桌面方案与 API/MCP 边界

> 网页服务命令取自官方 README（F-055）；HTTP API 端点取自官方《CLI 与 HTTP API 设计》——该文档同时包含「目标调用形式」与实现说明，**以你安装版本的实际行为为准**。MCP 部分见勘误 E-4。

## 场景

Linux 服务器 / 无 GUI 环境，希望：

1. 人在浏览器里搜资料、看原文；
2. 业务程序通过 HTTP 调用检索；
3. 不安装桌面端。

## 第一步：只装 CLI

```sh
sudo apt install ca-certificates      # 精简系统缺证书时
node --version                        # ≥ 18
npm install -g @zleap-ai/sag
sag --version
```

npm CLI 已在 Ubuntu 24.04、Debian 12（arm64/x86_64）验证（F-035）。

## 第二步：加入要检索的目录

```sh
sag add /你的/文件夹路径
sag list
sag check /你的/文件夹路径
```

快速搜索不需要配置模型；要深入检索再 `sag config`（F-038）。

## 第三步：起网页服务

```sh
sag api web start --host 0.0.0.0
sag api status
```

- 默认端口 **24681**（F-055）。
- `0.0.0.0` 表示监听所有 IPv4 网卡，访问范围由网络与防火墙决定；只给本机用就 `--host 127.0.0.1`。
- 新配置默认**关闭访问码**；需要验证时：

```sh
sag api web access-code on
sag api web code          # 查看访问码
```

**验收**：本机浏览器打开 `sag api status` 显示的地址；局域网设备用局域网地址。

**安全边界**：网页走 HTTP、不内置证书；只放在可信局域网。公网 IP 映射到内网时，用 `sag api web external-url http://公网IP:端口` 保存访问地址（不改访问码设置）。

停止：

```sh
sag api web stop
```

## 第四步：给业务程序开 HTTP API

```sh
sag api start                       # 启动后台 + HTTP 监听，保存启用状态
sag api status --json               # 地址、端口、Key 数量、自启状态
sag api key create --name "业务程序A"
sag api key list
```

创建时 Key 完整显示**一次**，立刻存进密钥管理系统；不要写进代码或聊天记录。

调用约定（官方设计文档）：

| 项目 | 约定 |
|------|------|
| 前缀 | `/v1` |
| 认证 | `Authorization: Bearer <API_KEY>` |
| 端点 | `/v1/search`、`/v1/folders`、`/v1/status` |
| 默认模式 | `deep`（深入检索）；可切 `fast`（快速搜索，无需决策模型） |
| 默认返回 | 10 个片段，上限 100 |
| 单次请求 | 服务端最多 60 秒 |
| 跨域 | 默认关闭 |

示例（Key 用环境变量，不落盘）：

```bash
export SAG_API_URL='http://192.168.1.10:24681'
export SAG_API_KEY='<创建时保存的 Key>'

curl --fail-with-body \
  -H "Authorization: Bearer $SAG_API_KEY" \
  "$SAG_API_URL/v1/folders"

curl --fail-with-body --max-time 65 \
  -H "Authorization: Bearer $SAG_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"query":"项目如何部署","mode":"deep","paths":["/data/项目资料"],"limit":10}' \
  "$SAG_API_URL/v1/search"
```

要点：

- `paths` 必须是**服务端**的完整路径，不接受别名；任一无效则整次请求失败。
- 多个 Key 共享同一知识库，不按 Key 划分目录权限。
- 官方明确这一轮**不做**：问答接口、文件上传、远程知识库管理、公开 MCP 服务、Docker 镜像、搜索分页、异步任务。

**验收**：`/v1/status` 返回索引目录与就绪状态；`/v1/search` 返回 `sources` + `locations`（路径、字符偏移、长度），可直接用于回读原文。

## 第五步：理解 MCP 的真实形态

官方《SAG 内置 MCP 工具》的六个只读工具：

| 工具 | 作用 | 关键参数 |
|------|------|---------|
| `sag2_search` | SAG2 检索：BM25 召回 + 词项扩展 + Jev 判断 + 联合排序 | `query`、`path`、`top_k` |
| `sag2_list` | 列文件/目录，不读正文 | `path`、`pattern`、`recursive` |
| `sag2_read` | 读 UTF-8 原文，按 Unicode 码点偏移 | `path`、`offset`、`length` |
| `sag2_grep` | 字面匹配，不解释正则 | `query`、`context_lines`、`case_sensitive` |
| `sag2_getTime` | 本机时钟 | 无 |
| `sag2_calculate` | 受限表达式计算 | `expression` |

三个必须知道的事实：

1. MCP 连接在**同一个 Rust 进程内**，不开放 HTTP 端口、不启动额外程序。
2. 因此不存在「导出 MCP 客户端配置」的 CLI 命令；博文提到的 `sag api mcp config` 在官方 CLI/API/MCP 三份文档中均无对应（勘误 E-4）。
3. 要给外部系统集成，走 HTTP API；要给本机 Agent 用，走 CLI + Skill。

## 验收清单

- [ ] `sag list` 显示目录就绪，`sag check` 退出码 0
- [ ] 浏览器能打开网页服务，局域网设备可访问（或已限制 127.0.0.1）
- [ ] `/v1/status` 带 Key 返回 200，不带 Key 返回鉴权失败
- [ ] `/v1/search` 的 `mode: fast` 在没有决策模型时也能工作
- [ ] 知道 MCP 是应用内能力，不再寻找 `sag api mcp config`

## 故障对照

| 现象 | 处理 |
|------|------|
| 浏览器打不开 | 查防火墙、`--host` 绑定地址、`sag api status` 实际端口 |
| 局域网能开但公网不行 | 用 `external-url` 保存映射地址；确认安全组/端口转发 |
| API 返回 401 | Key 是否创建后保存；`sag api key list` 看是否被撤销 |
| 搜索返回空 | 先 `sag check` 确认目录覆盖；`partial` 说明只索引了部分子目录 |
| 请求超时 | 单次服务端上限 60 秒；缩小 `paths` 范围或改 `fast` 模式 |
| 服务重启后 API 关闭 | 启用状态是持久化的；检查是否被 `sag api stop` 过 |
