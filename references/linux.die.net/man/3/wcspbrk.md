---
title: wcspbrk(3) - Linux man page
source: "https://linux.die.net/man/3/wcspbrk"
---

# wcspbrk(3) - Linux man page

## Name

wcspbrk - search a wide-character string for any of a set of wide characters

## Synopsis

```
#include <wchar.h>
wchar_t *wcspbrk(const wchar_t *wcs, const wchar_t *accept);
```

## Description

The **wcspbrk** () function is the wide-character equivalent of the ***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* function. It searches for the first occurrence in the wide-character string pointed to by *wcs* of any of the characters in the wide-character string pointed to by *accept* .

## Return Value

The **wcspbrk** () function returns a pointer to the first occurrence in *wcs* of any of the characters listed in *accept* . If *wcs* contains none of these characters, NULL is returned.

## Conforming to

C99.

## See Also

***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* , ***[wcschr](https://linux.die.net/man/3/wcschr)** (3)* , ***[wcscspn](https://linux.die.net/man/3/wcscspn)** (3)*