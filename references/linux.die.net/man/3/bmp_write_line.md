---
title: bmp_write_line(3) - Linux man page
source: "https://linux.die.net/man/3/bmp_write_line"
---

# bmp_write_line(3) - Linux man page

## Name

bmp_write_line - Direct access bank switching line selection for writing. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**unsigned long bmp_write_line(BITMAP *bmp, int line);**

## Description

Selects the line of a bitmap that you are going to draw onto.

## Return Value

Returns the address of the selected line for writing.

## See Also

***[exflame](https://linux.die.net/man/3/exflame)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)*