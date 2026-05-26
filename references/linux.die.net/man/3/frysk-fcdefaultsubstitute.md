---
title: frysk-fcdefaultsubstitute(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcdefaultsubstitute"
---

# frysk-fcdefaultsubstitute(3) - Linux man page

## Name

FcDefaultSubstitute - Perform default substitutions in a pattern

## Synopsis

**#include <fontconfig.h>**

void FcDefaultSubstitute (FcPattern * *pattern **);***

## Description

Supplies default values for underspecified font patterns:

- Patterns without a specified style or weight are set to Medium
- Patterns without a specified style or slant are set to Roman
- Patterns without a specified pixel size are given one computed from any specified point size (default 12), dpi (default 75) and scale (default 1).

## Version

Fontconfig version 2.4.2