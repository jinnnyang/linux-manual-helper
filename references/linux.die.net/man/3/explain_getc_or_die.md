---
title: explain_getc_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_getc_or_die"
---

# explain_getc_or_die(3) - Linux man page

## Name

explain_getc_or_die - input of characters and report errors

## Synopsis

#include <libexplain/getc.h>  
int explain_getc_or_die(FILE *fp);

## Description

The **explain_getc_or_die** function is used to call the **[getc](https://linux.die.net/man/3/getc)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_getc](https://linux.die.net/man/3/explain_getc)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  int c = explain_getc_or_die(fp);
  ```

*fp*

The fp, exactly as to be passed to the **[getc](https://linux.die.net/man/3/getc)** (3) system call.
Returns:
: This function only returns on success, and returns the next character or EOF at end of input. On failure, prints an explanation and exits.

## See Also

**[getc](https://linux.die.net/man/3/getc)** (3)

input of characters
**[explain_getc](https://linux.die.net/man/3/explain_getc)** (3)
: explain **[getc](https://linux.die.net/man/3/getc)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)