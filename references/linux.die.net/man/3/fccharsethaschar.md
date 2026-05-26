---
title: "fccharsethaschar(3): Check charset for char - Linux man page"
source: "https://linux.die.net/man/3/fccharsethaschar"
---

# fccharsethaschar(3) - Linux man page

## Name

FcCharSetHasChar - Check a charset for a char

## Synopsis

```
#include <fontconfig.h>

FcBool FcCharSetHasChar(const FcCharSet *  fcs  );
(FcChar32   ucs4  );
 .fi
```

## Description

Returns whether *fcs* contains the char *ucs4* .

## Version

Fontconfig version 2.8.0