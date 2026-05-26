---
title: explain_fdopendir_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fdopendir_or_die"
---

# explain_fdopendir_or_die(3) - Linux man page

## Name

explain_fdopendir_or_die - open a directory and report errors

## Synopsis

#include <libexplain/fdopendir.h>  
DIR *explain_fdopendir_or_die(int fildes);  
DIR *explain_fdopendir_on_error(int fildes);

## Description

The **explain_fdopendir_or_die** function is used to call the **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fdopendir](https://linux.die.net/man/3/explain_fdopendir)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fdopendir_on_error** function is used to call the **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fdopendir](https://linux.die.net/man/3/explain_fdopendir)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) system call.

## Return Value

The **explain_fdopendir_or_die** function only returns on success, see **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fdopendir_on_error** function always returns the value return by the wrapped **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) system call.

## Example

The **explain_fdopendir_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  DIR *result = explain_fdopendir_or_die(fildes);
  ```

## See Also

**[fdopendir](https://linux.die.net/man/3/fdopendir)** (3)

: open a directory

**[explain_fdopendir](https://linux.die.net/man/3/explain_fdopendir)** (3)
: explain **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)