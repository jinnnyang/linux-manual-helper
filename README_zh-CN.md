# Linux 命令手册助手 (`linux-manual-helper`)

这是一个高性能、节省 Token 的 **三级认知框架 (3-tiered cognitive framework)**，专为基于大语言模型（LLM）的自主编程 Agent（如 Antigravity）设计，用于 Linux 命令和手册的按需查询。

本项目旨在让 Agent 在无需引入海量上下文（避免 Context Bloat）的前提下，具备即时检索 Linux 命令参考和权威手册的能力，从而确保执行复杂命令行任务时的绝对正确性。

---

## 🌟 核心理念：三级认知框架

为了在最大化命令执行正确性的同时，将 Token 消耗和上下文空间占用降到最低，本工具将文档检索划分为了三个级别：

```mermaid
graph TD
    A[需要执行或验证某条命令] --> B{是否是简单且已知的命令?<br>例如 cd, mkdir}
    B -- 是 --> C["Level 0: 直觉感知 (Tier 0)<br>(直接使用 LLM 自带的常识，无需检索)"]
    B -- 否 --> D{需要场景示例<br>还是完整参数细节?}
    D -- 场景示例/速查表 --> E["Level 1: 简明摘要 (Tier 1)<br>(通过 fetch.py 从 cheat.sh 获取)"]
    D -- 权威完整参数 --> F["Level 2: 完整本地手册 (Tier 2)<br>(通过 fetch.py 从 references 检索本地手册)"]
```

1. **Tier 0：直觉感知（无需检索）**
   * **适用场景**：极其简单、标准的常用命令（如 `mkdir`、`cd`、`pwd`、`ls`）。
   * **操作**：直接依赖 Agent 预训练的模型知识进行编写，不浪费任何时间和上下文 Token。

2. **Tier 1：简明摘要（场景化速查表）**
   * **适用场景**：需要日常高频用法、快速语法示例或典型命令组合时（例如 `tar`、`rsync`、`find` 的常见搭配）。
   * **操作**：通过脚本工具从 `cheat.sh` 快速抓取轻量级的场景化速查表。

3. **Tier 2：完整本地手册（权威参考书）**
   * **适用场景**：复杂的参数校验、排查特定操作系统特有的选项，或确认容易混淆的偏门参数时。
   * **操作**：直接检索 `references/` 目录下的离线权威 Linux 手册（Man Pages）。

---

## 📂 项目结构

项目整体文件组织如下：

```
skills-improve/
├── linux_manual_helper/
│   ├── SKILL.md                 # 核心 Agent 技能定义与执行指南
│   ├── scripts/
│   │   └── fetch.py             # 核心 CLI 检索工具（支持 Tier 1 和 Tier 2 查询）
│   ├── references/              # 离线权威手册存档（如 linux.die.net 镜像）
│   └── evals/
│       └── evals.json           # 评估基准套件，包含标准的测试用例
├── README.md                    # 英文版项目文档
└── README_zh-CN.md              # 中文版项目文档（本文件）
```

---

## 🚀 快速上手

### 1. 环境依赖
* **Python 3.8+**
* **uv**（推荐使用的 Python 包管理器）

### 2. 检索命令示例
运行 `fetch.py` 检索脚本，即可通过 Tier 1 或 Tier 2 查询目标命令：

```bash
# 查询 Tier 1：轻量级速查表 / 场景示例 (通过 cheat.sh)
uv run linux_manual_helper/scripts/fetch.py tar --tier 1

# 查询 Tier 2：权威完整本地手册 (检索 references/ 目录)
uv run linux_manual_helper/scripts/fetch.py ssh_config --tier 2
```

---

## 🛠️ 工作原理

检索工具 `fetch.py` 采用了非常高效的设计：
* **Tier 1**：发起快速且轻量的 HTTP 请求至 `https://cheat.sh/<command>?T`。
* **Tier 2**：在本地 `references/` 目录下进行双阶段搜索：
  1. **优化直探 (Optimized Direct Probe)**：根据常用的 Man Page 分区结构（1-8分区），在 `references/linux.die.net/man/<section>/` 进行直接路径命中尝试，时间复杂度为 $O(1)$。
  2. **后备递归搜索 (Fallback Recursive Search)**：若直探失败，再通过目录遍历进行全面搜索，确保兼容非标准布局。

---

## 🧪 评测套件

`evals/evals.json` 中配置了标准的评测用例，用于验证 Agent 在本框架下的表现。包含以下高难度任务：
* 使用自定义 `tar` 命令进行打包，排除 `.DS_Store` 并剥离前两层级目录（验证 `--exclude` 和 `--strip-components`）。
* 配置全局/局部的 `ssh_config` 保持连接心跳（验证 `ServerAliveInterval` 和 `ServerAliveCountMax`）。

---

## ⚠️ 跨平台注意事项

> [!WARNING]
> **Windows 主机环境警示**
>
> 如果 Agent 运行在 **Windows 宿主机** 上，默认的命令行执行环境为 Windows PowerShell/CMD。
> 尽管你可以通过本工具查找 Linux 手册，**请勿直接在 Windows 宿主机上执行 Linux 特有的命令语法**（除非处于 WSL 宿主或远程 Linux 容器内）。在执行任何命令前，请务必先验证当前的 Shell 运行环境！
