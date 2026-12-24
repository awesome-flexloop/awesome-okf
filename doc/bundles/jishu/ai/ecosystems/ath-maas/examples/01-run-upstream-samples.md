---
type: Example
title: 示例二：四条最小运行路径（按官方 README 整理，未实跑）
description: 从 Ovis、Meissonic、Pixelle-MCP、complex-mcp 的 README 摘出四条最小启动路径与一条 TextVerifier 打分教学伪代码，明确标注未在本包内实跑。
tags: [示例, ovis, meissonic, pixelle-mcp, complex-mcp, textverifier, 未实跑]
generated:
  by: doubao-main-agent
  at: "2026-12-23T16:00:00+08:00"
verified:
  by: process:seven-concepts-v
  at: "2026-12-23T16:00:00+08:00"
status: stable
stale_after: "2027-06-30"
sources:
  - id: facts
    resource: ../references/facts.md
  - id: inventory
    resource: ../references/source-inventory.md
---

# 示例二：四条最小运行路径

> ⚠️ **状态说明**：以下命令均**摘自官方 README 或由 README 公式改写**，本包编写时**未实机运行**（未下载权重、未构建镜像、未调用模型）。命令里的模型名、端口、参数以仓库当前版本为准；先用[示例一](00-navigate-and-read.md)固定 commit 再试。

## 路径 A：Ovis — 起一个本地 Web UI

**适合**：想最快看到 Ovis2.5 的对话/看图效果。

```powershell
git clone git@github.com:ATH-MaaS/Ovis.git
cd Ovis
git checkout e1916bf            # 本包快照 commit（P-21）

# README 标注的验证环境：Python 3.10 / Torch 2.4.0 / Transformers 4.51.3 / DeepSpeed 0.15.4
pip install -r requirements.txt
pip install -e .

# 启动 Web UI（README 原命令）
python ovis/serve/web_ui.py --model-path AIDC-AI/Ovis2.5-9B --port 8001
```

- **来源**：Ovis README（安装命令、环境版本、web_ui 命令）。[F-029、F-111]
- **仓库里还有**：`ovis/serve/infer_basic_demo.py`、`ovis/serve/infer_think_demo.py`（含 thinking mode 演示）、`ovis/train/train.py`（训练入口）。[F-111、F-112]
- **预期**：浏览器打开 `http://localhost:8001` 看到 Web UI。**本包未验证**。
- **成本**：需要下载 Ovis2.5-9B 权重（显存需求按 Hugging Face 模型卡）；只想试小模型可换 `AIDC-AI/Ovis2.5-2B`（模型名来自 README 模型表）。[F-025]

## 路径 B：Meissonic — 一条命令出一张图

**适合**：验证“低显存 1024² 文生图”的可行性。

```powershell
git clone git@github.com:ATH-MaaS/Meissonic.git
cd Meissonic
git checkout 67e2538             # P-19

# README 给出的推理命令
python inference.py --input_text "a red apple on a white plate" --output_dir ./output
```

- **来源**：Meissonic README。[F-047]
- **预期**：`./output` 下出现生成的图片。**本包未验证**。
- **注意**：README 自述最低 8GB 显存可运行；具体依赖安装步骤请按仓库 README 的安装段执行（本页不转抄未核对的依赖清单）。[F-046]

## 路径 C：Pixelle-MCP — 零配置体验工作流转 MCP

**适合**：想看“一个工作流 JSON 如何变成 MCP 工具”。

```powershell
# 方式 1：无需克隆，直接 uvx（README 推荐“零配置启动”）
uvx pixelle@latest

# 方式 2：pip 安装后启动
pip install -U pixelle
pixelle

# 方式 3：源码运行
git clone git@github.com:ATH-MaaS/Pixelle-MCP.git
cd Pixelle-MCP
uv run pixelle

# 方式 4：Docker
docker compose up -d
```

- **来源**：Pixelle-MCP README。[F-099]
- **预期**：启动后进入配置向导，选择执行引擎（本地 ComfyUI / RunningHub）与 LLM 配置。[F-097]
- **看点**：仓库 `workflows/` 下有 **22 个 JSON 工作流**，可作为“Workflow-as-MCP Tool”的现成样例。[F-098]
- **未验证**：本包未运行 `uvx`/`pip`，也未连本地 ComfyUI 或 RunningHub。

## 路径 D：complex-mcp — 用 Docker 起沙箱并跑 benchmark

**适合**：想评测一个模型在“多个有状态工具沙箱”里的表现。

```powershell
git clone git@github.com:ATH-MaaS/complex-mcp.git
cd complex-mcp
git checkout 7c01f92             # P-08

# README 的构建与启动命令（端口映射：8000-8007 与 9000-9006）
docker build -t complexmcp:latest .
docker run -d --name complexmcp -p 8000-8007:8000-8007 -p 9000-9006:9000-9006 complexmcp:latest

# 跑 benchmark（general.yaml 为全量配置；config 目录里还有 light.yaml）
python run_benchmark.py --tool-config config/general.yaml --model <model>
```

> `docker run` 的完整参数（卷挂载、环境变量等）以 README 原文为准；上面只保留了本包核实过的镜像名与端口映射。[F-080]

- **来源**：complex-mcp README。[F-080]
- **结构**：`servers/` 8 个无状态服务 + `software/` 7 个 `Light*` 有状态沙箱；脚本统计 330 处工具装饰器。[F-078、F-079]
- **未验证**：本包未构建镜像、未运行 benchmark。

## 教学片段：按 TextVerifier 公式手算一个字的 error_score

TextVerifier 的 README 给出打分逻辑（不是可调用 API，下面是根据公式改写的**教学伪代码**）：[F-056]

```python
import math

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)

def render_error_score(image_embedding, char_prototypes):
    """char_prototypes: 该字符的 10 个视觉原型向量（10 个 learned visual prototypes）"""
    return 1.0 - max(cosine(image_embedding, p) for p in char_prototypes)

# 阈值随原型资源一起发布；读不到字符原型时，仓库约定标为 unscored，而不是猜
def is_render_error(image_embedding, char_prototypes, threshold):
    if not char_prototypes:
        return None           # unscored
    return render_error_score(image_embedding, char_prototypes) > threshold
```

- **怎么读**：`error_score` 越小，说明字形越接近该字符的某个“正常原型”；大于阈值即判为渲染错误。[F-056]
- **真正的调用入口**：看 `textverifier/inference.py`、`textverifier/evaluate.py`，以及 HF 模型 `ATH-MaaS/TextVerifier-CJK-CLIP` 的资源文件（含原型与阈值）。[F-055、F-057]
- **未验证**：未加载权重、未跑 `inference.py`；上面代码仅用于理解公式。

## 四条路径的共同前提

| 项 | 说明 |
|---|---|
| 网络 | 需要能访问 GitHub 与 Hugging Face / 模型源 |
| 固定版本 | 先 checkout 到[信源台账](../references/source-inventory.md)登记的 commit |
| 资源 | 模型权重与 GPU 显存按各模型卡说明；本包不提供硬件保证 |
| 许可 | 逐仓看 LICENSE；`TeEFusion` 为 CC BY-NC 4.0，其他多为 Apache / MIT；10 个仓库无 LICENSE 文件需谨慎。[F-013、F-014] |

## 相关概念

- [示例一：定位与固定快照](00-navigate-and-read.md)
- [多模态理解与嵌入](../concepts/02-multimodal-understanding.md)
- [生成、对齐与文字渲染](../concepts/03-generation-and-alignment.md)
- [Pixelle 应用栈](../concepts/05-pixelle-aigc-stack.md)