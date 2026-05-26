---
title: "fcdircacheloadfile(3): load cache file - Linux man page"
source: "https://linux.die.net/man/3/fcdircacheloadfile"
---

# fcdircacheloadfile(3) - Linux man page

## Name

FcDirCacheLoadFile - load a cache file

## Synopsis

```
#include <fontconfig.h>

FcCache * FcDirCacheLoadFile(const FcChar8 *  cache_file  );
(struct stat *  file_stat  );
 .fi
```

## Description

This function loads a directory cache from *cache_file* . If *file_stat* is non-NULL, it will be filled with the results of **[stat](https://linux.die.net/man/2/stat)** (2) on the cache file.

## Version

Fontconfig version 2.8.0