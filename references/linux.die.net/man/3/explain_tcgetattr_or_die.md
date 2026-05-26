---
title: explain_tcgetattr_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_tcgetattr_or_die"
---

# explain_tcgetattr_or_die(3) - Linux man page

## Name

explain_tcgetattr_or_die - get terminal parameters and report errors

## Synopsis

#include <libexplain/tcgetattr.h>  
void explain_tcgetattr_or_die(int fildes, struct termios *data);  
int explain_tcgetattr_on_error(int fildes, struct termios *data);

## Description

The **explain_tcgetattr_or_die** function is used to call the **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcgetattr](https://linux.die.net/man/3/explain_tcgetattr)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_tcgetattr_on_error** function is used to call the **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tcgetattr](https://linux.die.net/man/3/explain_tcgetattr)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call.

*data*

The data, exactly as to be passed to the **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call.

## Return Value

The **explain_tcgetattr_or_die** function only returns on success, see **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_tcgetattr_on_error** function always returns the value return by the wrapped **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call.

## Example

The **explain_tcgetattr_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_tcgetattr_or_die(fildes, data);
  ```

## See Also

**[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3)

: get terminal parameters

**[explain_tcgetattr](https://linux.die.net/man/3/explain_tcgetattr)** (3)
: explain **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)