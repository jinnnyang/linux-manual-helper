---
title: "fcfontsetadd(3): Add to font set - Linux man page"
source: "https://linux.die.net/man/3/fcfontsetadd"
---

# fcfontsetadd(3) - Linux man page

## Name

FcFontSetAdd - Add to a font set

## Synopsis

```
#include <fontconfig.h>

FcBool FcFontSetAdd(FcFontSet *  s  );
(FcPattern *  font  );
 .fi
```

## Description

Adds a pattern to a font set. Note that the pattern is not copied before being inserted into the set. Returns FcFalse if the pattern cannot be inserted into the set (due to allocation failure). Otherwise returns FcTrue.

## Version

Fontconfig version 2.8.0