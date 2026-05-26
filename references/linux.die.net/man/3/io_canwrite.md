---
title: io_canwrite(3) - Linux man page
source: "https://linux.die.net/man/3/io_canwrite"
---

# io_canwrite(3) - Linux man page

## Name

io_canwrite - return a file descriptor that can be written to

## Syntax

**#include <io.h>**

int64 **io_canwrite** ();

## Description

io_canwrite returns the next file descriptor that can be written to. You have to have used io_wantwrite() on the file descriptor earlier, and you have to have called io_wait() or io_waituntil().

These functions then keep an internal data structure on which descriptors were reported writable by the operating system.

Please note that there is no guarantee that you can still write data without blocking to that descriptor, just that you could when io_wait() or io_waituntil() were called. Another process could have written something before you. Look at the result from io_trywrite().

If there are no more descriptors that you can write to without blocking, io_canwrite will return -1. In this case you should call io_wait() or io_waituntil() again.

You should only use ***[io_trywrite](https://linux.die.net/man/3/io_trywrite)** (3)* , ***[io_sendfile](https://linux.die.net/man/3/io_sendfile)** (3)* or ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* to write to the file, not plain ***[write](https://linux.die.net/man/2/write)** (2)* . If you use ***[write](https://linux.die.net/man/2/write)** (2)* and get EAGAIN, call ***[io_eagain](https://linux.die.net/man/3/io_eagain)** (3)* .

## See Also

***[io_wait](https://linux.die.net/man/3/io_wait)** (3)* , ***io_canwrite** (3)*

## Referenced By

**[io_canread](https://linux.die.net/man/3/io_canread)** (3), **[io_close](https://linux.die.net/man/3/io_close)** (3), **[io_closeonexec](https://linux.die.net/man/3/io_closeonexec)** (3), **[io_dontwantwrite](https://linux.die.net/man/3/io_dontwantwrite)** (3), **[io_nonblock](https://linux.die.net/man/3/io_nonblock)** (3), **[io_wantwrite](https://linux.die.net/man/3/io_wantwrite)** (3)