---
type: Example
title: Sandboxfile 与五语言 SDK
description: 用 YAML 声明沙箱的内存、网络白名单与多段脚本，并对照 TS/Rust/Python/Go/Ruby 五种最小调用形态
tags: [microsandbox, Sandboxfile, SDK, TypeScript, Rust, Python, Go, Ruby, 示例]
generated: { by: "process:seven-concepts-r-i-e", at: "2026-12-14" }
verified: { by: "process:seven-concepts-v", at: "2026-12-14" }
status: draft
stale_after: "2027-06-14"
sources:
  - id: S1
    resource: "https://github.com/superradcompany/microsandbox/blob/791e45a37241fe8f51c895d2658150e79b5d1b78/README.md"
    title: 仓库 README（Sandboxfile 与五语言示例）
    distance: 1
---

# Sandboxfile 与五语言 SDK

> **执行状态**：全部代码取自官方 README，**未在本工作区实跑**（Windows 无 WHP）。本篇只解析接口形状与调用顺序。

## 一、Sandboxfile：把沙箱写成声明

Sandboxfile 是 YAML 格式的沙箱声明，支持的字段包括 `image`、`memory`、`network.allow` 与 `scripts.<name>`：（F-014）

```yaml
# Sandboxfile
image: alpine:latest
memory: 64M

network:
  allow:
    - api.github.com
    - pypi.org

scripts:
  hello: |
    echo "hello from $(uname -m)"
  fetch: |
    apk add --no-cache curl
    curl -sS https://api.github.com/meta | head -n 5
```

对应执行方式：（F-014）

```bash
msb run --file Sandboxfile -- hello
msb run --file Sandboxfile -- fetch
```

三个设计点值得注意：

| 字段 | 语义 | 为什么重要 |
|---|---|---|
| `memory: 64M` | 沙箱内存上限 | microVM 有固定内存开销，声明式配置让「这台沙箱多大」可审 |
| `network.allow` | 出向**域名白名单** | 默认拒绝外联；白名单是唯一放行方式 |
| `scripts.<name>` | 多行脚本，按名调用 | 把多步初始化固化进声明，避免每次手打长命令 |

`network.allow` 与 SDK 的 `allowed_hosts` / `allowed_ports` 是同一策略的两种表达（F-020、F-014）。它与「secrets 永不进入 VM」共同构成凭据收敛的两半：**密钥按目标域授权，出向按域名收敛**（见 [05 受保护存储与凭据收敛](../concepts/05-protected-storage-and-secrets.md)）。

## 二、TypeScript

```typescript
const sandbox = await Sandbox.builder("demo")
  .image("alpine:latest")
  .cpus(1)
  .memory(512)
  .create();

await using _sb = sandbox;          // 离开作用域自动释放

const output = await sandbox.exec("uname -a");
console.log(output.stdout());
```

要点：（F-017）

- `builder(...)` 链式设置镜像、CPU、内存后 `create()`。
- `await using` 把沙箱生命周期绑定到作用域，**离开作用域自动清理**——这是「无 daemon」模型下最省心的清理方式。
- `output.stdout()` 返回字符串形态的标准输出。

## 三、Rust

```rust
let sandbox = Sandbox::builder("demo")
    .image("alpine:latest")
    .cpus(1)
    .memory(512)
    .create()
    .await?;

let output = sandbox.exec("sh", ["-c", "uname -a"]).await?;
println!("{}", output.stdout()?);
```

要点：（F-021）

- `exec` 的签名是「程序 + 参数数组」，需要 shell 语义时显式传 `["-c", ...]`。**不隐式走 shell**，避免参数注入歧义。
- `output.stdout()` 返回 `Result`，需要 `?`。

## 四、Python

```python
from microsandbox import Sandbox

sandbox = Sandbox.create("demo", image="alpine:latest", cpus=1, memory=512)
output = sandbox.exec("uname -a")
print(output.stdout_text)
```

要点：（F-018）

- `Sandbox.create(name, image=..., cpus=..., memory=...)` 是类方法形态，不需要 builder 链。
- 输出走属性 `output.stdout_text`（不是方法调用）。

## 五、Go

```go
if err := microsandbox.EnsureRuntime(); err != nil {
    log.Fatal(err)
}

sb, err := microsandbox.CreateSandbox("demo",
    microsandbox.WithImage("alpine:latest"),
    microsandbox.WithCPUs(1),
    microsandbox.WithMemory(512),
)
if err != nil {
    log.Fatal(err)
}

out, err := sb.Exec("uname", "-a")
fmt.Println(out.Stdout())
```

要点：（F-019）

- 多了显式的一步 `EnsureRuntime()`：确保运行时库/固件可用。其他语言把这步藏在首次 `create()` 里。
- 配置用函数式选项 `WithImage/WithCPUs/WithMemory`。
- `Exec("uname", "-a")` 直接把程序与参数分开传。

## 六、Ruby

```ruby
Microsandbox::Sandbox.create("demo") do |sb|
  sb.with(image: "alpine:latest",
          network: { allowed_hosts: ["api.github.com"], allowed_ports: [443] },
          secrets: [{ env: "API_TOKEN", value: ENV["API_TOKEN"], allowed_host: "api.github.com" }])
  puts sb.exec("uname -a").stdout
end
```

要点：（F-020）

- `create` 接受块，块结束时沙箱释放。
- **网络与密钥以声明式散列表达**：`network: { allowed_hosts, allowed_ports }`、`secrets: [{ env, value, allowed_host }]`。
- `allowed_host` 让每个密钥绑定到一个目标域名——这正是「密钥不落 VM 且不可外带」的接口层保证。

## 七、五语言对照

| 维度 | TS | Rust | Python | Go | Ruby |
|---|---|---|---|---|---|
| 创建形态 | builder 链 | builder 链 | 类方法 | 函数 + 选项 | 块 + 声明式散列 |
| 运行时准备 | 隐式 | 隐式 | 隐式 | **显式 `EnsureRuntime`** | 隐式 |
| 清理方式 | `await using` | Drop / 显式 | 显式 | 显式 | 块结束 |
| 输出取值 | `stdout()` | `stdout()?` | `stdout_text` | `Stdout()` | `stdout` |
| 网络/密钥声明 | 由 builder | 由 builder | 由参数 | 由选项 | **显式散列** |

共性：**首次 `create()` 会拉取镜像，首次较慢，后续复用缓存**。（F-022）

## 八、从示例到规范的桥

读懂这五个片段后，值得接着看三件事：

1. 为什么 `ExecRequest` 不能覆盖执行限额，限额只能由 `Ready.exec_limits` 广告——见 [03 协议与 generation](../concepts/03-protocol-and-generations.md)（F-050）。
2. 为什么密钥要绑定 `allowed_host`，以及 `sbx/guest-state/` 与 `/.msb` 的关系——见 [05 受保护存储与凭据收敛](../concepts/05-protected-storage-and-secrets.md)（F-010、F-027）。
3. 为什么 SDK 与 CLI 版本可以不同——见 [06 SDK 面与双向兼容](../concepts/06-sdk-surface-and-compatibility.md)（F-037）。

## 九、复现边界

本篇没有记录任何执行输出、耗时或资源占用。若要得到可引用数据，需要在目标平台（macOS Apple Silicon / Linux+KVM / Windows+WHP）上按上述顺序实测，并明确记录「是否首次拉镜像」这一条件（F-006、F-007、F-022）。
