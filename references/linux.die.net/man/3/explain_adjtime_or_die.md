---
title: explain_adjtime_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_adjtime_or_die"
---

# explain_adjtime_or_die(3) - Linux man page

## Name

explain_adjtime_or_die - smoothly tune kernel clock and report errors

## Synopsis

#include <libexplain/adjtime.h>  
void explain_adjtime_or_die(const struct timeval *delta, struct timeval *olddelta);  
int explain_adjtime_on_error(const struct timeval *delta, struct timeval *olddelta);

## Description

The **explain_adjtime_or_die** function is used to call the **adjtime** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_adjtime](https://linux.die.net/man/3/explain_adjtime)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_adjtime_on_error** function is used to call the **adjtime** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_adjtime](https://linux.die.net/man/3/explain_adjtime)** (3) function, but still returns to the caller.

*delta*

The delta, exactly as to be passed to the **adjtime** (2) system call.
*olddelta*
: The olddelta, exactly as to be passed to the **adjtime** (2) system call.

## Return Value

The **explain_adjtime_or_die** function only returns on success, see **adjtime** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_adjtime_on_error** function always returns the value return by the wrapped **adjtime** (2) system call.

## Example

The **explain_adjtime_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_adjtime_or_die(delta, olddelta);
  ```

## See Also

**adjtime** (2)

: smoothly tune kernel clock

**[explain_adjtime](https://linux.die.net/man/3/explain_adjtime)** (3)
: explain **adjtime** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)