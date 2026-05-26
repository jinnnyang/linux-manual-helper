---
title: wngroups(7) - Linux man page
source: "https://linux.die.net/man/7/wngroups"
---

# wngroups(7) - Linux man page

## Name

wngroups - discussion of WordNet search code to group similar verb senses

## Description

Some similar senses of verbs have been grouped by the lexicographers. This grouping is done statically in the lexicographer source files using the semantic *pointer_symbol* **$** . Transitivity is used to combine groups of overlapping senses into the largest sense groups possible.

## Notes

Coverage of verb groups is incomplete.

## ENVIRONMENT VARIABLES (UNIX)

**WNHOME**

Base directory for WordNet. Default is **/usr/local/WordNet-3.0** .

**WNSEARCHDIR**

Directory in which the WordNet database has been installed. Default is **WNHOME/dict** .

## REGISTRY (WINDOWS)

**HKEY_LOCAL_MACHINE\SOFTWARE\WordNet\3.0\WNHome**

Base directory for WordNet. Default is **C:\Program Files\WordNet\3.0** .

## Files

**sentidx.vrb**

verb sense keys and sentence frame numbers

**sents.vrb**

example sentence frames

## See Also

**[wn](https://linux.die.net/man/1/wn)** (1), **[wnb](https://linux.die.net/man/1/wnb)** (1), **[senseidx](https://linux.die.net/man/5/senseidx)** (5), **[wnsearch](https://linux.die.net/man/3/wnsearch)** (3), **[wndb](https://linux.die.net/man/5/wndb)** (5), **[wnintro](https://linux.die.net/man/7/wnintro)** (7).