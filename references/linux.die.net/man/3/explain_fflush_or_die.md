---
title: explain_fflush_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fflush_or_die"
---

# explain_fflush_or_die(3) - Linux man page

## Name

explain_fflush_or_die - flush a stream and report errors

## Synopsis

#include <libexplain/fflush.h>  
void explain_fflush_or_die(FILE *fp);  
int explain_fflush_on_error(FILE *fp);

## Description

The **explain_fflush_or_die** function is used to call the **[fflush](https://linux.die.net/man/3/fflush)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fflush](https://linux.die.net/man/3/explain_fflush)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fflush_on_error** function is used to call the **[fflush](https://linux.die.net/man/3/fflush)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fflush](https://linux.die.net/man/3/explain_fflush)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fflush](https://linux.die.net/man/3/fflush)** (3) system call.

## Return Value

The **explain_fflush_or_die** function only returns on success, see **[fflush](https://linux.die.net/man/3/fflush)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fflush_on_error** function always returns the value return by the wrapped **[fflush](https://linux.die.net/man/3/fflush)** (3) system call.

## Example

The **explain_fflush_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fflush_or_die(fp);
  ```

## See Also

**[fflush](https://linux.die.net/man/3/fflush)** (3)

: flush a stream

**[explain_fflush](https://linux.die.net/man/3/explain_fflush)** (3)
: explain **[fflush](https://linux.die.net/man/3/fflush)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)