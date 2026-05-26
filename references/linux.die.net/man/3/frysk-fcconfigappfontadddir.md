---
title: frysk-fcconfigappfontadddir(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcconfigappfontadddir"
---

# frysk-fcconfigappfontadddir(3) - Linux man page

## Name

FcConfigAppFontAddDir - Add fonts from directory to font database

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigAppFontAddDir (FcConfig * *config **, const char * ***);******

## Description

Scans the specified directory for fonts, adding each one found to the application-specific set of fonts.

## Version

Fontconfig version 2.4.2