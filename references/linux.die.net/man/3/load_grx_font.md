---
title: load_grx_font(3) - Linux man page
source: "https://linux.die.net/man/3/load_grx_font"
---

# load_grx_font(3) - Linux man page

## Name

load_grx_font - Loads a GRX format font. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**FONT *load_grx_font(const char *filename, RGB *pal, void *param)**

## Description

Loads a GRX format font. You shouldn't normally call this routine directly.

## Return Value

Returns a pointer to the font or NULL on error. Remember that you are responsible for destroying the font when you are finished with it to avoid memory leaks.

## See Also

***[register_font_file_type](https://linux.die.net/man/3/register_font_file_type)** (3)* , ***[load_font](https://linux.die.net/man/3/load_font)** (3)*