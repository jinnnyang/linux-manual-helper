---
title: explain_fgetpos_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fgetpos_or_die"
---

# explain_fgetpos_or_die(3) - Linux man page

## Name

explain_fgetpos_or_die - reposition a stream and report errors

## Synopsis

#include <libexplain/fgetpos.h>  
void explain_fgetpos_or_die(FILE *fp, fpos_t *pos);  
int explain_fgetpos_on_error(FILE *fp, fpos_t *pos);

## Description

The **explain_fgetpos_or_die** function is used to call the **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fgetpos](https://linux.die.net/man/3/explain_fgetpos)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fgetpos_on_error** function is used to call the **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fgetpos](https://linux.die.net/man/3/explain_fgetpos)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call.

*pos*

The pos, exactly as to be passed to the **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call.

## Return Value

The **explain_fgetpos_or_die** function only returns on success, see **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fgetpos_on_error** function always returns the value return by the wrapped **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call.

## Example

The **explain_fgetpos_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fgetpos_or_die(fp, pos);
  ```

## See Also

**[fgetpos](https://linux.die.net/man/3/fgetpos)** (3)

: reposition a stream

**[explain_fgetpos](https://linux.die.net/man/3/explain_fgetpos)** (3)
: explain **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)