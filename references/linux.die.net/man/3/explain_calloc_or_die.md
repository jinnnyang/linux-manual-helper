---
title: explain_calloc_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_calloc_or_die"
---

# explain_calloc_or_die(3) - Linux man page

## Name

explain_calloc_or_die - Allocate and clear memory and report errors

## Synopsis

#include <libexplain/calloc.h>  
void *explain_calloc_or_die(size_t nmemb, size_t size);  
void *explain_calloc_on_error(size_t nmemb, size_t size);

## Description

The **explain_calloc_or_die** function is used to call the **[calloc](https://linux.die.net/man/3/calloc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_calloc](https://linux.die.net/man/3/explain_calloc)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_calloc_on_error** function is used to call the **[calloc](https://linux.die.net/man/3/calloc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_calloc](https://linux.die.net/man/3/explain_calloc)** (3) function, but still returns to the caller.

*nmemb*

The nmemb, exactly as to be passed to the **[calloc](https://linux.die.net/man/3/calloc)** (3) system call.

*size*

The size, exactly as to be passed to the **[calloc](https://linux.die.net/man/3/calloc)** (3) system call.

## Return Value

The **explain_calloc_or_die** function only returns on success, see **[calloc](https://linux.die.net/man/3/calloc)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_calloc_on_error** function always returns the value return by the wrapped **[calloc](https://linux.die.net/man/3/calloc)** (3) system call.

## Example

The **explain_calloc_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  void *result = explain_calloc_or_die(nmemb, size);
  ```

## See Also

**[calloc](https://linux.die.net/man/3/calloc)** (3)

: Allocate and clear memory

**[explain_calloc](https://linux.die.net/man/3/explain_calloc)** (3)
: explain **[calloc](https://linux.die.net/man/3/calloc)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)