---
title: "fcconfigdestroy(3): Destroy config - Linux man page"
source: "https://linux.die.net/man/3/fcconfigdestroy"
---

# fcconfigdestroy(3) - Linux man page

## Name

FcConfigDestroy - Destroy a configuration

## Synopsis

```
#include <fontconfig.h>

void FcConfigDestroy(FcConfig *  config  );
 .fi
```

## Description

Decrements the config reference count. If all references are gone, destroys the configuration and any data associated with it. Note that calling this function with the return from FcConfigGetCurrent will cause a new configuration to be created for use as current configuration.

## Version

Fontconfig version 2.8.0