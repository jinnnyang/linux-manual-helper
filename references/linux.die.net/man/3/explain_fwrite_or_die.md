---
title: explain_fwrite_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fwrite_or_die"
---

# explain_fwrite_or_die(3) - Linux man page

## Name

explain_fwrite_or_die - binary stream output and report errors

## Synopsis

#include <libexplain/fwrite.h>  
size_t explain_fwrite_or_die(const void *ptr, size_t size, size_t nmemb, FILE *fp);

## Description

The **explain_fwrite_or_die** function is used to call the **[fwrite](https://linux.die.net/man/3/fwrite)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fwrite](https://linux.die.net/man/3/explain_fwrite)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  size_t result = explain_fwrite_or_die(ptr, size, nmemb, fp);
  ```

*ptr*

The ptr, exactly as to be passed to the **[fwrite](https://linux.die.net/man/3/fwrite)** (3) system call.

*size*

The size, exactly as to be passed to the **[fwrite](https://linux.die.net/man/3/fwrite)** (3) system call.

*nmemb*

The nmemb, exactly as to be passed to the **[fwrite](https://linux.die.net/man/3/fwrite)** (3) system call.

*fp*

The fp, exactly as to be passed to the **[fwrite](https://linux.die.net/man/3/fwrite)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[fwrite](https://linux.die.net/man/3/fwrite)** (3)

: binary stream output

**[explain_fwrite](https://linux.die.net/man/3/explain_fwrite)** (3)
: explain **[fwrite](https://linux.die.net/man/3/fwrite)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)