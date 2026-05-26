---
title: fcfontrenderprepare(3) - Linux man page
source: "https://linux.die.net/man/3/fcfontrenderprepare"
---

# fcfontrenderprepare(3) - Linux man page

## Name

FcFontRenderPrepare - Prepare pattern for loading font file

## Synopsis

```
#include <fontconfig.h>

FcPattern * FcFontRenderPrepare(FcConfig *  config  );
(FcPattern *  pat  );
(FcPattern *  font  );
 .fi
```

## Description

Creates a new pattern consisting of elements of *font* not appearing in *pat* , elements of *pat* not appearing in *font* and the best matching value from *pat* for elements appearing in both. The result is passed to FcConfigSubstituteWithPat with *kind* FcMatchFont and then returned.

## Version

Fontconfig version 2.8.0