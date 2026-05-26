---
title: "rkenlarge(3): enlarge reading of current clause - Linux man page"
source: "https://linux.die.net/man/3/rkenlarge"
---

# rkenlarge(3) - Linux man page

## Name

`RkEnlarge` - enlarge the reading of the current clause

## Synopsis

```
#include <canna/RK.h>
int RkEnlarge(cxnum)
int cxnum;
```

## Description

*RkEnlarge* enlarges the reading of the current clause. It does nothing when the reading exceeds a limit length.

## Return Value

This function returns the number of clauses derived by conversion.