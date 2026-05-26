---
title: explain_tcsendbreak_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_tcsendbreak_or_die"
---

# explain_tcsendbreak_or_die(3) - Linux man page

## Name

explain_tcsendbreak_or_die - send terminal line break and report errors

## Synopsis

#include <libexplain/tcsendbreak.h>  
void explain_tcsendbreak_or_die(int fildes, int duration);  
int explain_tcsendbreak_on_error(int fildes, int duration);

## Description

The **explain_tcsendbreak_or_die** function is used to call the **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcsendbreak](https://linux.die.net/man/3/explain_tcsendbreak)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_tcsendbreak_on_error** function is used to call the **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcsendbreak](https://linux.die.net/man/3/explain_tcsendbreak)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call.
*duration*
: The duration, exactly as to be passed to the **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call.

## Return Value

The **explain_tcsendbreak_or_die** function only returns on success, see **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_tcsendbreak_on_error** function always returns the value return by the wrapped **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call.

## Example

The **explain_tcsendbreak_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_tcsendbreak_or_die(fildes, duration);
  ```

## See Also

**[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3)

: send terminal line break

**[explain_tcsendbreak](https://linux.die.net/man/3/explain_tcsendbreak)** (3)
: explain **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)