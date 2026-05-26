---
title: "fcdircacheload(3): load directory cache - Linux man page"
source: "https://linux.die.net/man/3/fcdircacheload"
---

# fcdircacheload(3) - Linux man page

## Name

FcDirCacheLoad - load a directory cache

## Synopsis

```
#include <fontconfig.h>

FcCache * FcDirCacheLoad(const FcChar8 *  dir  );
(FcConfig *  config  );
(FcChar8 **  cache_file  );
 .fi
```

## Description

Loads the cache related to *dir* . If no cache file exists, returns NULL. The name of the cache file is returned in *cache_file* , unless that is NULL. See also FcDirCacheRead.

## Version

Fontconfig version 2.8.0