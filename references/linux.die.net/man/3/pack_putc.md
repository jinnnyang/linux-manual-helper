---
title: pack_putc(3) - Linux man page
source: "https://linux.die.net/man/3/pack_putc"
---

# pack_putc(3) - Linux man page

## Name

pack_putc - Puts a character in the stream. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_putc(int c, PACKFILE *f);**

## Description

Puts a character in the stream f.

## Return Value

Returns the character written on success, or EOF on error.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)*

## Referenced By

**[pack_fputs](https://linux.die.net/man/3/pack_fputs)** (3), **[pack_iputl](https://linux.die.net/man/3/pack_iputl)** (3), **[pack_iputw](https://linux.die.net/man/3/pack_iputw)** (3), **[pack_mputl](https://linux.die.net/man/3/pack_mputl)** (3), **[pack_mputw](https://linux.die.net/man/3/pack_mputw)** (3)