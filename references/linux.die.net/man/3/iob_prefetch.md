---
title: "iob_prefetch(3): prefetch data for I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_prefetch"
---

# iob_prefetch(3) - Linux man page

## Name

iob_prefetch - prefetch data for I/O batch

## Syntax

**#include <iob.h>**

void **iob_prefetch** (io_batch* b,uint64 n);

## Description

iob_prefetch makes sure the next *n* bytes are in memory.

This is useful when serving large files over the network concurrently. Prefetching the data can then reduce hard disk head movement and enhance throughput.

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_adds_free](https://linux.die.net/man/3/iob_adds_free)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*