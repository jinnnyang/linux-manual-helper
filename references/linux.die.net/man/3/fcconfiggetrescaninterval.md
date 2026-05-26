---
title: fcconfiggetrescaninterval(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfiggetrescaninterval"
---

# fcconfiggetrescaninterval(3) - Linux man page

## Name

FcConfigGetRescanInterval - Get config rescan interval

## Synopsis

```
#include <fontconfig.h>

int FcConfigGetRescanInterval(FcConfig *  config  );
 .fi
```

## Description

Returns the interval between automatic checks of the configuration (in seconds) specified in *config* . The configuration is checked during a call to FcFontList when this interval has passed since the last check. An interval setting of zero disables automatic checks. If *config* is NULL, the current configuration is used.

## Version

Fontconfig version 2.8.0