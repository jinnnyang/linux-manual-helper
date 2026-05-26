---
title: "frysk-fcinit(3): initialize fontconfig library - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcinit"
---

# frysk-fcinit(3) - Linux man page

## Name

FcInit - initialize fontconfig library

## Synopsis

**#include <fontconfig.h>**

FcBool FcInit (void ***);***

## Description

Loads the default configuration file and the fonts referenced therein and sets the default configuration to that result. Returns whether this process succeeded or not. If the default configuration has already been loaded, this routine does nothing and returns FcTrue.

## Version

Fontconfig version 2.4.2