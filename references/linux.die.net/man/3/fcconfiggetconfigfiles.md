---
title: "fcconfiggetconfigfiles(3): config files - Linux man page"
source: "https://linux.die.net/man/3/fcconfiggetconfigfiles"
---

# fcconfiggetconfigfiles(3) - Linux man page

## Name

FcConfigGetConfigFiles - Get config files

## Synopsis

```
#include <fontconfig.h>

FcStrList * FcConfigGetConfigFiles(FcConfig *  config  );
 .fi
```

## Description

Returns the list of known configuration files used to generate *config* . If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0