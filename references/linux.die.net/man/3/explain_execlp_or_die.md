---
title: explain_execlp_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_execlp_or_die"
---

# explain_execlp_or_die(3) - Linux man page

## Name

explain_execlp_or_die - execute a file and report errors

## Synopsis

#include <libexplain/execlp.h>  
void explain_execlp_or_die(, ...);  
int explain_execlp_on_error(, ...);

## Description

The **explain_execlp_or_die** function is used to call the **[execlp](https://linux.die.net/man/3/execlp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_execlp](https://linux.die.net/man/3/explain_execlp)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_execlp_on_error** function is used to call the **[execlp](https://linux.die.net/man/3/execlp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_execlp](https://linux.die.net/man/3/explain_execlp)** (3) function, but still returns to the caller.

## Return Value

The **explain_execlp_or_die** function only returns on success, see **[execlp](https://linux.die.net/man/3/execlp)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_execlp_on_error** function always returns the value return by the wrapped **[execlp](https://linux.die.net/man/3/execlp)** (3) system call.

## Example

The **explain_execlp_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_execlp_or_die();
  ```

## See Also

**[execlp](https://linux.die.net/man/3/execlp)** (3)

: execute a file

**[explain_execlp](https://linux.die.net/man/3/explain_execlp)** (3)
: explain **[execlp](https://linux.die.net/man/3/execlp)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)