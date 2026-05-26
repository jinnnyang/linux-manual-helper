---
title: explain_read_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_read_or_die"
---

# explain_read_or_die(3) - Linux man page

## Name

explain_read_or_die - read from a file descriptor and report errors

## Synopsis

#include <libexplain/read.h>  
long explain_read_or_die(int fildes, const void *data, long data_size);

## Description

The **explain_read_or_die** function is used to call the **[read](https://linux.die.net/man/2/read)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_read](https://linux.die.net/man/3/explain_read)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_read_or_die(fildes, data, data_size);
  ```

*fildes*

The fildes, exactly as to be passed to the **[read](https://linux.die.net/man/2/read)** (2) system call.

*data*

The data, exactly as to be passed to the **[read](https://linux.die.net/man/2/read)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[read](https://linux.die.net/man/2/read)** (2) system call.

Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[read](https://linux.die.net/man/2/read)** (2)

read from a file descriptor
**[explain_read](https://linux.die.net/man/3/explain_read)** (3)
: explain **[read](https://linux.die.net/man/2/read)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)