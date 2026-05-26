---
title: fcinitbringuptodate(3) - Linux man page
source: "https://linux.die.net/man/3/fcinitbringuptodate"
---

# fcinitbringuptodate(3) - Linux man page

## Name

FcInitBringUptoDate - reload configuration files if needed

## Synopsis

```
#include <fontconfig.h>

FcBool FcInitBringUptoDate(void);
 .fi
```

## Description

Checks the rescan interval in the default configuration, checking the configuration if the interval has passed and reloading the configuration if when any changes are detected. Returns FcFalse if the configuration cannot be reloaded (see FcInitReinitialize). Otherwise returns FcTrue.

## Version

Fontconfig version 2.8.0