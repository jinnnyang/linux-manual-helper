---
title: pack_iputl(3) - Linux man page
source: "https://linux.die.net/man/3/pack_iputl"
---

# pack_iputl(3) - Linux man page

## Name

pack_iputl - Like pack_putc(), but using 32-bit Intel byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**long pack_iputl(long c, PACKFILE *f);**

## Description

Like pack_putc, but writes a 32-bit long to a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).

## See Also

***[pack_putc](https://linux.die.net/man/3/pack_putc)** (3)*