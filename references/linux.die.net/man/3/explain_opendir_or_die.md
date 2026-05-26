---
title: explain_opendir_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_opendir_or_die"
---

# explain_opendir_or_die(3) - Linux man page

## Name

explain_opendir_or_die - open a directory and report errors

## Synopsis

#include <libexplain/opendir.h>  
DIR *explain_opendir_or_die(const char *pathname);

## Description

The **explain_opendir_or_die** function is used to call the **[opendir](https://linux.die.net/man/3/opendir)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_opendir](https://linux.die.net/man/3/explain_opendir)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  DIR *dir = explain_opendir_or_die(pathname);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[opendir](https://linux.die.net/man/3/opendir)** (3) system call.

Returns:
: On success, a pointer to the directory stream. On failure, prints an explanation and exits, does not return.

## See Also

**[opendir](https://linux.die.net/man/3/opendir)** (3)

: open a directory

**[explain_opendir](https://linux.die.net/man/3/explain_opendir)** (3)
: explain **[opendir](https://linux.die.net/man/3/opendir)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)