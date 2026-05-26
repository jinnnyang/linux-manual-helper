---
title: reset_fli_variables(3) - Linux man page
source: "https://linux.die.net/man/3/reset_fli_variables"
---

# reset_fli_variables(3) - Linux man page

## Name

reset_fli_variables - Resets the bitmap and palette dirty global variables. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void reset_fli_variables();**

## Description

Once you have done whatever you are going to do with the fli_bitmap and fli_palette, call this function to reset the fli_bmp_dirty_* and fli_pal_dirty_* variables.

## See Also

***[fli_bmp_dirty_from](https://linux.die.net/man/3/fli_bmp_dirty_from)** (3)* , ***[fli_pal_dirty_from](https://linux.die.net/man/3/fli_pal_dirty_from)** (3)*