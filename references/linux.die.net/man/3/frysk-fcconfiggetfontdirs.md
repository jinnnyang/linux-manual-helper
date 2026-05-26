---
title: "frysk-fcconfiggetfontdirs(3): font directories - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcconfiggetfontdirs"
---

# frysk-fcconfiggetfontdirs(3) - Linux man page

## Name

FcConfigGetFontDirs - Get font directories

## Synopsis

**#include <fontconfig.h>**

FcStrList * FcConfigGetFontDirs (FcConfig * *config **);***

## Description

Returns the list of font directories in *config* . This includes the configured font directories along with any directories below those in the filesystem.

## Version

Fontconfig version 2.4.2