---
title: fcfontsetmatch(3) - Linux man page
source: "https://linux.die.net/man/3/fcfontsetmatch"
---

# fcfontsetmatch(3) - Linux man page

## Name

FcFontSetMatch - Return the best font from a set of font sets

## Synopsis

```
#include <fontconfig.h>

FcPattern * FcFontSetMatch(FcConfig *  config  );
(FcFontSet **  sets  );
(int  nsets  );
(FcPattern *  pattern  );
(FcResult *  result  );
 .fi
```

## Description

Finds the font in *sets* most closely matching *pattern* and returns the result of **FcFontRenderPrepare** for that font and the provided pattern. This function should be called only after **FcConfigSubstitute** and **FcDefaultSubstitute** have been called for *pattern* ; otherwise the results will not be correct. If *config* is NULL, the current configuration is used. Returns NULL if an error occurs during this process.

## Version

Fontconfig version 2.8.0