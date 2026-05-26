---
title: frysk-fcobjectsetbuild(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcobjectsetbuild"
---

# frysk-fcobjectsetbuild(3) - Linux man page

## Name

FcObjectSetBuild, FcObjectSetVaBuild - Build object set from args

## Synopsis

**#include <fontconfig.h>**

FcObjectSet * FcObjectSetBuild (const char * *first **, ... ***);******

FcObjectSet * FcObjectSetVaBuild (const char * *first **, va_list *va **);******

## Description

These build an object set from a null-terminated list of property names.

## Version

Fontconfig version 2.4.2