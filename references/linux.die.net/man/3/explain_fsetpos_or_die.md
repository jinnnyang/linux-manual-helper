---
title: explain_fsetpos_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fsetpos_or_die"
---

# explain_fsetpos_or_die(3) - Linux man page

## Name

explain_fsetpos_or_die - reposition a stream and report errors

## Synopsis

#include <libexplain/fsetpos.h>  
void explain_fsetpos_or_die(FILE *fp, fpos_t *pos);  
int explain_fsetpos_on_error(FILE *fp, fpos_t *pos);

## Description

The **explain_fsetpos_or_die** function is used to call the **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fsetpos](https://linux.die.net/man/3/explain_fsetpos)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fsetpos_on_error** function is used to call the **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fsetpos](https://linux.die.net/man/3/explain_fsetpos)** (3) function, but still returns to the caller.

*fp*

The fp, exactly as to be passed to the **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call.

*pos*

The pos, exactly as to be passed to the **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call.

## Return Value

The **explain_fsetpos_or_die** function only returns on success, see **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fsetpos_on_error** function always returns the value return by the wrapped **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call.

## Example

The **explain_fsetpos_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fsetpos_or_die(fp, pos);
  ```

## See Also

**[fsetpos](https://linux.die.net/man/3/fsetpos)** (3)

: reposition a stream

**[explain_fsetpos](https://linux.die.net/man/3/explain_fsetpos)** (3)
: explain **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)