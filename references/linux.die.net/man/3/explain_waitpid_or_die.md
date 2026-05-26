---
title: explain_waitpid_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_waitpid_or_die"
---

# explain_waitpid_or_die(3) - Linux man page

## Name

explain_waitpid_or_die - wait for process to change state and report errors

## Synopsis

#include <libexplain/waitpid.h>  
int pid = explain_waitpid_or_die(int pid, int *status, int options);

## Description

The **explain_waitpid_or_die** function is used to call the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_waitpid](https://linux.die.net/man/3/explain_waitpid)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_waitpid_or_die(pid, status, options);
  ```

*pid*

The pid, exactly as to be passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*status*

The status, exactly as to be passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*options*

The options, exactly as to be passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[waitpid](https://linux.die.net/man/2/waitpid)** (2)

: wait for process to change state

**[explain_waitpid](https://linux.die.net/man/3/explain_waitpid)** (3)
: explain **[waitpid](https://linux.die.net/man/2/waitpid)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)