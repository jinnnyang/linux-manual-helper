---
title: pack_mputl(3) - Linux man page
source: "https://linux.die.net/man/3/pack_mputl"
---

# pack_mputl(3) - Linux man page

## Name

pack_mputl - Like pack_putc(), but using 32-bit Motorola byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**long pack_mputl(long c, PACKFILE *f);**

## Description

Like pack_putc, but writes a 32-bit long to a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).

## See Also

***[pack_putc](https://linux.die.net/man/3/pack_putc)** (3)*