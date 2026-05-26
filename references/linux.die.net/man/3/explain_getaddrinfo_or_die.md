---
title: explain_getaddrinfo_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getaddrinfo_or_die"
---

# explain_getaddrinfo_or_die(3) - Linux man page

## Name

explain_getaddrinfo_or_die - network address translation and report errors

## Synopsis

#include <libexplain/getaddrinfo.h>  
void explain_getaddrinfo_or_die(const char *node, const char *service, const struct addrinfo *hints, struct addrinfo **res);

## Description

The **explain_getaddrinfo_or_die** function is used to call the **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) system call. On failure, an explanation will be printed to *stderr* , obtained from **[explain_getaddrinfo](https://linux.die.net/man/3/explain_getaddrinfo)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_getaddrinfo_or_die(node, service, hints, res);
  ```

*node*

The node, exactly as to be passed to the **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) system call.

*service*

The service, exactly as to be passed to the **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) system call.

*hints*

The hints, exactly as to be passed to the **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) system call.

*res*

The res, exactly as to be passed to the **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)

: network address and service translation

**[explain_getaddrinfo](https://linux.die.net/man/3/explain_getaddrinfo)** (3)
: explain **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)