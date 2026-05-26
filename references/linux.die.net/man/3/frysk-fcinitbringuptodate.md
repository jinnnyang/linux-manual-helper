---
title: frysk-fcinitbringuptodate(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcinitbringuptodate"
---

# frysk-fcinitbringuptodate(3) - Linux man page

## Name

FcInitBringUptoDate - reload configuration files if needed

## Synopsis

**#include <fontconfig.h>**

FcBool FcInitBringUptoDate (void ***);***

## Description

Checks the rescan interval in the default configuration, checking the configuration if the interval has passed and reloading the configuration if when any changes are detected.

## Version

Fontconfig version 2.4.2