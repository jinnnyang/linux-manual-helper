---
title: fcfreetypequery(3) - Linux man page
source: "https://linux.die.net/man/3/fcfreetypequery"
---

# fcfreetypequery(3) - Linux man page

## Name

FcFreeTypeQuery - compute pattern from font file (and index)

## Synopsis

```
#include <fontconfig.h>
#include <fcfreetype.h>

FcPattern * FcFreeTypeQuery(const FcChar8 *  file  );
(int   id  );
(FcBlanks *  blanks  );
(int *  count  );
 .fi
```

## Description

Constructs a pattern representing the 'id'th font in 'file'. The number of fonts in 'file' is returned in 'count'.

## Version

Fontconfig version 2.8.0

## Referenced By

**[fc-query](https://linux.die.net/man/1/fc-query)** (1)