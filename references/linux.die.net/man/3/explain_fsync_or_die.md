---
title: explain_fsync_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fsync_or_die"
---

# explain_fsync_or_die(3) - Linux man page

## Name

explain_fsync_or_die - synchronize a file with storage device and report errors

## Synopsis

#include <libexplain/fsync.h>  
void explain_fsync_or_die(int fildes);  
int explain_fsync_on_error(int fildes);

## Description

The **explain_fsync_or_die** function is used to call the **[fsync](https://linux.die.net/man/2/fsync)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fsync](https://linux.die.net/man/3/explain_fsync)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fsync_on_error** function is used to call the **[fsync](https://linux.die.net/man/2/fsync)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fsync](https://linux.die.net/man/3/explain_fsync)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[fsync](https://linux.die.net/man/2/fsync)** (2) system call.

## Return Value

The **explain_fsync_or_die** function only returns on success, see **[fsync](https://linux.die.net/man/2/fsync)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fsync_on_error** function always returns the value return by the wrapped **[fsync](https://linux.die.net/man/2/fsync)** (2) system call.

## Example

The **explain_fsync_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fsync_or_die(fildes);
  ```

## See Also

**[fsync](https://linux.die.net/man/2/fsync)** (2)

: synchronize a file's in-core state with storage device

**[explain_fsync](https://linux.die.net/man/3/explain_fsync)** (3)
: explain **[fsync](https://linux.die.net/man/2/fsync)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)