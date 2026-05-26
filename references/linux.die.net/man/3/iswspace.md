---
title: "iswspace(3): test for whitespace wide char - Linux man page"
source: "https://linux.die.net/man/3/iswspace"
---

# iswspace(3) - Linux man page

## Name

iswspace - test for whitespace wide character

## Synopsis

```
#include <wctype.h>
int iswspace(wint_t wc);
```

## Description

The **iswspace** () function is the wide-character equivalent of the ***[isspace](https://linux.die.net/man/3/isspace)** (3)* function. It tests whether *wc* is a wide character belonging to the wide-character class "space".

The wide-character class "space" is disjoint from the wide-character class "graph" and therefore also disjoint from its subclasses "alnum", "alpha", "upper", "lower", "digit", "xdigit", "punct".

The wide-character class "space" contains the wide-character class "blank".

The wide-character class "space" always contains at least the space character and the control characters aq\faq, aq\naq, aq\raq, aq\taq, aq\vaq.

## Return Value

The **iswspace** () function returns nonzero if *wc* is a wide character belonging to the wide-character class "space". Otherwise it returns zero.

## Conforming to

C99.

## Notes

The behavior of **iswspace** () depends on the **LC_CTYPE** category of the current locale.

## See Also

***[isspace](https://linux.die.net/man/3/isspace)** (3)* , ***[iswctype](https://linux.die.net/man/3/iswctype)** (3)*

## Referenced By

**[isprint](https://linux.die.net/man/3/isprint)** (3)