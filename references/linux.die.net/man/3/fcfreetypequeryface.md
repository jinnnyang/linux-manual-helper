---
title: fcfreetypequeryface(3) - Linux man page
source: "https://linux.die.net/man/3/fcfreetypequeryface"
---

# fcfreetypequeryface(3) - Linux man page

## Name

FcFreeTypeQueryFace - compute pattern from FT_Face

## Synopsis

```
#include <fontconfig.h>
#include <fcfreetype.h>

FcPattern * FcFreeTypeQueryFace(const FT_Face   face  );
(const FcChar8 *  file  );
(int   id  );
(FcBlanks *  blanks  );
 .fi
```

## Description

Constructs a pattern representing 'face'. 'file' and 'id' are used solely as data for pattern elements (FC_FILE, FC_INDEX and sometimes FC_FAMILY).

## Version

Fontconfig version 2.8.0