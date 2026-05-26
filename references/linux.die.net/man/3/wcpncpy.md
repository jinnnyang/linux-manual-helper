---
title: wcpncpy(3) - Linux man page
source: "https://linux.die.net/man/3/wcpncpy"
---

# wcpncpy(3) - Linux man page

## Name

wcpncpy - copy a fixed-size string of wide characters, returning a pointer to its end

## Synopsis

```
#include <wchar.h>

wchar_t *wcpncpy(wchar_t *  dest  , const wchar_t *  src  , size_t   n  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**wcpncpy** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _GNU_SOURCE

## Description

The **wcpncpy** () function is the wide-character equivalent of the **[stpncpy](https://linux.die.net/man/3/stpncpy)** (3) function. It copies at most *n* wide characters from the wide-character string pointed to by *src* , including the terminating null wide (L'\0'), to the array pointed to by *dest* . Exactly *n* wide characters are written at *dest* . If the length *wcslen(src)* is smaller than *n* , the remaining wide characters in the array pointed to by *dest* are filled with L'\0' characters. If the length *wcslen(src)* is greater or equal to *n* , the string pointed to by *dest* will not be L'\0' terminated.

The strings may not overlap.

The programmer must ensure that there is room for at least *n* wide characters at *dest* .

## Return Value

**wcpncpy** () returns a pointer to the last wide character written, that is, *dest + n - 1* .

## Conforming To

POSIX.1-2008.

## See Also

**[stpncpy](https://linux.die.net/man/3/stpncpy)** (3), **[wcsncpy](https://linux.die.net/man/3/wcsncpy)** (3)