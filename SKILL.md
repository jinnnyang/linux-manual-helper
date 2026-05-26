---
name: linux-manual-helper
description: >-
  Provides a 3-tiered cognitive framework for Linux command lookup. Make sure to trigger this skill whenever the user asks to write, run, or troubleshoot complex Linux shell commands, shell scripts, or command-line parameters (e.g. bash, tar, find, rsync, awk). Proactively check syntax using this skill before executing any command you are not 100% confident about, to ensure execution correctness without bloating your context window.
---

# Linux Manual Helper

## Overview
This skill equips the Antigravity Agent with a 3-tiered cognitive framework to lookup Linux command references on-demand. By partitioning documentation access into "Intuition" (Tier 0), "TLDR Summary" (Tier 1), and "Full Local Manual" (Tier 2), the agent minimizes context window bloat while maintaining absolute command execution reliability.

## Dependencies
None.

## Quick Start
To lookup a command syntax when you are not 100% confident:
```bash
# Get quick examples and common usages (Tier 1)
uv run <SKILL_DIR>/scripts/fetch.py <command> --tier 1

# Get the authoritative full local manual (Tier 2)
uv run <SKILL_DIR>/scripts/fetch.py <command> --tier 2
```

## Command Discovery & Indexing
If you are unsure of the exact command name or want to browse available local commands under this skill, you can directly read or search the alphabetical index files using standard file viewing or grep tools:
- **Main Index**: `<SKILL_DIR>/references/linux.die.net/man/index.md`
- **Alphabetical Catalogs**: `<SKILL_DIR>/references/linux.die.net/man/[a-z].md` (e.g., `<SKILL_DIR>/references/linux.die.net/man/a.md` for commands starting with 'a')

## Execution Context (Cross-Platform Warning)
> [!WARNING]
> Since the user's host OS is Windows, you (the agent) operate in a Windows/PowerShell environment by default. If you look up a Linux manual, do NOT attempt to run Linux-specific syntax directly on the Windows host (without WSL or a remote Linux session). Always verify if you are operating inside a WSL environment or a remote Linux container before executing Linux commands.

## Utility Scripts
This skill provides a helper script `scripts/fetch.py` to retrieve the references.

### fetch.py
Queries the Linux manual or lightweight guides based on the selected tier.

```bash
uv run scripts/fetch.py <command> --tier {1,2}
```

- `<command>`: The name of the target Linux command (e.g. `tar`, `rsync`).
- `--tier 1`: Fetches lightweight, scenario-based usage guides from cheat.sh.
- `--tier 2`: Performs a rapid local search under `references/` for the authoritative full manual and displays its content.

## Common Mistakes
1. **Skipping Tier 0**: Querying standard, trivial commands (like `cd` or `mkdir`) when they are already well-known. This wastes tokens.
2. **Confusing Tiers**: Using Tier 1 when a highly complex parameter validation or specific OS flag is required, leading to syntax failures.
3. **Retaining Manual in Long Dialogues**: Wasting context space by keeping the retrieved large manual in the prompt history after the command executes successfully. Once the syntax is verified, summarize the command and parameters used, then discard or compress the retrieved manual content in subsequent dialogue turns (refrain from repeating the raw manual text).
