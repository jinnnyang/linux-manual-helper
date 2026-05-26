---
title: explain_execve_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_execve_or_die"
---

# explain_execve_or_die(3) - Linux man page

## Name

explain_execve_or_die - execute program and report errors

## Synopsis

#include <libexplain/execve.h>  
void explain_execve_or_die(const char *pathname, const char *const *argv, const char *const *envp);

## Description

The **explain_execve_or_die** function is used to call the **[execve](https://linux.die.net/man/2/execve)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_execve](https://linux.die.net/man/3/explain_execve)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_execve_or_die(pathname, argv, envp);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[execve](https://linux.die.net/man/2/execve)** (2) system call.

*argv*

The argv, exactly as to be passed to the **[execve](https://linux.die.net/man/2/execve)** (2) system call.

*envp*

The envp, exactly as to be passed to the **[execve](https://linux.die.net/man/2/execve)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[execve](https://linux.die.net/man/2/execve)** (2)

: execute program

**[explain_execve](https://linux.die.net/man/3/explain_execve)** (3)
: explain **[execve](https://linux.die.net/man/2/execve)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)