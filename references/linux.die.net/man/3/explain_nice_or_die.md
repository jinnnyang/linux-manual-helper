---
title: explain_nice_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_nice_or_die"
---

# explain_nice_or_die(3) - Linux man page

## Name

explain_nice_or_die - change process priority and report errors

## Synopsis

#include <libexplain/nice.h>  
int explain_nice_or_die(int inc);  
int explain_nice_on_error(int inc);

## Description

The **explain_nice_or_die** function is used to call the **[nice](https://linux.die.net/man/2/nice)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_nice](https://linux.die.net/man/3/explain_nice)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_nice_on_error** function is used to call the **[nice](https://linux.die.net/man/2/nice)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_nice](https://linux.die.net/man/3/explain_nice)** (3) function, but still returns to the caller.

*inc*

The inc, exactly as to be passed to the **[nice](https://linux.die.net/man/2/nice)** (2) system call.

## Return Value

The **explain_nice_or_die** function only returns on success, see **[nice](https://linux.die.net/man/2/nice)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_nice_on_error** function always returns the value return by the wrapped **[nice](https://linux.die.net/man/2/nice)** (2) system call.

## Example

The **explain_nice_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_nice_or_die(inc);
  ```

## See Also

**[nice](https://linux.die.net/man/2/nice)** (2)

change process priority
**[explain_nice](https://linux.die.net/man/3/explain_nice)** (3)
: explain **[nice](https://linux.die.net/man/2/nice)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)