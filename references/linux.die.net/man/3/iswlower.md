---
title: "iswlower(3): test for lowercase wide char - Linux man page"
source: "https://linux.die.net/man/3/iswlower"
---

# iswlower(3) - Linux man page

## Name

iswlower - test for lowercase wide character

## Synopsis

```
#include <wctype.h>
int iswlower(wint_t wc);
```

## Description

The **iswlower** () function is the wide-character equivalent of the ***[islower](https://linux.die.net/man/3/islower)** (3)* function. It tests whether *wc* is a wide character belonging to the wide-character class "lower".

The wide-character class "lower" is a subclass of the wide-character class "alpha", and therefore also a subclass of the wide-character class "alnum", of the wide-character class "graph" and of the wide-character class "print".

Being a subclass of the wide-character class "print", the wide-character class "lower" is disjoint from the wide-character class "cntrl".

Being a subclass of the wide-character class "graph", the wide-character class "lower" is disjoint from the wide-character class "space" and its subclass "blank".

Being a subclass of the wide-character class "alnum", the wide-character class "lower" is disjoint from the wide-character class "punct".

Being a subclass of the wide-character class "alpha", the wide-character class "lower" is disjoint from the wide-character class "digit".

The wide-character class "lower" contains at least those characters *wc* which are equal to *towlower(wc)* and different from *towupper(wc)* .

The wide-character class "lower" always contains at least the letters aqaaq to aqzaq.

## Return Value

The **iswlower** () function returns nonzero if *wc* is a wide character belonging to the wide-character class "lower". Otherwise it returns zero.

## Conforming to

C99.

## Notes

The behavior of **iswlower** () depends on the **LC_CTYPE** category of the current locale.

This function is not very appropriate for dealing with Unicode characters, because Unicode knows about three cases: upper, lower and title case.

## See Also

***[islower](https://linux.die.net/man/3/islower)** (3)* , ***[iswctype](https://linux.die.net/man/3/iswctype)** (3)* , ***[towlower](https://linux.die.net/man/3/towlower)** (3)*

## Referenced By

**[isprint](https://linux.die.net/man/3/isprint)** (3)