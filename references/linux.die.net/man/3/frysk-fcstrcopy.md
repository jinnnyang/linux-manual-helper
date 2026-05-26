---
title: "frysk-fcstrcopy(3): duplicate string - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcstrcopy"
---

# frysk-fcstrcopy(3) - Linux man page

## Name

FcStrCopy - duplicate a string

## Synopsis

**#include <fontconfig.h>**

FcChar8 * FcStrCopy (const FcChar8 * *s **);***

## Description

Allocates memory, copies *s* and returns the resulting buffer. Yes, this is **strdup** , but that function isn't available on every platform.

## Version

Fontconfig version 2.4.2