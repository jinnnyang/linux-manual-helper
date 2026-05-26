---
title: iob_addfile_close(3) - Linux man page
source: "https://linux.die.net/man/3/iob_addfile_close"
---

# iob_addfile_close(3) - Linux man page

## Name

iob_addfile_close - add file region to I/O batch

## Syntax

**#include <iob.h>**

void **iob_addfile_close** (io_batch* b,int64 fd,uint64 off,uint64 n);

## Description

iob_addfile_close schedules *n* bytes from the file descriptor *fd* starting at offset *off* to be written with the I/O batch *b* .

You may not close *fd* before iob_send indicates it is done.

**iob_reset** will call io_close(fd).

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*