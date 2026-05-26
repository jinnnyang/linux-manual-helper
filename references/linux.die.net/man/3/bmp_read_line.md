---
title: bmp_read_line(3) - Linux man page
source: "https://linux.die.net/man/3/bmp_read_line"
---

# bmp_read_line(3) - Linux man page

## Name

bmp_read_line - Direct access bank switching line selection for reading. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**unsigned long bmp_read_line(BITMAP *bmp, int line);**

## Description

Selects the line of a bitmap that you are going to read from.

## Return Value

Returns the address of the selected line for reading.

## See Also

***[exflame](https://linux.die.net/man/3/exflame)** (3)*