---
title: frysk-fccharsethaschar(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fccharsethaschar"
---

# frysk-fccharsethaschar(3) - Linux man page

## Name

FcCharSetHasChar - Check a charset for a char

## Synopsis

**#include <fontconfig.h>**

FcBool FcCharSetHasChar (const FcCharSet * *fcs **, FcChar32 *ucs4 **);******

## Description

Returns whether *fcs* contains the char *ucs4* .

## Version

Fontconfig version 2.4.2