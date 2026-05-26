---
title: explain_close_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_close_or_die"
---

# explain_close_or_die(3) - Linux man page

## Name

explain_close_or_die - close a file descriptor and report errors

## Synopsis

#include <libexplain/close.h>  
void explain_close_or_die(int fildes);

## Description

The **explain_close_or_die** function is used to call the **[close](https://linux.die.net/man/2/close)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_close](https://linux.die.net/man/3/explain_close)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_close_or_die(fildes);
  ```

*fildes*

The fildes, exactly as to be passed to the **[close](https://linux.die.net/man/2/close)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[close](https://linux.die.net/man/2/close)** (2)

: close a file descriptor

**[explain_close](https://linux.die.net/man/3/explain_close)** (3)
: explain **[close](https://linux.die.net/man/2/close)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)