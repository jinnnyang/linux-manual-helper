---
title: "rkshorten(3): shorten reading of current clause - Linux man page"
source: "https://linux.die.net/man/3/rkshorten"
---

# rkshorten(3) - Linux man page

## Name

`RkShorten` - shorten the reading of the current clause

## Synopsis

```
#include <canna/RK.h>
int RkShorten(cxnum)
int cxnum;
```

## Description

*RkShorten* shortens the reading of the current clause. It does nothing when the reading length is reduced to 0.

## Return Value

This function returns the number of clauses after the change.