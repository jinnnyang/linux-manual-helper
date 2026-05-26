---
title: "fcconfigbuildfonts(3): Build font database - Linux man page"
source: "https://linux.die.net/man/3/fcconfigbuildfonts"
---

# fcconfigbuildfonts(3) - Linux man page

## Name

FcConfigBuildFonts - Build font database

## Synopsis

```
#include <fontconfig.h>

FcBool FcConfigBuildFonts(FcConfig *  config  );
 .fi
```

## Description

Builds the set of available fonts for the given configuration. Note that any changes to the configuration after this call have indeterminate effects. Returns FcFalse if this operation runs out of memory. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0