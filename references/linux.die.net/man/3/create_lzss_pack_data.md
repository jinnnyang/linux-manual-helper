---
title: create_lzss_pack_data(3) - Linux man page
source: "https://linux.die.net/man/3/create_lzss_pack_data"
---

# create_lzss_pack_data(3) - Linux man page

## Name

create_lzss_pack_data - Creates an LZSS structure for compression. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**LZSS_PACK_DATA *create_lzss_pack_data(void);**

## Description

Creates an LZSS_PACK_DATA structure, which can be used for LZSS compression with PACKFILEs.

## Return Value

Returns a pointer to the structure, or NULL if there was an error.

## See Also

***[free_lzss_pack_data](https://linux.die.net/man/3/free_lzss_pack_data)** (3)*

## Referenced By

**[lzss_pack_data](https://linux.die.net/man/3/lzss_pack_data)** (3), **[lzss_write](https://linux.die.net/man/3/lzss_write)** (3)