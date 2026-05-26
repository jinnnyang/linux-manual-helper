---
title: "frysk-fcconfiggetconfigfiles(3): config files - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcconfiggetconfigfiles"
---

# frysk-fcconfiggetconfigfiles(3) - Linux man page

## Name

FcConfigGetConfigFiles - Get config files

## Synopsis

**#include <fontconfig.h>**

FcStrList * FcConfigGetConfigFiles (FcConfig * *config **);***

## Description

Returns the list of known configuration files used to generate *config* . Note that this will not include any configuration done with FcConfigParse.

## Version

Fontconfig version 2.4.2