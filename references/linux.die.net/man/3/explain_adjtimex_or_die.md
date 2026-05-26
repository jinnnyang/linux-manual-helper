---
title: explain_adjtimex_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_adjtimex_or_die"
---

# explain_adjtimex_or_die(3) - Linux man page

## Name

explain_adjtimex_or_die - tune kernel clock and report errors

## Synopsis

#include <libexplain/adjtimex.h>  
int explain_adjtimex_or_die(struct timex *data);  
int explain_adjtimex_on_error(struct timex *data);

## Description

The **explain_adjtimex_or_die** function is used to call the **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_adjtimex](https://linux.die.net/man/3/explain_adjtimex)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_adjtimex_on_error** function is used to call the **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_adjtimex](https://linux.die.net/man/3/explain_adjtimex)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) system call.

## Return Value

The **explain_adjtimex_or_die** function only returns on success, see **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_adjtimex_on_error** function always returns the value return by the wrapped **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) system call.

## Example

The **explain_adjtimex_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_adjtimex_or_die(data);
  ```

## See Also

**[adjtimex](https://linux.die.net/man/2/adjtimex)** (2)

: tune kernel clock

**[explain_adjtimex](https://linux.die.net/man/3/explain_adjtimex)** (3)
: explain **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)