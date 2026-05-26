---
title: fcconfigreference(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfigreference"
---

# fcconfigreference(3) - Linux man page

## Name

FcConfigReference - Increment config reference count

## Synopsis

```
#include <fontconfig.h>

FcConfig * FcConfigReference(FcConfig *  config  );
 .fi
```

## Description

Add another reference to *config* . Configs are freed only when the reference count reaches zero. If *config* is NULL, the current configuration is used. In that case this function will be similar to FcConfigGetCurrent() except that it increments the reference count before returning and the user is responsible for destroying the configuration when not needed anymore.

## Version

Fontconfig version 2.8.0