---
title: explain_wait4_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_wait4_or_die"
---

# explain_wait4_or_die(3) - Linux man page

## Name

explain_wait4_or_die - wait for process to change state and report errors

## Synopsis

#include <libexplain/wait4.h>  
void explain_wait4_or_die(int pid, int *status, int options, struct rusage *rusage);

## Description

The **explain_wait4_or_die** function is used to call the **[wait4](https://linux.die.net/man/2/wait4)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_wait4](https://linux.die.net/man/3/explain_wait4)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_wait4_or_die(pid, status, options, rusage);
  ```

*pid*

The pid, exactly as to be passed to the **[wait4](https://linux.die.net/man/2/wait4)** (2) system call.

*status*

The status, exactly as to be passed to the **[wait4](https://linux.die.net/man/2/wait4)** (2) system call.

*options*

The options, exactly as to be passed to the **[wait4](https://linux.die.net/man/2/wait4)** (2) system call.

*rusage*

The rusage, exactly as to be passed to the **[wait4](https://linux.die.net/man/2/wait4)** (2) system call.
Returns:
: This function only returns on success, see **[wait4](https://linux.die.net/man/2/wait4)** (2) for more information. On failure, prints an explanation and exits.

## See Also

**[wait4](https://linux.die.net/man/2/wait4)** (2)

: wait for process to change state

**[explain_wait4](https://linux.die.net/man/3/explain_wait4)** (3)
: explain **[wait4](https://linux.die.net/man/2/wait4)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)