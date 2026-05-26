---
title: explain_fopen_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fopen_or_die"
---

# explain_fopen_or_die(3) - Linux man page

## Name

explain_fopen_or_die - open file and report errors

## Synopsis

#include <libexplain/fopen.h>

FILE *explain_fopen_or_die(const char *pathname, const char *flags);

## Description

The **explain_fopen_or_die** () function opens the file whose name is the string pointed to by pathname and associates a stream with it. See **[fopen](https://linux.die.net/man/3/fopen)** (3) for more information.

This is a quick and simple way for programs to constitently report file open errors in a consistent and detailed fahion.

## Return Value

Upon successful completion **explain_fopen_or_die** returns a *FILE* pointer.

If an error occurs, **explain_fopen** will be called to explain the error, which will be printed onto *stderr* , and then the process will terminate by calling exit(EXIT_FAILURE).

## See Also

**[fopen](https://linux.die.net/man/3/fopen)** (3)

: stream open functions

**[explain_fopen](https://linux.die.net/man/3/explain_fopen)** (3)
: explain **[fopen](https://linux.die.net/man/3/fopen)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>