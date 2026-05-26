---
title: is_compatible_font(3) - Linux man page
source: "https://linux.die.net/man/3/is_compatible_font"
---

# is_compatible_font(3) - Linux man page

## Name

is_compatible_font - Check if two fonts are of the same type. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**FONT *is_compatible_font(FONT *f1, FONT *f2)**

## Description

This function compares the two fonts, which you can use to find out if Allegro is capable of merging them.

## Return Value

Returns TRUE if the two fonts are of the same general type (both are color fonts or both are monochrome fonts, for instance).

## See Also

***[merge_fonts](https://linux.die.net/man/3/merge_fonts)** (3)* , ***[is_color_font](https://linux.die.net/man/3/is_color_font)** (3)* , ***[is_mono_font](https://linux.die.net/man/3/is_mono_font)** (3)*