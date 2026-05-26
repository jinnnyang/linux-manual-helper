---
title: "fcconfigsetcurrent(3): Set config as default - Linux man page"
source: "https://linux.die.net/man/3/fcconfigsetcurrent"
---

# fcconfigsetcurrent(3) - Linux man page

## Name

FcConfigSetCurrent - Set configuration as default

## Synopsis

```
#include <fontconfig.h>

FcBool FcConfigSetCurrent(FcConfig *  config  );
 .fi
```

## Description

Sets the current default configuration to *config* . Implicitly calls FcConfigBuildFonts if necessary, returning FcFalse if that call fails.

## Version

Fontconfig version 2.8.0