---
title: "fcconfiggetfontdirs(3): font directories - Linux man page"
source: "https://linux.die.net/man/3/fcconfiggetfontdirs"
---

# fcconfiggetfontdirs(3) - Linux man page

## Name

FcConfigGetFontDirs - Get font directories

## Synopsis

```
#include <fontconfig.h>

FcStrList * FcConfigGetFontDirs(FcConfig *  config  );
 .fi
```

## Description

Returns the list of font directories in *config* . This includes the configured font directories along with any directories below those in the filesystem. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0