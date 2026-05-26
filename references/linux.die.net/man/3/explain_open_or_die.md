---
title: "explain_open_or_die(3): open file/report errors - Linux man page"
source: "https://linux.die.net/man/3/explain_open_or_die"
---

# explain_open_or_die(3) - Linux man page

## Name

explain_open_or_die - open file and report errors

## Synopsis

#include <[fcntl.h](https://linux.die.net/include/fcntl.h)>  
#include <libexplain/open.h>

int explain_open_or_die(const char *pathname, int flags, int mode);

## Description

Given a pathname for a file, open() returns a file descriptor, a small, non-negative integer for use in subsequent system calls ( **[read](https://linux.die.net/man/2/read)** (2), **[write](https://linux.die.net/man/2/write)** (2), **[lseek](https://linux.die.net/man/2/lseek)** (2), **[fcntl](https://linux.die.net/man/2/fcntl)** (2), etc.). The file descriptor returned by a successful call will be the lowest-numbered file descriptor not currently open for the process. See **[open](https://linux.die.net/man/2/open)** (2) for more information.

## Return Value

On success, the new file descriptor is returned.

On error, a description of the error is obtained via **[explain_open](https://linux.die.net/man/3/explain_open)** (3), and printed on *stderr* . The process is the terminated via a call to the exit(EXIT_FAILURE) function.

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)