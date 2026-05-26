---
title: explain_fputc_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fputc_or_die"
---

# explain_fputc_or_die(3) - Linux man page

## Name

explain_fputc_or_die - output of characters and report errors

## Synopsis

#include <libexplain/fputc.h>  
void explain_fputc_or_die(int c, FILE *fp);

## Description

The **explain_fputc_or_die** function is used to call the **[fputc](https://linux.die.net/man/3/fputc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_fputc](https://linux.die.net/man/3/explain_fputc)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fputc_or_die(c, fp);
  ```

*c*

The c, exactly as to be passed to the **[fputc](https://linux.die.net/man/3/fputc)** (3) system call.

*fp*

The fp, exactly as to be passed to the **[fputc](https://linux.die.net/man/3/fputc)** (3) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[fputc](https://linux.die.net/man/3/fputc)** (3)

: output of characters

**[explain_fputc](https://linux.die.net/man/3/explain_fputc)** (3)
: explain **[fputc](https://linux.die.net/man/3/fputc)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)