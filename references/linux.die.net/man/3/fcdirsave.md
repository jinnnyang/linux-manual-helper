---
title: fcdirsave(3) - Linux man page
source: "https://linux.die.net/man/3/fcdirsave"
---

# fcdirsave(3) - Linux man page

## Name

FcDirSave - DEPRECATED: formerly used to save a directory cache

## Synopsis

```
#include <fontconfig.h>

FcBool FcDirSave(FcFontSet *  set  );
(FcStrSet *  dirs  );
(const FcChar8 *  dir  );
 .fi
```

## Description

This function now does nothing aside from returning FcFalse. It used to creates the per-directory cache file for *dir* and populates it with the fonts in *set* and subdirectories in *dirs* . All of this functionality is now automatically managed by FcDirCacheLoad and FcDirCacheRead.

## Version

Fontconfig version 2.8.0