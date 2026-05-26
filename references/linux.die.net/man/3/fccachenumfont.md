---
title: fccachenumfont(3) - Linux man page
source: "https://linux.die.net/man/3/fccachenumfont"
---

# fccachenumfont(3) - Linux man page

## Name

FcCacheNumFont - Returns the number of fonts in cache.

## Synopsis

```
#include <fontconfig.h>

int FcCacheNumFont(const FcCache *  cache  );
 .fi
```

## Description

This returns the number of fonts which would be included in the return from FcCacheCopySet.

## Version

Fontconfig version 2.8.0