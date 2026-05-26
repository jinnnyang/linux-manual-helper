---
title: iswxdigit(3) - Linux man page
source: "https://linux.die.net/man/3/iswxdigit"
---

# iswxdigit(3) - Linux man page

## Name

iswxdigit - test for hexadecimal digit wide character

## Synopsis

```
#include <wctype.h>
int iswxdigit(wint_t wc);
```

## Description

The **iswxdigit** () function is the wide-character equivalent of the ***[isxdigit](https://linux.die.net/man/3/isxdigit)** (3)* function. It tests whether *wc* is a wide character belonging to the wide-character class "xdigit".

The wide-character class "xdigit" is a subclass of the wide-character class "alnum", and therefore also a subclass of the wide-character class "graph" and of the wide-character class "print".

Being a subclass of the wide-character class "print", the wide-character class "xdigit" is disjoint from the wide-character class "cntrl".

Being a subclass of the wide-character class "graph", the wide-character class "xdigit" is disjoint from the wide-character class "space" and its subclass "blank".

Being a subclass of the wide-character class "alnum", the wide-character class "xdigit" is disjoint from the wide-character class "punct".

The wide-character class "xdigit" always contains at least the letters aqAaq to aqFaq, aqaaq to aqfaq and the digits aq0aq to aq9aq.

## Return Value

The **iswxdigit** () function returns nonzero if *wc* is a wide character belonging to the wide-character class "xdigit". Otherwise it returns zero.

## Conforming to

C99.

## Notes

The behavior of **iswxdigit** () depends on the **LC_CTYPE** category of the current locale.

## See Also

***[iswctype](https://linux.die.net/man/3/iswctype)** (3)* , ***[isxdigit](https://linux.die.net/man/3/isxdigit)** (3)*

## Referenced By

**[isprint](https://linux.die.net/man/3/isprint)** (3)