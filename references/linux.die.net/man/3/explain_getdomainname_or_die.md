---
title: explain_getdomainname_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getdomainname_or_die"
---

# explain_getdomainname_or_die(3) - Linux man page

## Name

explain_getdomainname_or_die - get domain name and report errors

## Synopsis

#include <libexplain/getdomainname.h>  
void explain_getdomainname_or_die(char *data, size_t data_size);  
int explain_getdomainname_on_error(char *data, size_t data_size);

## Description

The **explain_getdomainname_or_die** function is used to call the **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getdomainname](https://linux.die.net/man/3/explain_getdomainname)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_getdomainname_on_error** function is used to call the **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_getdomainname](https://linux.die.net/man/3/explain_getdomainname)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call.

## Return Value

The **explain_getdomainname_or_die** function only returns on success, see **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_getdomainname_on_error** function always returns the value return by the wrapped **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call.

## Example

The **explain_getdomainname_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_getdomainname_or_die(data, data_size);
  ```

## See Also

**[getdomainname](https://linux.die.net/man/2/getdomainname)** (2)

: get domain name

**[explain_getdomainname](https://linux.die.net/man/3/explain_getdomainname)** (3)
: explain **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)