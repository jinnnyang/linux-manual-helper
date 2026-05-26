---
title: io_timeouted(3) - Linux man page
source: "https://linux.die.net/man/3/io_timeouted"
---

# io_timeouted(3) - Linux man page

## Name

io_timeouted - return a file descriptor over deadline

## Syntax

**#include <io.h>**

int64 **io_timeouted** ();

## Description

io_timeouted returns the next file descriptor that is past it's deadline. If no descriptors are past their deadlines, it returns -1.

After io_timeouted() returned -1, you should wait a second before calling it again. Checking for connections past their deadline involves walking through the whole data structure, which may thrash the CPU cache needlessly. Treat it as an expensive operation.

## See Also

***[io_wait](https://linux.die.net/man/3/io_wait)** (3)* , ***[io_timeout](https://linux.die.net/man/3/io_timeout)** (3)*