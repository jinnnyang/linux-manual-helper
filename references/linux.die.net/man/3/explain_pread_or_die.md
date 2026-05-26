---
title: explain_pread_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_pread_or_die"
---

# explain_pread_or_die(3) - Linux man page

## Name

explain_pread_or_die - seek and read from a file descriptor and report errors

## Synopsis

#include <libexplain/pread.h>  
ssize_t explain_pread_or_die(int fildes, void *data, size_t data_size, off_t offset);  
ssize_t explain_pread_on_error(int fildes, void *data, size_t data_size, off_t offset))

## Description

The **explain_pread_or_die** function is used to call the **[pread](https://linux.die.net/man/2/pread)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_pread](https://linux.die.net/man/3/explain_pread)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_pread_on_error** function is used to call the **[pread](https://linux.die.net/man/2/pread)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_pread](https://linux.die.net/man/3/explain_pread)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[pread](https://linux.die.net/man/2/pread)** (2) system call.

*data*

The data, exactly as to be passed to the **[pread](https://linux.die.net/man/2/pread)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[pread](https://linux.die.net/man/2/pread)** (2) system call.

*offset*

The offset, exactly as to be passed to the **[pread](https://linux.die.net/man/2/pread)** (2) system call.

## Return Value

The **explain_pread_or_die** function only returns on success, see **[pread](https://linux.die.net/man/2/pread)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_pread_on_error** function always returns the value return by the wrapped **[pread](https://linux.die.net/man/2/pread)** (2) system call.

## Example

The **explain_pread_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  ssize_t result = explain_pread_or_die(fildes, data, data_size, offset);
  ```

## See Also

**[pread](https://linux.die.net/man/2/pread)** (2)

: read from a file descriptor at a given offset

**[explain_pread](https://linux.die.net/man/3/explain_pread)** (3)
: explain **[pread](https://linux.die.net/man/2/pread)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)