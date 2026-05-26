---
title: explain_eventfd_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_eventfd_or_die"
---

# explain_eventfd_or_die(3) - Linux man page

## Name

explain_eventfd_or_die - create event notify file descriptor and report errors

## Synopsis

#include <libexplain/eventfd.h>  
int explain_eventfd_or_die(unsigned int initval, int flags);  
int explain_eventfd_on_error(unsigned int initval, int flags);

## Description

The **explain_eventfd_or_die** function is used to call the **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_eventfd](https://linux.die.net/man/3/explain_eventfd)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_eventfd_on_error** function is used to call the **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_eventfd](https://linux.die.net/man/3/explain_eventfd)** (3) function, but still returns to the caller.

*initval*

The initval, exactly as to be passed to the **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call.

*flags*

The flags, exactly as to be passed to the **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call.

## Return Value

The **explain_eventfd_or_die** function only returns on success, see **[eventfd](https://linux.die.net/man/2/eventfd)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_eventfd_on_error** function always returns the value return by the wrapped **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call.

## Example

The **explain_eventfd_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_eventfd_or_die(initval, flags);
  ```

## See Also

**[eventfd](https://linux.die.net/man/2/eventfd)** (2)

: create a file descriptor for event notification

**[explain_eventfd](https://linux.die.net/man/3/explain_eventfd)** (3)
: explain **[eventfd](https://linux.die.net/man/2/eventfd)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)