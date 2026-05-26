---
title: "frysk-fcblanksadd(3): Add char to FcBlanks - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcblanksadd"
---

# frysk-fcblanksadd(3) - Linux man page

## Name

FcBlanksAdd - Add a character to an FcBlanks

## Synopsis

**#include <fontconfig.h>**

FcBool FcBlanksAdd (FcBlanks * *b **, FcChar32 *ucs4 **);******

## Description

Adds a single character to an FcBlanks object, returning FcFalse if this process ran out of memory.

## Version

Fontconfig version 2.4.2