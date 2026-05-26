# Linux Manual Helper (`linux-manual-helper`)

A high-performance, token-efficient, **3-tiered cognitive framework** for Linux command and manual lookup, specifically designed for LLM-based autonomous coding agents (like Antigravity).

This repository equips the agent with on-demand access to command references and authoritative manual pages without bloating its context window, ensuring absolute execution accuracy for complex command sequences.

---

## 🌟 Core Concept: 3-Tiered Cognitive Framework

To maximize execution correctness while minimizing token costs and context bloat, documentation lookup is partitioned into three hierarchical tiers:

```mermaid
graph TD
    A[Need to run/verify a command] --> B{Is it simple & well-known?<br>e.g., cd, mkdir}
    B -- Yes --> C["Tier 0: Intuition<br>(Use existing LLM knowledge immediately)"]
    B -- No --> D{Need scenario examples<br>or full syntax?}
    D -- Scenario/Cheatsheet --> E["Tier 1: TLDR Summary<br>(Fetch from cheat.sh via fetch.py)"]
    D -- Full Flag Details --> F["Tier 2: Full Local Manual<br>(Search local references via fetch.py)"]
```

1. **Tier 0: Intuition (No Lookup)**
   * **When to use:** Trivial, standard commands (e.g., `mkdir`, `cd`, `pwd`, `ls`).
   * **Action:** Rely directly on pre-trained knowledge to avoid wasting time and context tokens.

2. **Tier 1: TLDR Summary (Scenario-Based Cheatsheets)**
   * **When to use:** Common usages, quick syntaxes, or typical command combinations (e.g., everyday usage of `tar`, `rsync`, `find`).
   * **Action:** Retrieve lightweight cheat sheets from `cheat.sh` via the fetch utility.

3. **Tier 2: Full Local Manual (Authoritative Reference)**
   * **When to use:** Complex parameter validation, checking specific OS-specific options, or verifying tricky flags.
   * **Action:** Query the authoritative, offline local manual pages under the `references/` directory.

---

## 📂 Repository Structure

The project structure is organized as follows:

```
skills-improve/
├── linux_manual_helper/
│   ├── SKILL.md                 # Main agent skill definition and instructions
│   ├── scripts/
│   │   └── fetch.py             # Main CLI tool for Tiers 1 and 2 querying
│   ├── references/              # Offline reference manual storage (e.g., linux.die.net)
│   └── evals/
│       └── evals.json           # Evaluation benchmark containing standard test cases
├── README.md                    # English documentation (This file)
└── README_zh-CN.md              # Chinese translation of the documentation
```

---

## 🚀 Quick Start

### 1. Requirements
* **Python 3.8+**
* **uv** (Recommended Python package manager)

### 2. Querying Commands
You can run the helper script `fetch.py` to query commands using either Tier 1 or Tier 2.

```bash
# Query Tier 1: Lightweight TLDR / Scenario Examples (via cheat.sh)
uv run linux_manual_helper/scripts/fetch.py tar --tier 1

# Query Tier 2: Authoritative Full Local Manual (via references/ directory)
uv run linux_manual_helper/scripts/fetch.py ssh_config --tier 2
```

---

## 🛠️ How it Works

The utility `fetch.py` handles lookups efficiently:
* **Tier 1**: Makes a fast, lightweight HTTP request to `https://cheat.sh/<command>?T`.
* **Tier 2**: Uses a dual-stage search under the local `references/` directory:
  1. **Optimized Direct Probe**: Performs direct structural path checks in `references/linux.die.net/man/<section>/` for O(1) resolution speeds.
  2. **Fallback Recursive Search**: Walks the directory recursively if a command exists in a non-standard location.

---

## 🧪 Evaluation Suite

The `evals/evals.json` file contains standard benchmarks for verifying agent capabilities under this framework, featuring complex tasks such as:
* Custom `tar` archiving with exclusions (`--exclude`) and path stripping (`--strip-components`).
* Global and local `ssh_config` configurations for connection keep-alives (`ServerAliveInterval`, `ServerAliveCountMax`).

---

## ⚠️ Cross-Platform Warning

> [!WARNING]
> **Windows Environment Alert**
>
> If you are running the agent on a **Windows host**, the command execution environment defaults to Windows PowerShell/CMD.
> While you can look up Linux manuals using this skill, **do not execute Linux-specific syntax directly on Windows** without WSL (Windows Subsystem for Linux) or a remote Linux session. Always verify your current shell environment before executing commands!
