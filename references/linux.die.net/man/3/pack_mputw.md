---
title: pack_mputw(3) - Linux man page
source: "https://linux.die.net/man/3/pack_mputw"
---

# pack_mputw(3) - Linux man page

## Name

pack_mputw - Like pack_putc(), but using 16-bit Motorola byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_mputw(int c, PACKFILE *f);**

## Description

Like pack_putc, but writes a 16-bit word to a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).

## See Also

***[pack_putc](https://linux.die.net/man/3/pack_putc)** (3)*