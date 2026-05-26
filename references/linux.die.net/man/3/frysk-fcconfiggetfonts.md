---
title: "frysk-fcconfiggetfonts(3): config font set - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcconfiggetfonts"
---

# frysk-fcconfiggetfonts(3) - Linux man page

## Name

FcConfigGetFonts - Get config font set

## Synopsis

**#include <fontconfig.h>**

FcFontSet * FcConfigGetFonts (FcConfig * *config **, FcSetName *set **);******

## Description

Returns one of the two sets of fonts from the configuration as specified by *set* .

## Version

Fontconfig version 2.4.2