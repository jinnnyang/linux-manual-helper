---
title: "fcnamegetconstant(3): Lookup symbolic constant - Linux man page"
source: "https://linux.die.net/man/3/fcnamegetconstant"
---

# fcnamegetconstant(3) - Linux man page

## Name

FcNameGetConstant - Lookup symbolic constant

## Synopsis

```
#include <fontconfig.h>

const FcConstant * FcNameGetConstant(FcChar8 *  string  );
 .fi
```

## Description

Return the FcConstant structure related to symbolic constant *string* .

## Version

Fontconfig version 2.8.0