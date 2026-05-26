---
title: io_finishandshutdown(3) - Linux man page
source: "https://linux.die.net/man/3/io_finishandshutdown"
---

# io_finishandshutdown(3) - Linux man page

## Name

io_finishandshutdown - deallocate internal data structures

## Syntax

**#include <io.h>**

void **io_finishandshutdown** ();

## Description

io_finishandshutdown deallocates the internal data structures of io_wait(). This only makes sense if you run your program in a malloc checker and want to eliminate the false alarms. Your OS will free data structures automatically on process termination.

## See Also

***[io_wait](https://linux.die.net/man/3/io_wait)** (3)*