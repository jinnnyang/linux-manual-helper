---
title: explain_fprintf_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fprintf_or_die"
---

# explain_fprintf_or_die(3) - Linux man page

## Name

explain_fprintf_or_die - formatted output conversion and report errors

## Synopsis

#include <libexplain/fprintf.h>  
int explain_fprintf_or_die(FILE *fp, const char *format, ...);  
int explain_fprintf_on_error(FILE *fp, const char *format, ...);

## Description

The **explain_fprintf_or_die** function is used to call the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fprintf](https://linux.die.net/man/3/explain_fprintf)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fprintf_on_error** function is used to call the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fprintf](https://linux.die.net/man/3/explain_fprintf)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

*format*

The format, exactly as to be passed to the **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

## Return Value

The **explain_fprintf_or_die** function only returns on success, see **[fprintf](https://linux.die.net/man/3/fprintf)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fprintf_on_error** function always returns the value return by the wrapped **[fprintf](https://linux.die.net/man/3/fprintf)** (3) system call.

## Example

The **explain_fprintf_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_fprintf_or_die(fp, format, ...);
  ```

## See Also

**[fprintf](https://linux.die.net/man/3/fprintf)** (3)

: formatted output conversion

**[explain_fprintf](https://linux.die.net/man/3/explain_fprintf)** (3)
: explain **[fprintf](https://linux.die.net/man/3/fprintf)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)