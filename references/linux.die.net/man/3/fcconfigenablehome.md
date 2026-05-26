---
title: fcconfigenablehome(3) - Linux man page
source: "https://linux.die.net/man/3/fcconfigenablehome"
---

# fcconfigenablehome(3) - Linux man page

## Name

FcConfigEnableHome - controls use of the home directory.

## Synopsis

```
#include <fontconfig.h>

FcBol FcConfigEnableHome(FcBool   enable  );
 .fi
```

## Description

If *enable* is FcTrue, then Fontconfig will use various files which are specified relative to the user's home directory (using the ~ notation in the configuration). When *enable* is FcFalse, then all use of the home directory in these contexts will be disabled. The previous setting of the value is returned.

## Version

Fontconfig version 2.8.0