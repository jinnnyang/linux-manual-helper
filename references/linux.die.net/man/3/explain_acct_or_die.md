---
title: explain_acct_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_acct_or_die"
---

# explain_acct_or_die(3) - Linux man page

## Name

explain_acct_or_die - switch process accounting on or off and report errors

## Synopsis

#include <libexplain/acct.h>  
void explain_acct_or_die(const char *pathname);  
int explain_acct_on_error(const char *pathname))

## Description

The **explain_acct_or_die** function is used to call the **[acct](https://linux.die.net/man/2/acct)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_acct](https://linux.die.net/man/3/explain_acct)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_acct_on_error** function is used to call the **[acct](https://linux.die.net/man/2/acct)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_acct](https://linux.die.net/man/3/explain_acct)** (3) function, but still returns to the caller.

*pathname*
: The pathname, exactly as to be passed to the **[acct](https://linux.die.net/man/2/acct)** (2) system call.

## Return Value

The **explain_acct_or_die** function only returns on success, see **[acct](https://linux.die.net/man/2/acct)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_acct_on_error** function always returns the value return by the wrapped **[acct](https://linux.die.net/man/2/acct)** (2) system call.

## Example

The **explain_acct_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_acct_or_die(pathname);
  ```

## See Also

**[acct](https://linux.die.net/man/2/acct)** (2)

switch process accounting on or off
**[explain_acct](https://linux.die.net/man/3/explain_acct)** (3)
: explain **[acct](https://linux.die.net/man/2/acct)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)