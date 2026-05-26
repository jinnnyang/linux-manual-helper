---
title: explain_stime_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_stime_or_die"
---

# explain_stime_or_die(3) - Linux man page

## Name

explain_stime_or_die - set system time and report errors

## Synopsis

#include <libexplain/stime.h>  
void explain_stime_or_die(time_t *t);  
int explain_stime_on_error(time_t *t);

## Description

The **explain_stime_or_die** function is used to call the **[stime](https://linux.die.net/man/2/stime)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_stime](https://linux.die.net/man/3/explain_stime)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_stime_on_error** function is used to call the **[stime](https://linux.die.net/man/2/stime)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_stime](https://linux.die.net/man/3/explain_stime)** (3) function, but still returns to the caller.

*t*

The t, exactly as to be passed to the **[stime](https://linux.die.net/man/2/stime)** (2) system call.

## Return Value

The **explain_stime_or_die** function only returns on success, see **[stime](https://linux.die.net/man/2/stime)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_stime_on_error** function always returns the value return by the wrapped **[stime](https://linux.die.net/man/2/stime)** (2) system call.

## Example

The **explain_stime_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_stime_or_die (t);
  ```

## See Also

**[stime](https://linux.die.net/man/2/stime)** (2)

: set system time

**[explain_stime](https://linux.die.net/man/3/explain_stime)** (3)
: explain **[stime](https://linux.die.net/man/2/stime)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)