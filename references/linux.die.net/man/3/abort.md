---
title: "abort(3): cause abnormal process termination - Linux man page"
source: "https://linux.die.net/man/3/abort"
---

# abort(3) - Linux man page

## Name

abort - cause abnormal process termination

## Synopsis

```
#include <stdlib.h>
void abort(void);
```

## Description

The **abort** () first unblocks the **SIGABRT** signal, and then raises that signal for the calling process. This results in the abnormal termination of the process unless the **SIGABRT** signal is caught and the signal handler does not return (see ***[longjmp](https://linux.die.net/man/3/longjmp)** (3)* ).

If the **abort** () function causes process termination, all open streams are closed and flushed.

If the **SIGABRT** signal is ignored, or caught by a handler that returns, the **abort** () function will still terminate the process. It does this by restoring the default disposition for **SIGABRT** and then raising the signal for a second time.

## Return Value

The **abort** () function never returns.

## Conforming to

SVr4, POSIX.1-2001, 4.3BSD, C89, C99.

## See Also

***[gdb](https://linux.die.net/man/1/gdb)** (1)* , ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* , ***[exit](https://linux.die.net/man/3/exit)** (3)* , ***[longjmp](https://linux.die.net/man/3/longjmp)** (3)* , ***[raise](https://linux.die.net/man/3/raise)** (3)*

## Referenced By

**[assert](https://linux.die.net/man/3/assert)** (3), **[assert_perror](https://linux.die.net/man/3/assert_perror)** (3), **[ctlinnd](https://linux.die.net/man/8/ctlinnd)** (8), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[im_image_sizeof_pel](https://linux.die.net/man/3/im_image_sizeof_pel)** (3), **[im_region_addr](https://linux.die.net/man/3/im_region_addr)** (3), **[iv_fd](https://linux.die.net/man/3/iv_fd)** (3), **[jemalloc](https://linux.die.net/man/3/jemalloc)** (3), **[mallopt](https://linux.die.net/man/3/mallopt)** (3), **[mcheck](https://linux.die.net/man/3/mcheck)** (3), **[panicva](https://linux.die.net/man/3/panicva)** (3), **[signal](https://linux.die.net/man/7/signal)** (7), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[tcl_setpanicproc](https://linux.die.net/man/3/tcl_setpanicproc)** (3)