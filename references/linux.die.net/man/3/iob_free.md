---
title: "iob_free(3): free I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_free"
---

# iob_free(3) - Linux man page

## Name

iob_free - free an I/O batch

## Syntax

**#include <iob.h>**

void **iob_free** (io_batch* b);

## Description

iob_free frees all resources associated with *b* . Calling iob_free is equivalent to calling iob_reset and free.

## See Also

***[iob_new](https://linux.die.net/man/3/iob_new)** (3)* , ***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)*