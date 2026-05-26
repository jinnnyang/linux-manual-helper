---
title: explain_accept_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_accept_or_die"
---

# explain_accept_or_die(3) - Linux man page

## Name

explain_accept_or_die - accept a connection on a socket and report errors

## Synopsis

#include <libexplain/accept.h>  
int explain_accept_or_die(int fildes, struct sockaddr *sock_addr, socklen_t *sock_addr_size);

## Description

The **explain_accept_or_die** function is used to call the **[accept](https://linux.die.net/man/2/accept)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_accept](https://linux.die.net/man/3/explain_accept)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  int fd = explain_accept_or_die(fildes, sock_addr, sock_addr_size);
  ```

*fildes*

The fildes, exactly as to be passed to the **[accept](https://linux.die.net/man/2/accept)** (2) system call.
*sock_addr*
: The sock_addr, exactly as to be passed to the **[accept](https://linux.die.net/man/2/accept)** (2) system call.

*sock_addr_size*
: The sock_addr_size, exactly as to be passed to the **[accept](https://linux.die.net/man/2/accept)** (2) system call.

Returns:
: This function only returns on success, see **[accept](https://linux.die.net/man/2/accept)** (2) for more information. On failure, prints an explanation and exits.

## See Also

**[accept](https://linux.die.net/man/2/accept)** (2)

: accept a connection on a socket

**[explain_accept](https://linux.die.net/man/3/explain_accept)** (3)
: explain **[accept](https://linux.die.net/man/2/accept)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)