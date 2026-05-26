---
title: "fcfontsetlist(3): fonts from set of font sets - Linux man page"
source: "https://linux.die.net/man/3/fcfontsetlist"
---

# fcfontsetlist(3) - Linux man page

## Name

FcFontSetList - List fonts from a set of font sets

## Synopsis

```
#include <fontconfig.h>

FcFontSet * FcFontSetList(FcConfig *  config  );
(FcFontSet **  sets  );
(int  nsets  );
(FcPattern *  pattern  );
(FcObjectSet *  object_set  );
 .fi
```

## Description

Selects fonts matching *pattern* from *sets* , creates patterns from those fonts containing only the objects in *object_set* and returns the set of unique such patterns. If *config* is NULL, the default configuration is checked to be up to date, and used.

## Version

Fontconfig version 2.8.0