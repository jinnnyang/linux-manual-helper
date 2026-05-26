---
title: "iswalnum(3): test for alphanumeric wide char - Linux man page"
source: "https://linux.die.net/man/3/iswalnum"
---

# iswalnum(3) - Linux man page

## Name

iswalnum - test for alphanumeric wide character

## Synopsis

```
#include <wctype.h>
int iswalnum(wint_t wc);
```

## Description

The **iswalnum** () function is the wide-character equivalent of the ***[isalnum](https://linux.die.net/man/3/isalnum)** (3)* function. It tests whether *wc* is a wide character belonging to the wide-character class "alnum".

The wide-character class "alnum" is a subclass of the wide-character class "graph", and therefore also a subclass of the wide-character class "print".

Being a subclass of the wide-character class "print", the wide-character class "alnum" is disjoint from the wide-character class "cntrl".

Being a subclass of the wide-character class "graph", the wide-character class "alnum" is disjoint from the wide-character class "space" and its subclass "blank".

The wide-character class "alnum" is disjoint from the wide-character class "punct".

The wide-character class "alnum" is the union of the wide-character classes "alpha" and "digit". As such, it also contains the wide-character class "xdigit".

The wide-character class "alnum" always contains at least the letters aqAaq to aqZaq, aqaaq to aqzaq and the digits aq0aq to aq9aq.

## Return Value

The **iswalnum** () function returns nonzero if *wc* is a wide character belonging to the wide-character class "alnum". Otherwise it returns zero.

## Conforming to

C99.

## Notes

The behavior of **iswalnum** () depends on the **LC_CTYPE** category of the current locale.

## See Also

***[isalnum](https://linux.die.net/man/3/isalnum)** (3)* , ***[iswctype](https://linux.die.net/man/3/iswctype)** (3)*

## Referenced By

**[isprint](https://linux.die.net/man/3/isprint)** (3)