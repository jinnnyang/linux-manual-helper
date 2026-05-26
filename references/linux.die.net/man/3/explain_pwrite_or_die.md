---
title: explain_pwrite_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_pwrite_or_die"
---

# explain_pwrite_or_die(3) - Linux man page

## Name

explain_pwrite_or_die - seek and write to a file descriptor and report errors

## Synopsis

#include <libexplain/pwrite.h>  
ssize_t explain_pwrite_or_die(int fildes, const void *data, size_t data_size, off_t offset);  
ssize_t explain_pwrite_on_error(int fildes, const void *data, size_t data_size, off_t offset))

## Description

The **explain_pwrite_or_die** function is used to call the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_pwrite](https://linux.die.net/man/3/explain_pwrite)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_pwrite_on_error** function is used to call the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_pwrite](https://linux.die.net/man/3/explain_pwrite)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.

*data*

The data, exactly as to be passed to the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.

*offset*

The offset, exactly as to be passed to the **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.

## Return Value

The **explain_pwrite_or_die** function only returns on success, see **[pwrite](https://linux.die.net/man/2/pwrite)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_pwrite_on_error** function always returns the value return by the wrapped **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.

## Example

The **explain_pwrite_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  ssize_t result = explain_pwrite_or_die(fildes, data, data_size, offset);
  ```

## See Also

**[pwrite](https://linux.die.net/man/2/pwrite)** (2)

: read from or write to a file descriptor at a given offset

**[explain_pwrite](https://linux.die.net/man/3/explain_pwrite)** (3)
: explain **[pwrite](https://linux.die.net/man/2/pwrite)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)