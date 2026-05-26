---
title: bmp_unwrite_line(3) - Linux man page
source: "https://linux.die.net/man/3/bmp_unwrite_line"
---

# bmp_unwrite_line(3) - Linux man page

## Name

bmp_unwrite_line - Direct access bank switching line release. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void bmp_unwrite_line(BITMAP *bmp);**

## Description

Releases the bitmap memory after you are finished with it. You only need to call this once at the end of a drawing operation, even if you have called bmp_write_line() or bmp_read_line() several times before it.

## See Also

***[exflame](https://linux.die.net/man/3/exflame)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)*