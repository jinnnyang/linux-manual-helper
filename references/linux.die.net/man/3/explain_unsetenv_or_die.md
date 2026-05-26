---
title: explain_unsetenv_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_unsetenv_or_die"
---

# explain_unsetenv_or_die(3) - Linux man page

## Name

explain_unsetenv_or_die - remove an environment variable and report errors

## Synopsis

#include <libexplain/unsetenv.h>  
void explain_unsetenv_or_die(const char *name);  
int explain_unsetenv_on_error(const char *name);

## Description

The **explain_unsetenv_or_die** function is used to call the **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_unsetenv](https://linux.die.net/man/3/explain_unsetenv)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_unsetenv_on_error** function is used to call the **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_unsetenv](https://linux.die.net/man/3/explain_unsetenv)** (3) function, but still returns to the caller.

*name*

The name, exactly as to be passed to the **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) system call.

## Return Value

The **explain_unsetenv_or_die** function only returns on success, see **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_unsetenv_on_error** function always returns the value return by the wrapped **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) system call.

## Example

The **explain_unsetenv_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_unsetenv_or_die(name);
  ```

## See Also

**[unsetenv](https://linux.die.net/man/3/unsetenv)** (3)

: change or add an environment variable

**[explain_unsetenv](https://linux.die.net/man/3/explain_unsetenv)** (3)
: explain **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)