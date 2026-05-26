---
title: pack_fputs(3) - Linux man page
source: "https://linux.die.net/man/3/pack_fputs"
---

# pack_fputs(3) - Linux man page

## Name

pack_fputs - Writes a string to the stream. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_fputs(const char *p, PACKFILE *f);**

## Description

Writes a string to the stream 'f'. The input string is converted from the current text encoding format to UTF-8 before writing. Newline characters are written as '\r\n' on DOS and Windows platforms. If you don't want this behaviour, use pack_fwrite() and/or pack_putc() instead.

## Return Value

Returns zero on success or a negative number on error.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)* , ***[pack_fwrite](https://linux.die.net/man/3/pack_fwrite)** (3)* , ***[pack_putc](https://linux.die.net/man/3/pack_putc)** (3)*