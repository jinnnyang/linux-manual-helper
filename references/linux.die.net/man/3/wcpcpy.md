---
title: wcpcpy(3) - Linux man page
source: "https://linux.die.net/man/3/wcpcpy"
---

# wcpcpy(3) - Linux man page

## Name

wcpcpy - copy a wide-character string, returning a pointer to its end

## Synopsis

```
#include <wchar.h>

wchar_t *wcpcpy(wchar_t *  dest  , const wchar_t *  src  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**wcpcpy** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _GNU_SOURCE

## Description

The **wcpcpy** () function is the wide-character equivalent of the **[stpcpy](https://linux.die.net/man/3/stpcpy)** (3) function. It copies the wide-character string pointed to by *src* , including the terminating null wide character (L'\0'), to the array pointed to by *dest* .

The strings may not overlap.

The programmer must ensure that there is room for at least *wcslen(src)+1* wide characters at *dest* .

## Return Value

**wcpcpy** () returns a pointer to the end of the wide-character string *dest* , that is, a pointer to the terminating null wide character.

## Conforming To

POSIX.1-2008.

## See Also

**[strcpy](https://linux.die.net/man/3/strcpy)** (3), **[wcscpy](https://linux.die.net/man/3/wcscpy)** (3)

## Referenced By

**[wcscat](https://linux.die.net/man/3/wcscat)** (3)