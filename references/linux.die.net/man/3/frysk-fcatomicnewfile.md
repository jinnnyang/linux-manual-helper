---
title: frysk-fcatomicnewfile(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcatomicnewfile"
---

# frysk-fcatomicnewfile(3) - Linux man page

## Name

FcAtomicNewFile - return new temporary file name

## Synopsis

**#include <fontconfig.h>**

FcChar8 * FcAtomicNewFile (FcAtomic * *atomic **);***

## Description

Returns the filename for writing a new version of the file referenced by *atomic* .

## Version

Fontconfig version 2.4.2