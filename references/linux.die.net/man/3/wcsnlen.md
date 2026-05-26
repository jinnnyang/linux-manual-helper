---
title: wcsnlen(3) - Linux man page
source: "https://linux.die.net/man/3/wcsnlen"
---

# wcsnlen(3) - Linux man page

## Name

wcsnlen - determine the length of a fixed-size wide-character string

## Synopsis

```
#include <wchar.h>

size_t wcsnlen(const wchar_t *  s  , size_t   maxlen  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**wcsnlen** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _GNU_SOURCE

## Description

The **wcsnlen** () function is the wide-character equivalent of the **[strnlen](https://linux.die.net/man/3/strnlen)** (3) function. It returns the number of wide-characters in the string pointed to by *s* , not including the terminating null wide character (L'\0'), but at most *maxlen* wide characters (note: this parameter is not a byte count). In doing this, **wcsnlen** () looks only at the first *maxlen* wide characters at *s* and never beyond *s+maxlen* .

## Return Value

The **wcsnlen** () function returns ***wcslen** (s)* , if that is less than *maxlen* , or *maxlen* if there is no null wide character among the first *maxlen* wide characters pointed to by *s* .

## Versions

The **wcsnlen** () function is provided in glibc since version 2.1.

## Conforming To

POSIX.1-2008.

## See Also

**[strnlen](https://linux.die.net/man/3/strnlen)** (3), **[wcslen](https://linux.die.net/man/3/wcslen)** (3)

## Referenced By

**[strlen](https://linux.die.net/man/3/strlen)** (3)