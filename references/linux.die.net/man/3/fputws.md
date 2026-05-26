---
title: "fputws(3): wide-char string to FILE stream - Linux man page"
source: "https://linux.die.net/man/3/fputws"
---

# fputws(3) - Linux man page

## Name

fputws - write a wide-character string to a FILE stream

## Synopsis

```
#include <wchar.h>
int fputws(const wchar_t *ws, FILE *stream);
```

## Description

The **fputws** () function is the wide-character equivalent of the ***[fputs](https://linux.die.net/man/3/fputs)** (3)* function. It writes the wide-character string starting at *ws* , up to but not including the terminating null wide character (Laq\0aq), to *stream* .

For a nonlocking counterpart, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

The **fputws** () function returns a nonnegative integer if the operation was successful, or -1 to indicate an error.

## Conforming to

C99, POSIX.1-2001.

## Notes

The behavior of **fputws** () depends on the **LC_CTYPE** category of the current locale.

In the absence of additional information passed to the ***[fopen](https://linux.die.net/man/3/fopen)** (3)* call, it is reasonable to expect that **fputws** () will actually write the multibyte string corresponding to the wide-character string *ws* .

## See Also

***[fputwc](https://linux.die.net/man/3/fputwc)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[putc](https://linux.die.net/man/3/putc)** (3)