---
title: create_lzss_unpack_data(3) - Linux man page
source: "https://linux.die.net/man/3/create_lzss_unpack_data"
---

# create_lzss_unpack_data(3) - Linux man page

## Name

create_lzss_unpack_data - Creates an LZSS structure for decompression. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**LZSS_UNPACK_DATA *create_lzss_unpack_data(void);**

## Description

Creates an LZSS_UNPACK_DATA structure, which can be used for LZSS decompression reading PACKFILEs.

## Return Value

Returns a pointer to the structure, or NULL if there was an error.

## See Also

***[free_lzss_unpack_data](https://linux.die.net/man/3/free_lzss_unpack_data)** (3)*

## Referenced By

**[lzss_unpack_data](https://linux.die.net/man/3/lzss_unpack_data)** (3)