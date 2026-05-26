---
title: "towupper(3): convert wide char to uppercase - Linux man page"
source: "https://linux.die.net/man/3/towupper"
---

# towupper(3) - Linux man page

## Name

towupper - convert a wide character to uppercase

## Synopsis

```
#include <wctype.h>
wint_t towupper(wint_t wc);
```

## Description

The **towupper** () function is the wide-character equivalent of the ***[toupper](https://linux.die.net/man/3/toupper)** (3)* function. If *wc* is a wide character, it is converted to uppercase. Characters which do not have case are returned unchanged. If *wc* is **WEOF** , **WEOF** is returned.

## Return Value

The **towupper** () function returns the uppercase equivalent of *wc* , or **WEOF** if *wc* is **WEOF** .

## Conforming to

C99.

## Notes

The behavior of **towupper** () depends on the **LC_CTYPE** category of the current locale.

This function is not very appropriate for dealing with Unicode characters, because Unicode knows about three cases: upper, lower and title case.

## See Also

***[iswupper](https://linux.die.net/man/3/iswupper)** (3)* , ***[towctrans](https://linux.die.net/man/3/towctrans)** (3)* , ***[towlower](https://linux.die.net/man/3/towlower)** (3)*

## Referenced By

**[tolower](https://linux.die.net/man/3/tolower)** (3), **[wcscasecmp](https://linux.die.net/man/3/wcscasecmp)** (3), **[wcsncasecmp](https://linux.die.net/man/3/wcsncasecmp)** (3)