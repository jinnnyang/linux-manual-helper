---
title: "iob_addbuf(3): add buffer to I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_addbuf"
---

# iob_addbuf(3) - Linux man page

## Name

iob_addbuf - add buffer to I/O batch

## Syntax

**#include <iob.h>**

void **iob_addbuf** (io_batch* b,const void* buf,uint64 n);

## Description

iob_addbuf schedules *n* bytes starting at *buf* to be written with the I/O batch *b* .

Use **iob_addbuf_free** if you want the buffer to be deallocated automatically by **iob_reset** .

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf_free](https://linux.die.net/man/3/iob_addbuf_free)** (3)* , ***[iob_adds](https://linux.die.net/man/3/iob_adds)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*

## Referenced By

**[iob_addfile_close](https://linux.die.net/man/3/iob_addfile_close)** (3), **[iob_adds_free](https://linux.die.net/man/3/iob_adds_free)** (3), **[iob_new](https://linux.die.net/man/3/iob_new)** (3), **[iob_prefetch](https://linux.die.net/man/3/iob_prefetch)** (3)