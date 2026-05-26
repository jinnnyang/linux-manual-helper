---
title: explain_vsprintf_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_vsprintf_or_die"
---

# explain_vsprintf_or_die(3) - Linux man page

## Name

explain_vsprintf_or_die - formatted output conversion and report errors

## Synopsis

#include <libexplain/vsprintf.h>  
int explain_vsprintf_or_die(char *data, const char *format, va_list ap);  
int explain_vsprintf_on_error(char *data, const char *format, va_list ap);

## Description

The **explain_vsprintf_or_die** function is used to call the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_vsprintf](https://linux.die.net/man/3/explain_vsprintf)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_vsprintf_on_error** function is used to call the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_vsprintf](https://linux.die.net/man/3/explain_vsprintf)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*format*

The format, exactly as to be passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*ap*

The ap, exactly as to be passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

## Return Value

The **explain_vsprintf_or_die** function only returns on success, see **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_vsprintf_on_error** function always returns the value return by the wrapped **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

## Example

The **explain_vsprintf_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_vsprintf_or_die(data, format, ap);
  ```

## See Also

**[vsprintf](https://linux.die.net/man/3/vsprintf)** (3)

: formatted output conversion

**[explain_vsprintf](https://linux.die.net/man/3/explain_vsprintf)** (3)
: explain **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)