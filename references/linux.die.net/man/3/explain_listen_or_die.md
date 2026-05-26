---
title: explain_listen_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_listen_or_die"
---

# explain_listen_or_die(3) - Linux man page

## Name

explain_listen_or_die - listen for connections on a socket and report errors

## Synopsis

#include <libexplain/listen.h>  
void explain_listen_or_die(int fildes, int backlog);

## Description

The **explain_listen_or_die** function is used to call the **[listen](https://linux.die.net/man/2/listen)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_listen](https://linux.die.net/man/3/explain_listen)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_listen_or_die(fildes, backlog);
  ```

*fildes*

The fildes, exactly as to be passed to the **[listen](https://linux.die.net/man/2/listen)** (2) system call.

*backlog*

The backlog, exactly as to be passed to the **[listen](https://linux.die.net/man/2/listen)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[listen](https://linux.die.net/man/2/listen)** (2)

: listen for connections on a socket

**[explain_listen](https://linux.die.net/man/3/explain_listen)** (3)
: explain **[listen](https://linux.die.net/man/2/listen)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)