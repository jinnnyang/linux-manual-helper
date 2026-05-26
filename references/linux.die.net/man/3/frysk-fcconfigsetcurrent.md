---
title: frysk-fcconfigsetcurrent(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcconfigsetcurrent"
---

# frysk-fcconfigsetcurrent(3) - Linux man page

## Name

FcConfigSetCurrent - Set configuration as default

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigSetCurrent (FcConfig * *config **);***

## Description

Sets the current default configuration to *config* . Implicitly calls FcConfigBuildFonts if necessary, returning FcFalse if that call fails.

## Version

Fontconfig version 2.4.2