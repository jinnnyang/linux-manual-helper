---
title: "ftello(3): seek to/report file position - Linux man page"
source: "https://linux.die.net/man/3/ftello"
---

# ftello(3) - Linux man page

## Name

fseeko, ftello - seek to or report file position

## Synopsis

```
#include <stdio.h>
int fseeko(FILE *stream, off_t offset, int whence);
off_t ftello(FILE *stream);
```

## Description

The **fseeko** () and **ftello** () functions are identical to ***[fseek](https://linux.die.net/man/3/fseek)** (3)* and ***[ftell](https://linux.die.net/man/3/ftell)** (3)* (see ***[fseek](https://linux.die.net/man/3/fseek)** (3)* ), respectively, except that the *offset* argument of **fseeko** () and the return value of **ftello** () is of type *off_t* instead of *long* .

On many architectures both *off_t* and *long* are 32-bit types, but compilation with

> ```
> #define _FILE_OFFSET_BITS 64
> ```

will turn *off_t* into a 64-bit type.

## Return Value

On successful completion, **fseeko** () returns 0, while **ftello** () returns the current offset. Otherwise, -1 is returned and *errno* is set to indicate the error.

## Errors

See the ERRORS in ***[fseek](https://linux.die.net/man/3/fseek)** (3)* .

## Conforming to

SUSv2, POSIX.1-2001.

## Notes

These functions are found on System V-like systems. They are not present in libc4, libc5, glibc 2.0 but are available since glibc 2.1.

## See Also

***[fseek](https://linux.die.net/man/3/fseek)** (3)*