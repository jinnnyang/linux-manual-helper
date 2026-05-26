---
title: frysk-fcconfiguptodate(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcconfiguptodate"
---

# frysk-fcconfiguptodate(3) - Linux man page

## Name

FcConfigUptoDate - Check timestamps on config files

## Synopsis

**#include <fontconfig.h>**

FcBool FcConfigUptoDate (FcConfig * *config **);***

## Description

Checks all of the files related to *config* and returns whether the in-memory version is in sync with the disk version.

## Version

Fontconfig version 2.4.2