---
title: fcconfiggetcachedirs(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfiggetcachedirs"
---

# fcconfiggetcachedirs(3) - Linux man page

## Name

FcConfigGetCacheDirs - return the list of directories searched for cache files

## Synopsis

```
#include <fontconfig.h>

FcStrList * FcConfigGetCacheDirs(FcConfig *  config  );
 .fi
```

## Description

**FcConfigGetCacheDirs** returns a string list containing all of the directories that fontconfig will search when attempting to load a cache file for a font directory. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0