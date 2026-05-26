---
title: explain_snprintf_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_snprintf_or_die"
---

# explain_snprintf_or_die(3) - Linux man page

## Name

explain_snprintf_or_die - formatted output conversion and report errors

## Synopsis

#include <libexplain/snprintf.h>  
int explain_snprintf_or_die(char *data, size_t data_size, const char *format);  
int explain_snprintf_on_error(char *data, size_t data_size, const char *format);

## Description

The **explain_snprintf_or_die** function is used to call the **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_snprintf](https://linux.die.net/man/3/explain_snprintf)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_snprintf_on_error** function is used to call the **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_snprintf](https://linux.die.net/man/3/explain_snprintf)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call.
*data_size*
: The data_size, exactly as to be passed to the **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call.

*format*

The format, exactly as to be passed to the **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call.

## Return Value

The **explain_snprintf_or_die** function only returns on success, see **[snprintf](https://linux.die.net/man/3/snprintf)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_snprintf_on_error** function always returns the value return by the wrapped **[snprintf](https://linux.die.net/man/3/snprintf)** (3) system call.

## Example

The **explain_snprintf_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_snprintf_or_die(data, data_size, format);
  ```

## See Also

**[snprintf](https://linux.die.net/man/3/snprintf)** (3)

: formatted output conversion

**[explain_snprintf](https://linux.die.net/man/3/explain_snprintf)** (3)
: explain **[snprintf](https://linux.die.net/man/3/snprintf)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)