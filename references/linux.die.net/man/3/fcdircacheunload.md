---
title: "fcdircacheunload(3): unload cache file - Linux man page"
source: "https://linux.die.net/man/3/fcdircacheunload"
---

# fcdircacheunload(3) - Linux man page

## Name

FcDirCacheUnload - unload a cache file

## Synopsis

```
#include <fontconfig.h>

void FcDirCacheUnload(FcCache *  cache  );
 .fi
```

## Description

This function dereferences *cache* . When no other references to it remain, all memory associated with the cache will be freed.

## Version

Fontconfig version 2.8.0