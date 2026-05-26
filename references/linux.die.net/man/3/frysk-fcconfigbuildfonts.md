---
title: frysk-fcconfigbuildfonts(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcconfigbuildfonts"
---

# frysk-fcconfigbuildfonts(3) - Linux man page

## Name

FcConfigBuildFonts - Build font database

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigBuildFonts (FcConfig * *config **);***

## Description

Builds the set of available fonts for the given configuration. Note that any changes to the configuration after this call have indeterminate effects. Returns FcFalse if this operation runs out of memory.

## Version

Fontconfig version 2.4.2