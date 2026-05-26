---
title: "frysk-fcfontsetdestroy(3): Destroy font set - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcfontsetdestroy"
---

# frysk-fcfontsetdestroy(3) - Linux man page

## Name

FcFontSetDestroy - Destroy a font set

## Synopsis

**#include <fontconfig.h>**

void FcFontSetDestroy (FcFontSet * *s **);***

## Description

Destroys a font set. Note that this destroys any referenced patterns as well.

## Version

Fontconfig version 2.4.2