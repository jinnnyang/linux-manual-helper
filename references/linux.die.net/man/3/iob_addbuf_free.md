---
title: iob_addbuf_free(3) - Linux man page
source: "https://linux.die.net/man/3/iob_addbuf_free"
---

# iob_addbuf_free(3) - Linux man page

## Name

iob_addbuf_free - add buffer to I/O batch, with deallocation

## Syntax

**#include <iob.h>**

void **iob_addbuf_free** (io_batch* b,const void* buf,uint64 n);

## Description

iob_addbuf_free schedules *n* bytes starting at *buf* to be written with the I/O batch *b* .

The buffer will automatically be deallocated by **iob_reset** .

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_adds](https://linux.die.net/man/3/iob_adds)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*