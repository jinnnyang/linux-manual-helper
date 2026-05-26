---
title: frysk-fcnameunparse(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcnameunparse"
---

# frysk-fcnameunparse(3) - Linux man page

## Name

FcNameUnparse - Convert a pattern back into a string that can be parsed

## Synopsis

**#include <fontconfig.h>**

FcChar8 * FcNameUnparse (FcPattern * *pat **);***

## Description

Converts the given pattern into the standard text format described above. The return value is not static, but instead refers to newly allocated memory which should be freed by the caller.

## Version

Fontconfig version 2.4.2