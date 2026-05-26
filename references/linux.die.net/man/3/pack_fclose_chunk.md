---
title: pack_fclose_chunk(3) - Linux man page
source: "https://linux.die.net/man/3/pack_fclose_chunk"
---

# pack_fclose_chunk(3) - Linux man page

## Name

pack_fclose_chunk - Closes a previously opened sub-chunk. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**PACKFILE *pack_fclose_chunk(PACKFILE *f);**

## Description

Closes a sub-chunk of a file, previously obtained by calling pack_fopen_chunk().

## Return Value

Returns a pointer to the parent of the sub-chunk you just closed. Returns NULL if there was some error (eg. you tried to close a PACKFILE which wasn't sub-chunked).

## See Also

***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)*