---
title: "fcconfiggetblanks(3): config blanks - Linux man page"
source: "https://linux.die.net/man/3/fcconfiggetblanks"
---

# fcconfiggetblanks(3) - Linux man page

## Name

FcConfigGetBlanks - Get config blanks

## Synopsis

```
#include <fontconfig.h>

FcBlanks * FcConfigGetBlanks(FcConfig *  config  );
 .fi
```

## Description

Returns the FcBlanks object associated with the given configuration, if no blanks were present in the configuration, this function will return 0. The returned FcBlanks object if not NULL, is valid as long as the owning FcConfig is alive. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0