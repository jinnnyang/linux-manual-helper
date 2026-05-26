---
title: "fcconfiggetconfigdirs(3): config directories - Linux man page"
source: "https://linux.die.net/man/3/fcconfiggetconfigdirs"
---

# fcconfiggetconfigdirs(3) - Linux man page

## Name

FcConfigGetConfigDirs - Get config directories

## Synopsis

```
#include <fontconfig.h>

FcStrList * FcConfigGetConfigDirs(FcConfig *  config  );
 .fi
```

## Description

Returns the list of font directories specified in the configuration files for *config* . Does not include any subdirectories. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0