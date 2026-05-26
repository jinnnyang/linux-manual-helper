---
title: label(3) - Linux man page
source: "https://linux.die.net/man/3/label"
---

# label(3) - Linux man page

## Name

**LABEL** , GENPAT Package

## Synopsys

```
LABEL ("ident");
```

## Parameters

*ident*

label to be put on the current pattern (last modified using INIT or AFFECT)

## Description

Set *ident* as the label of the current pattern.

## Example

```
LABEL ("foo");
```

## Warning

The LABEL fonction from the 1.9 release doesn't have the same behaviour.

## See Also

**[genpat](https://linux.die.net/man/1/genpat)** (1), **[pat](https://linux.die.net/man/5/pat)** (5), **[affect](https://linux.die.net/man/3/affect)** (3)