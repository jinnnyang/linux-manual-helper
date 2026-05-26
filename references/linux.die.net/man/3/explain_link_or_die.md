---
title: explain_link_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_link_or_die"
---

# explain_link_or_die(3) - Linux man page

## Name

explain_link_or_die - make a new name for a file and report errors

## Synopsis

#include <libexplain/link.h>  
void explain_link_or_die(const char *oldpath, const char *newpath);

## Description

The **explain_link_or_die** function is used to call the **[link](https://linux.die.net/man/2/link)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_link](https://linux.die.net/man/3/explain_link)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_link_or_die(oldpath, newpath);
  ```

*oldpath*

The oldpath, exactly as to be passed to the **[link](https://linux.die.net/man/2/link)** (2) system call.

*newpath*

The newpath, exactly as to be passed to the **[link](https://linux.die.net/man/2/link)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[link](https://linux.die.net/man/2/link)** (2)

make a new name for a file
**[explain_link](https://linux.die.net/man/3/explain_link)** (3)
: explain **[link](https://linux.die.net/man/2/link)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)