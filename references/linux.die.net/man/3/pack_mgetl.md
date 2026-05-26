---
title: pack_mgetl(3) - Linux man page
source: "https://linux.die.net/man/3/pack_mgetl"
---

# pack_mgetl(3) - Linux man page

## Name

pack_mgetl - Like pack_getc(), but using 32-bit Motorola byte ordering words. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**long pack_mgetl(PACKFILE *f);**

## Description

Like pack_getc, but reads a 32-bit long from a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).

## See Also

***[pack_getc](https://linux.die.net/man/3/pack_getc)** (3)*