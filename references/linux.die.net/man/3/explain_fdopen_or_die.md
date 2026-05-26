---
title: explain_fdopen_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fdopen_or_die"
---

# explain_fdopen_or_die(3) - Linux man page

## Name

explain_fdopen_or_die - stream open functions and report errors

## Synopsis

#include <libexplain/fdopen.h>  
void explain_fdopen_or_die(int fd, const char *mode);

## Description

The **explain_fdopen_or_die** function is used to call the **[fdopen](https://linux.die.net/man/3/fdopen)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fdopen](https://linux.die.net/man/3/explain_fdopen)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  FILE *fp = explain_fdopen_or_die(fd, mode);
  ```

*fd*

The fd, exactly as to be passed to the **[fdopen](https://linux.die.net/man/3/fdopen)** (3) system call.

*mode*

The mode, exactly as to be passed to the **[fdopen](https://linux.die.net/man/3/fdopen)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[fdopen](https://linux.die.net/man/3/fdopen)** (3)

: stream open functions

**[explain_fdopen](https://linux.die.net/man/3/explain_fdopen)** (3)
: explain **[fdopen](https://linux.die.net/man/3/fdopen)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)