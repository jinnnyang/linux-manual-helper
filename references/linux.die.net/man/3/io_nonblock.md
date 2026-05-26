---
title: "io_nonblock(3): switch to non-blocking I/O - Linux man page"
source: "https://linux.die.net/man/3/io_nonblock"
---

# io_nonblock(3) - Linux man page

## Name

io_nonblock - switch to non-blocking I/O

## Syntax

**#include <io.h>**

void **io_nonblock** (int64 fd);

## Description

io_nonblock puts UNIX descriptor fd into ''non-blocking mode.'' Calling io_nonblock( *fd* ) before io_fd( *fd* ) makes io_tryread and io_trywrite faster and more efficient.

Actually, current UNIX kernels do not support non-blocking descriptors; they support non-blocking open files. Furthermore, many programs will break if they encounter non-blocking mode. This means that you must not use io_nonblock for a descriptor inherited from another program.

io_nonblock has no return value; it always succeeds. If d is not the number of a UNIX descriptor, io_nonblock has no effect.

If io_fd is given a descriptor in blocking mode, io_tryread and io_trywrite go through the following contortions to avoid blocking:

> 0step]
> : Stop if poll says that the descriptor is not ready. Otherwise there's a good chance, but not a guarantee: even if poll says the descriptor is ready, the descriptor might not be ready a moment later. (Furthermore, poll can fail on some systems.)
> 
> 0[step]
> : Catch SIGALRM. SIGALRM must not be blocked, and must not be used elsewhere in the program.
> 
> 0[step]
> : Set an interval timer so that any blocking call will be interrupted by SIGALRM within 10 milliseconds. (Current UNIX kernels do not allow any shorter interval.) Of course, this may still mean a 10-millisecond delay.

If io_fd is given a descriptor in non-blocking mode (or a descriptor for a regular disk file), io_tryread and io_trywrite avoid these contortions.

## See Also

***[io_wait](https://linux.die.net/man/3/io_wait)** (3)* , ***[io_canwrite](https://linux.die.net/man/3/io_canwrite)** (3)*

## Referenced By

**[io_block](https://linux.die.net/man/3/io_block)** (3), **[io_fd](https://linux.die.net/man/3/io_fd)** (3), **[io_tryread](https://linux.die.net/man/3/io_tryread)** (3), **[io_tryreadtimeout](https://linux.die.net/man/3/io_tryreadtimeout)** (3), **[io_trywrite](https://linux.die.net/man/3/io_trywrite)** (3), **[io_trywritetimeout](https://linux.die.net/man/3/io_trywritetimeout)** (3), **[io_waitread](https://linux.die.net/man/3/io_waitread)** (3)