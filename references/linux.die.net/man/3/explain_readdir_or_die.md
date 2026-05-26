---
title: explain_readdir_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_readdir_or_die"
---

# explain_readdir_or_die(3) - Linux man page

## Name

explain_readdir_or_die - read directory entry and report errors

## Synopsis

#include <libexplain/readdir.h>  
struct dirent *explain_readdir_or_die(DIR *dir);

## Description

The **explain_readdir_or_die** function is used to call the **[readdir](https://linux.die.net/man/2/readdir)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_readdir](https://linux.die.net/man/3/explain_readdir)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_readdir_or_die(dir);
  ```

*dir*

The dir, exactly as to be passed to the **[readdir](https://linux.die.net/man/2/readdir)** (2) system call.
Returns:
: a pointer to a dirent structure, or NULL if end-of-file is reached. On failure, prints an explanation and exits.

## See Also

**[readdir](https://linux.die.net/man/2/readdir)** (2)

: read directory entry

**[explain_readdir](https://linux.die.net/man/3/explain_readdir)** (3)
: explain **[readdir](https://linux.die.net/man/2/readdir)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)