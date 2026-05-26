---
title: "fcconfighome(3): return current home directory - Linux man page"
source: "https://linux.die.net/man/3/fcconfighome"
---

# fcconfighome(3) - Linux man page

## Name

FcConfigHome - return the current home directory.

## Synopsis

```
#include <fontconfig.h>

FcChar8 * FcConfigHome(void);
 .fi
```

## Description

Return the current user's home directory, if it is available, and if using it is enabled, and NULL otherwise. See also **FcConfigEnableHome** ).

## Version

Fontconfig version 2.8.0