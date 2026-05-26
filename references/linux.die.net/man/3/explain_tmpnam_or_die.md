---
title: explain_tmpnam_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_tmpnam_or_die"
---

# explain_tmpnam_or_die(3) - Linux man page

## Name

explain_tmpnam_or_die - create a name for a temporary file and report errors

## Synopsis

#include <libexplain/tmpnam.h>  
char *explain_tmpnam_or_die(char *pathname);  
char *explain_tmpnam_on_error(char *pathname);

## Description

The **explain_tmpnam_or_die** function is used to call the **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tmpnam](https://linux.die.net/man/3/explain_tmpnam)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_tmpnam_on_error** function is used to call the **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tmpnam](https://linux.die.net/man/3/explain_tmpnam)** (3) function, but still returns to the caller.

*pathname*
: The pathname, exactly as to be passed to the **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) system call.

## Return Value

The **explain_tmpnam_or_die** function only returns on success, see **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_tmpnam_on_error** function always returns the value return by the wrapped **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) system call.

## Example

The **explain_tmpnam_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  char *result = explain_tmpnam_or_die(pathname);
  ```

## See Also

**[tmpnam](https://linux.die.net/man/3/tmpnam)** (3)

: create a name for a temporary file

**[explain_tmpnam](https://linux.die.net/man/3/explain_tmpnam)** (3)
: explain **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)