---
title: "iob_adds_free(3): add buffer to I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_adds_free"
---

# iob_adds_free(3) - Linux man page

## Name

iob_adds_free - add buffer to I/O batch

## Syntax

**#include <iob.h>**

void **iob_adds_free** (io_batch* b,const char* s);

## Description

iob_adds_free schedules the ASCIIZ C string *s* to be written with the I/O batch *b* .

**iob_reset** will deallocate the string automatically.

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_adds](https://linux.die.net/man/3/iob_adds)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*

## Referenced By

**[iob_new](https://linux.die.net/man/3/iob_new)** (3), **[iob_prefetch](https://linux.die.net/man/3/iob_prefetch)** (3)