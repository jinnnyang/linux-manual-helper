---
title: frysk-fcfreetypecharset(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcfreetypecharset"
---

# frysk-fcfreetypecharset(3) - Linux man page

## Name

FcFreeTypeCharSet - compute unicode coverage

## Synopsis

**#include <fontconfig.h> #include <fcfreetype.h>**

FcCharSet * FcFreeTypeCharSet (FT_Face *face **, FcBlanks * *blanks **);******

## Description

Scans a FreeType face and returns the set of encoded Unicode chars. This scans several encoding tables to build as complete a list as possible. If 'blanks' is not 0, the glyphs in the font are examined and any blank glyphs not in 'blanks' are not placed in the returned FcCharSet.

## Version

Fontconfig version 2.4.2