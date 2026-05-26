---
title: pack_igetl(3) - Linux man page
source: "https://linux.die.net/man/3/pack_igetl"
---

# pack_igetl(3) - Linux man page

## Name

pack_igetl - Like pack_getc(), but using 32-bit Intel byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**long pack_igetl(PACKFILE *f);**

## Description

Like pack_getc, but reads a 32-bit long from a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).

## See Also

***[pack_getc](https://linux.die.net/man/3/pack_getc)** (3)*