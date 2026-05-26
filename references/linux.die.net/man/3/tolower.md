---
title: "tolower(3): convert letter to upper/lower case - Linux man page"
source: "https://linux.die.net/man/3/tolower"
---

# tolower(3) - Linux man page

## Name

toupper, tolower - convert letter to upper or lower case

## Synopsis

```
#include <ctype.h>
int toupper(int c);
int tolower(int c);
```

## Description

**toupper** () converts the letter *c* to upper case, if possible.

**tolower** () converts the letter *c* to lower case, if possible.

If *c* is not an *unsigned char* value, or **EOF** , the behavior of these functions is undefined.

## Return Value

The value returned is that of the converted letter, or *c* if the conversion was not possible.

## Conforming to

C89, C99, 4.3BSD.

## Bugs

The details of what constitutes an uppercase or lowercase letter depend on the current locale. For example, the default **"C"""** locale does not know about umlauts, so no conversion is done for them.

In some non-English locales, there are lowercase letters with no corresponding uppercase equivalent; the German sharp s is one example.

## See Also

***[isalpha](https://linux.die.net/man/3/isalpha)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* , ***[towlower](https://linux.die.net/man/3/towlower)** (3)* , ***[towupper](https://linux.die.net/man/3/towupper)** (3)* , ***[locale](https://linux.die.net/man/7/locale)** (7)*

## Referenced By

**[isprint](https://linux.die.net/man/3/isprint)** (3), **[toascii](https://linux.die.net/man/3/toascii)** (3), **[wctrans](https://linux.die.net/man/3/wctrans)** (3)