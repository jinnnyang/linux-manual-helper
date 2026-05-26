---
title: "wcscat(3): concatenate two wide-char strings - Linux man page"
source: "https://linux.die.net/man/3/wcscat"
---

# wcscat(3) - Linux man page

## Name

wcscat - concatenate two wide-character strings

## Synopsis

```
#include <wchar.h>
wchar_t *wcscat(wchar_t *dest, const wchar_t *src);
```

## Description

The **wcscat** () function is the wide-character equivalent of the ***[strcat](https://linux.die.net/man/3/strcat)** (3)* function. It copies the wide-character string pointed to by *src* , including the terminating null wide character (Laq\0aq), to the end of the wide-character string pointed to by *dest* .

The strings may not overlap.

The programmer must ensure that there is room for at least *wcslen(dest) + wcslen(src) + 1* wide characters at *dest* .

## Return Value

**wcscat** () returns *dest* .

## Conforming to

C99.

## See Also

***[strcat](https://linux.die.net/man/3/strcat)** (3)* , ***[wcpcpy](https://linux.die.net/man/3/wcpcpy)** (3)* , ***[wcscpy](https://linux.die.net/man/3/wcscpy)** (3)* , ***[wcsncat](https://linux.die.net/man/3/wcsncat)** (3)*