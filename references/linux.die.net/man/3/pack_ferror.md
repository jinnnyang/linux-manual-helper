---
title: pack_ferror(3) - Linux man page
source: "https://linux.die.net/man/3/pack_ferror"
---

# pack_ferror(3) - Linux man page

## Name

pack_ferror - Tells if an error occurred during an operation on the stream. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int pack_ferror(PACKFILE *f);**

## Description

Since EOF is used to report errors by some functions, it's often better to use the pack_feof() function to check explicitly for end of file and pack_ferror() to check for errors. Both functions check indicators that are part of the internal state of the stream to detect correctly the different situations.

## Return Value

Returns nonzero if the error indicator for the stream is set, meaning that an error has occurred during a previous operation on the stream.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)*

## Referenced By

**[pack_feof](https://linux.die.net/man/3/pack_feof)** (3)