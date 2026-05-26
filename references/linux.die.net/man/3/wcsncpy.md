---
title: "wcsncpy(3): copy fixed-size string of wide char - Linux man page"
source: "https://linux.die.net/man/3/wcsncpy"
---

# wcsncpy(3) - Linux man page

## Name

wcsncpy - copy a fixed-size string of wide characters

## Synopsis

```
#include <wchar.h>
wchar_t *wcsncpy(wchar_t *dest, const wchar_t *src, size_t n);
```

## Description

The **wcsncpy** () function is the wide-character equivalent of the ***[strncpy](https://linux.die.net/man/3/strncpy)** (3)* function. It copies at most *n* wide characters from the wide-character string pointed to by *src* , including the terminating null wide character (Laq\0aq), to the array pointed to by *dest* . Exactly *n* wide characters are written at *dest* . If the length *wcslen(src)* is smaller than *n* , the remaining wide characters in the array pointed to by *dest* are filled with null wide characters. If the length *wcslen(src)* is greater or equal to *n* , the string pointed to by *dest* will not be terminated by a null wide character.

The strings may not overlap.

The programmer must ensure that there is room for at least *n* wide characters at *dest* .

## Return Value

**wcsncpy** () returns *dest* .

## Conforming to

C99.

## See Also

***[strncpy](https://linux.die.net/man/3/strncpy)** (3)*

## Referenced By

**[strcpy](https://linux.die.net/man/3/strcpy)** (3), **[wcpncpy](https://linux.die.net/man/3/wcpncpy)** (3)