---
title: frysk-fcstrdirname(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcstrdirname"
---

# frysk-fcstrdirname(3) - Linux man page

## Name

FcStrDirname - directory part of filename

## Synopsis

**#include <fontconfig.h>**

FcChar8 * FcStrDirname (const FcChar8 * *file **);***

## Description

Returns the directory containing *file* . This is returned in newly allocated storage which should be freed when no longer needed.

## Version

Fontconfig version 2.4.2