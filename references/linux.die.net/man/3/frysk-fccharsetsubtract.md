---
title: "frysk-fccharsetsubtract(3): Subtract charsets - Linux man page"
source: "https://linux.die.net/man/3/frysk-fccharsetsubtract"
---

# frysk-fccharsetsubtract(3) - Linux man page

## Name

FcCharSetSubtract - Subtract charsets

## Synopsis

**#include <fontconfig.h>**

FcCharSet * FcCharSetSubtract (const FcCharSet * *a **, const FcCharSet * *b **);******

## Description

Returns a set including only those chars found in *a* but not *b* .

## Version

Fontconfig version 2.4.2