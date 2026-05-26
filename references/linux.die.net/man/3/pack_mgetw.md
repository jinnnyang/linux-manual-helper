---
title: pack_mgetw(3) - Linux man page
source: "https://linux.die.net/man/3/pack_mgetw"
---

# pack_mgetw(3) - Linux man page

## Name

pack_mgetw - Like pack_getc(), but using 16-bit Motorola byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_mgetw(PACKFILE *f);**

## Description

Like pack_getc, but reads a 16-bit word from a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).

## See Also

***[pack_getc](https://linux.die.net/man/3/pack_getc)** (3)*