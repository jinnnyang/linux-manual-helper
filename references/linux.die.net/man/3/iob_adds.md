---
title: "iob_adds(3): add buffer to I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_adds"
---

# iob_adds(3) - Linux man page

## Name

iob_adds - add buffer to I/O batch

## Syntax

**#include <iob.h>**

void **iob_adds** (io_batch* b,const char* s);

## Description

iob_adds schedules the ASCIIZ C string *s* to be written with the I/O batch *b* .

Use **iob_adds** if you want the string to be deallocated automatically by **iob_reset** .

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_adds_free](https://linux.die.net/man/3/iob_adds_free)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*

## Referenced By

**[iob_addbuf_free](https://linux.die.net/man/3/iob_addbuf_free)** (3)