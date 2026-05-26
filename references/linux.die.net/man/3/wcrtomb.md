---
title: wcrtomb(3) - Linux man page
source: "https://linux.die.net/man/3/wcrtomb"
---

# wcrtomb(3) - Linux man page

## Name

wcrtomb - convert a wide character to a multibyte sequence

## Synopsis

```
#include <wchar.h>
size_t wcrtomb(char *s, wchar_t wc, mbstate_t *ps);
```

## Description

The main case for this function is when *s* is not NULL and *wc* is not a null wide character (Laq\0aq). In this case, the **wcrtomb** () function converts the wide character *wc* to its multibyte representation and stores it at the beginning of the character array pointed to by *s* . It updates the shift state **ps* , and returns the length of said multibyte representation, that is, the number of bytes written at *s* .

A different case is when *s* is not NULL, but *wc* is a null wide character (Laq\0aq). In this case the **wcrtomb** () function stores at the character array pointed to by *s* the shift sequence needed to bring **ps* back to the initial state, followed by a aq\0aq byte. It updates the shift state **ps* (i.e., brings it into the initial state), and returns the length of the shift sequence plus one, that is, the number of bytes written at *s* .

A third case is when *s* is NULL. In this case *wc* is ignored, and the

function effectively returns

wcrtomb(buf, Laq\0aq, ps)

where *buf* is an internal anonymous buffer.

In all of the above cases, if *ps* is a NULL pointer, a static anonymous state only known to the **wcrtomb** () function is used instead.

## Return Value

The **wcrtomb** () function returns the number of bytes that have been or would have been written to the byte array at *s* . If *wc* can not be represented as a multibyte sequence (according to the current locale), *(size_t) -1* is returned, and *errno* set to **EILSEQ** .

## Conforming to

C99.

## Notes

The behavior of **wcrtomb** () depends on the **LC_CTYPE** category of the current locale.

Passing NULL as *ps* is not multithread safe.

## See Also

***[wcsrtombs](https://linux.die.net/man/3/wcsrtombs)** (3)*

## Referenced By

**[printf](https://linux.die.net/man/3/printf)** (3), **[wctob](https://linux.die.net/man/3/wctob)** (3), **[wctomb](https://linux.die.net/man/3/wctomb)** (3)