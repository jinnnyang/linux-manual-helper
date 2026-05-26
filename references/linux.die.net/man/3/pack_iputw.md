---
title: pack_iputw(3) - Linux man page
source: "https://linux.die.net/man/3/pack_iputw"
---

# pack_iputw(3) - Linux man page

## Name

pack_iputw - Like pack_putc(), but using 16-bit Intel byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_iputw(int c, PACKFILE *f);**

## Description

Like pack_putc, but writes a 16-bit word to a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).

## See Also

***[pack_putc](https://linux.die.net/man/3/pack_putc)** (3)*