---
title: fcdirscan(3) - Linux man page
source: "https://linux.die.net/man/3/fcdirscan"
---

# fcdirscan(3) - Linux man page

## Name

FcDirScan - scan a font directory without caching it

## Synopsis

```
#include <fontconfig.h>

FcBool FcDirScan(FcFontSet *  set  );
(FcStrSet *  dirs  );
(FcFileCache *  cache  );
(FcBlanks *  blanks  );
(const FcChar8 *  dir  );
(FcBool   force  );
 .fi
```

## Description

If *cache* is not zero or if *force* is FcFalse, this function currently returns FcFalse. Otherwise, it scans an entire directory and adds all fonts found to *set* . Any subdirectories found are added to *dirs* . Calling this function does not create any cache files. Use FcDirCacheRead() if caching is desired.

## Version

Fontconfig version 2.8.0

## Referenced By

**[fc-scan](https://linux.die.net/man/1/fc-scan)** (1)