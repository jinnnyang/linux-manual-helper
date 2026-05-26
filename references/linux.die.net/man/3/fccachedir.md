---
title: "fccachedir(3): Return directory of cache - Linux man page"
source: "https://linux.die.net/man/3/fccachedir"
---

# fccachedir(3) - Linux man page

## Name

FcCacheDir - Return directory of cache

## Synopsis

```
#include <fontconfig.h>

const FcChar8 * FcCacheDir(const FcCache *  cache  );
 .fi
```

## Description

This function returns the directory from which the cache was constructed.

## Version

Fontconfig version 2.8.0