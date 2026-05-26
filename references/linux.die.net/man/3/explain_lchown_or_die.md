---
title: explain_lchown_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_lchown_or_die"
---

# explain_lchown_or_die(3) - Linux man page

## Name

explain_lchown_or_die - change ownership of a file and report errors

## Synopsis

#include <libexplain/lchown.h>  
void explain_lchown_or_die(const char *pathname, int owner, int group);

## Description

The **explain_lchown_or_die** function is used to call the **[lchown](https://linux.die.net/man/2/lchown)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_lchown](https://linux.die.net/man/3/explain_lchown)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_lchown_or_die(pathname, owner, group);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[lchown](https://linux.die.net/man/2/lchown)** (2) system call.

*owner*

The owner, exactly as to be passed to the **[lchown](https://linux.die.net/man/2/lchown)** (2) system call.

*group*

The group, exactly as to be passed to the **[lchown](https://linux.die.net/man/2/lchown)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[lchown](https://linux.die.net/man/2/lchown)** (2)

: change ownership of a file

**[explain_lchown](https://linux.die.net/man/3/explain_lchown)** (3)
: explain **[lchown](https://linux.die.net/man/2/lchown)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)