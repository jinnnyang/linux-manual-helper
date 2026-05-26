---
title: "frysk-fccharsetaddchar(3): Add char to charset - Linux man page"
source: "https://linux.die.net/man/3/frysk-fccharsetaddchar"
---

# frysk-fccharsetaddchar(3) - Linux man page

## Name

FcCharSetAddChar - Add a character to a charset

## Synopsis

**#include <fontconfig.h>**

FcBool FcCharSetAddChar (FcCharSet * *fcs **, FcChar32 *ucs4 **);******

## Description

**FcCharSetAddChar** adds a single unicode char to the set, returning FcFalse on failure, either as a result of a constant set or from running out of memory.

## Version

Fontconfig version 2.4.2