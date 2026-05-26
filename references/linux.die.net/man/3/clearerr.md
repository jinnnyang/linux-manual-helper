---
title: "clearerr(3): check/reset stream status - Linux man page"
source: "https://linux.die.net/man/3/clearerr"
---

# clearerr(3) - Linux man page

## Name

clearerr, feof, ferror, fileno - check and reset stream status

## Synopsis

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**void clearerr(FILE *** *stream* **);**

**int feof(FILE *** *stream* **);**

**int ferror(FILE *** *stream* **);**

**int fileno(FILE *** *stream* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fileno** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

The function **clearerr** () clears the end-of-file and error indicators for the stream pointed to by *stream* .

The function **feof** () tests the end-of-file indicator for the stream pointed to by *stream* , returning nonzero if it is set. The end-of-file indicator can only be cleared by the function **clearerr** ().

The function **ferror** () tests the error indicator for the stream pointed to by *stream* , returning nonzero if it is set. The error indicator can only be reset by the **clearerr** () function.

The function **fileno** () examines the argument *stream* and returns its integer descriptor.

For nonlocking counterparts, see **[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3).

## Errors

These functions should not fail and do not set the external variable *errno* . (However, in case **fileno** () detects that its argument is not a valid stream, it must return -1 and set *errno* to **EBADF** .)

## Conforming To

The functions **clearerr** (), **feof** (), and **ferror** () conform to C89 and C99.

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[fdopen](https://linux.die.net/man/3/fdopen)** (3), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)

## Referenced By

**[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[fseek](https://linux.die.net/man/3/fseek)** (3), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1)