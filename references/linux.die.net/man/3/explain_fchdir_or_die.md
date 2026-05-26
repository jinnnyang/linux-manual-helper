---
title: explain_fchdir_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fchdir_or_die"
---

# explain_fchdir_or_die(3) - Linux man page

## Name

explain_fchdir_or_die - change directory and report errors

## Synopsis

#include <libexplian/fchdir.h>  
void explain_fchdir_or_die(int fildes);

## Description

The explain_fchdir_or_die function is used to change directory via the **[fchdir](https://linux.die.net/man/2/fchdir)** (2) system call. On failure, it prints an error message on stderr via **[explain_fchdir](https://linux.die.net/man/3/explain_fchdir)** (3), and exits.

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fchdir_or_die(fildes);
  ```

*fildes*

exactly as to be passed to the **[fchdir](https://linux.die.net/man/2/fchdir)** (2) system call.

## See Also

**[fchdir](https://linux.die.net/man/3/fchdir)** (3)

: change working directory

**[explain_fchdir](https://linux.die.net/man/3/explain_fchdir)** (3)
: report **[fchdir](https://linux.die.net/man/2/fchdir)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>