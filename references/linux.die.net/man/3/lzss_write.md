---
title: lzss_write(3) - Linux man page
source: "https://linux.die.net/man/3/lzss_write"
---

# lzss_write(3) - Linux man page

## Name

lzss_write - Compresses data using LZSS. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int lzss_write(PACKFILE *file, LZSS_PACK_DATA *dat, int size, unsigned char *buf, int last);**

## Description

Packs 'size' bytes from 'buf', using the pack information contained in 'dat'. The compressed bytes will be stored in 'file'.

## Return Value

Returns 0 on success, or EOF if there was an error.

## See Also

***[create_lzss_pack_data](https://linux.die.net/man/3/create_lzss_pack_data)** (3)* , ***[free_lzss_pack_data](https://linux.die.net/man/3/free_lzss_pack_data)** (3)*