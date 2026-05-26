---
title: explain_poll_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_poll_or_die"
---

# explain_poll_or_die(3) - Linux man page

## Name

explain_poll_or_die - wait for some event on file descriptor and report errors

## Synopsis

#include <libexplain/poll.h>  
int explain_poll_or_die(struct pollfd *fds, int nfds, int timeout);  
int explain_poll_on_error(struct pollfd *fds, int nfds, int timeout);

## Description

The **explain_poll_or_die** function is used to call the **[poll](https://linux.die.net/man/2/poll)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_poll](https://linux.die.net/man/3/explain_poll)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_poll_on_error** function is used to call the **[poll](https://linux.die.net/man/2/poll)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_poll](https://linux.die.net/man/3/explain_poll)** (3) function, but still returns to the caller.

*fds*

The fds, exactly as to be passed to the **[poll](https://linux.die.net/man/2/poll)** (2) system call.

*nfds*

The nfds, exactly as to be passed to the **[poll](https://linux.die.net/man/2/poll)** (2) system call.

*timeout*

The timeout, exactly as to be passed to the **[poll](https://linux.die.net/man/2/poll)** (2) system call.

## Return Value

The **explain_poll_or_die** function only returns on success, see **[poll](https://linux.die.net/man/2/poll)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_poll_on_error** function always returns the value return by the wrapped **[poll](https://linux.die.net/man/2/poll)** (2) system call.

## Example

The **explain_poll_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_poll_or_die(fds, nfds, timeout);
  ```

## See Also

**[poll](https://linux.die.net/man/2/poll)** (2)

wait for some event on a file descriptor
**[explain_poll](https://linux.die.net/man/3/explain_poll)** (3)
: explain **[poll](https://linux.die.net/man/2/poll)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)