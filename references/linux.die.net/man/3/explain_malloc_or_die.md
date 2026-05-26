---
title: explain_malloc_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_malloc_or_die"
---

# explain_malloc_or_die(3) - Linux man page

## Name

explain_malloc_or_die - Allocate and free dynamic memory and report errors

## Synopsis

#include <libexplain/malloc.h>  
void *explain_malloc_or_die(size_t size);

## Description

The **explain_malloc_or_die** function is used to call the **[malloc](https://linux.die.net/man/3/malloc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_malloc](https://linux.die.net/man/3/explain_malloc)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  void *result = explain_malloc_or_die(size);
  ```

*size*

The size, exactly as to be passed to the **[malloc](https://linux.die.net/man/3/malloc)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[malloc](https://linux.die.net/man/3/malloc)** (3)

: Allocate and free dynamic memory

**[explain_malloc](https://linux.die.net/man/3/explain_malloc)** (3)
: explain **[malloc](https://linux.die.net/man/3/malloc)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)