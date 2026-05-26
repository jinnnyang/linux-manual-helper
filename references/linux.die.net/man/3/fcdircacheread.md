---
title: fcdircacheread(3) - Linux man page
source: "https://linux.die.net/man/3/fcdircacheread"
---

# fcdircacheread(3) - Linux man page

## Name

FcDirCacheRead - read or construct a directory cache

## Synopsis

```
#include <fontconfig.h>

FcCache * FcDirCacheRead(const FcChar8 *  dir  );
(FcBool   force  );
(FcConfig *  config  );
 .fi
```

## Description

This returns a cache for *dir* . If *force* is FcFalse, then an existing, valid cache file will be used. Otherwise, a new cache will be created by scanning the directory and that returned.

## Version

Fontconfig version 2.8.0