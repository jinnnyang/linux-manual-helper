---
title: io_check(3) - Linux man page
source: "https://linux.die.net/man/3/io_check"
---

# io_check(3) - Linux man page

## Name

io_check - check for new readable or writable descriptors

## Syntax

**#include <io.h>**

int64 **io_check** ();

## Description

io_check is like io_waituntil() with a deadline of now.

## See Also

***[io_wait](https://linux.die.net/man/3/io_wait)** (3)* , ***[io_waituntil](https://linux.die.net/man/3/io_waituntil)** (3)*