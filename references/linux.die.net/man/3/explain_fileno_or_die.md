---
title: explain_fileno_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fileno_or_die"
---

# explain_fileno_or_die(3) - Linux man page

## Name

explain_fileno_or_die - check and reset stream status and report errors

## Synopsis

#include <libexplain/fileno.h>  
int explain_fileno_or_die(FILE *fp);  
int explain_fileno_on_error(FILE *fp);

## Description

The **explain_fileno_or_die** function is used to call the **[fileno](https://linux.die.net/man/3/fileno)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fileno](https://linux.die.net/man/3/explain_fileno)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fileno_on_error** function is used to call the **[fileno](https://linux.die.net/man/3/fileno)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fileno](https://linux.die.net/man/3/explain_fileno)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fileno](https://linux.die.net/man/3/fileno)** (3) system call.

## Return Value

The **explain_fileno_or_die** function only returns on success, see **[fileno](https://linux.die.net/man/3/fileno)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fileno_on_error** function always returns the value return by the wrapped **[fileno](https://linux.die.net/man/3/fileno)** (3) system call.

## Example

The **explain_fileno_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fileno_or_die(fp);
  ```

## See Also

**[fileno](https://linux.die.net/man/3/fileno)** (3)

: check and reset stream status

**[explain_fileno](https://linux.die.net/man/3/explain_fileno)** (3)
: explain **[fileno](https://linux.die.net/man/3/fileno)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)