---
title: explain_readv_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_readv_or_die"
---

# explain_readv_or_die(3) - Linux man page

## Name

explain_readv_or_die - read data into multiple buffers and report errors

## Synopsis

#include <libexplain/readv.h>  
ssize_t explain_readv_or_die(int fildes, const struct iovec *iov, int iovcnt);  
ssize_t explain_readv_on_error(int fildes, const struct iovec *iov, int iovcnt);

## Description

The **explain_readv_or_die** function is used to call the **[readv](https://linux.die.net/man/2/readv)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_readv](https://linux.die.net/man/3/explain_readv)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_readv_on_error** function is used to call the **[readv](https://linux.die.net/man/2/readv)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_readv](https://linux.die.net/man/3/explain_readv)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[readv](https://linux.die.net/man/2/readv)** (2) system call.

*iov*

The iov, exactly as to be passed to the **[readv](https://linux.die.net/man/2/readv)** (2) system call.

*iovcnt*

The iovcnt, exactly as to be passed to the **[readv](https://linux.die.net/man/2/readv)** (2) system call.

## Return Value

The **explain_readv_or_die** function only returns on success, see **[readv](https://linux.die.net/man/2/readv)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_readv_on_error** function always returns the value return by the wrapped **[readv](https://linux.die.net/man/2/readv)** (2) system call.

## Example

The **explain_readv_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  ssize_t result = explain_readv_or_die(fildes, iov, iovcnt);
  ```

## See Also

**[readv](https://linux.die.net/man/2/readv)** (2)

: read data into multiple buffers

**[explain_readv](https://linux.die.net/man/3/explain_readv)** (3)
: explain **[readv](https://linux.die.net/man/2/readv)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)