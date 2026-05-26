---
title: "fcdircachevalid(3): check directory cache - Linux man page"
source: "https://linux.die.net/man/3/fcdircachevalid"
---

# fcdircachevalid(3) - Linux man page

## Name

FcDirCacheValid - check directory cache

## Synopsis

```
#include <fontconfig.h>

FcBool FcDirCacheValid(const FcChar8 *  dir  );
 .fi
```

## Description

Returns FcTrue if *dir* has an associated valid cache file, else returns FcFalse

## Version

Fontconfig version 2.8.0