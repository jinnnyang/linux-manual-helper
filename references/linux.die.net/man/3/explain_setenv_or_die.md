---
title: explain_setenv_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_setenv_or_die"
---

# explain_setenv_or_die(3) - Linux man page

## Name

explain_setenv_or_die - change or add an environment variable and report errors

## Synopsis

#include <libexplain/setenv.h>  
void explain_setenv_or_die(const char *name, const char *value, int overwrite);  
int explain_setenv_on_error(const char *name, const char *value, int overwrite);

## Description

The **explain_setenv_or_die** function is used to call the **[setenv](https://linux.die.net/man/3/setenv)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setenv](https://linux.die.net/man/3/explain_setenv)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_setenv_on_error** function is used to call the **[setenv](https://linux.die.net/man/3/setenv)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_setenv](https://linux.die.net/man/3/explain_setenv)** (3) function, but still returns to the caller.

*name*

The name, exactly as to be passed to the **[setenv](https://linux.die.net/man/3/setenv)** (3) system call.

*value*

The value, exactly as to be passed to the **[setenv](https://linux.die.net/man/3/setenv)** (3) system call.
*overwrite*
: The overwrite, exactly as to be passed to the **[setenv](https://linux.die.net/man/3/setenv)** (3) system call.

## Return Value

The **explain_setenv_or_die** function only returns on success, see **[setenv](https://linux.die.net/man/3/setenv)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_setenv_on_error** function always returns the value return by the wrapped **[setenv](https://linux.die.net/man/3/setenv)** (3) system call.

## Example

The **explain_setenv_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_setenv_or_die(name, value, overwrite);
  ```

## See Also

**[setenv](https://linux.die.net/man/3/setenv)** (3)

: change or add an environment variable

**[explain_setenv](https://linux.die.net/man/3/explain_setenv)** (3)
: explain **[setenv](https://linux.die.net/man/3/setenv)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)