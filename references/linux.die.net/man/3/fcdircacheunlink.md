---
title: fcdircacheunlink(3) - Linux man page
source: "https://linux.die.net/man/3/fcdircacheunlink"
---

# fcdircacheunlink(3) - Linux man page

## Name

FcDirCacheUnlink - Remove all caches related to dir

## Synopsis

```
#include <fontconfig.h>

FcBool FcDirCacheUnlink(const FcChar8 *  dir  );
(FcConfig *  config  );
 .fi
```

## Description

Scans the cache directories in *config* , removing any instances of the cache file for *dir* . Returns FcFalse when some internal error occurs (out of memory, etc). Errors actually unlinking any files are ignored.

## Version

Fontconfig version 2.8.0