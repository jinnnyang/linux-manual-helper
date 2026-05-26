---
title: "fccachesubdir(3): Return i'th subdirectory - Linux man page"
source: "https://linux.die.net/man/3/fccachesubdir"
---

# fccachesubdir(3) - Linux man page

## Name

FcCacheSubdir - Return the i'th subdirectory.

## Synopsis

```
#include <fontconfig.h>

const FcChar8 * FcCacheSubdir(const FcCache *  cache  );
(int  i  );
 .fi
```

## Description

The set of subdirectories stored in a cache file are indexed by this function, *i* should range from 0 to *n* -1, where *n* is the return value from FcCacheNumSubdir.

## Version

Fontconfig version 2.8.0