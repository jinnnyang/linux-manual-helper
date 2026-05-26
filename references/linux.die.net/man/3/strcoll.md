---
title: strcoll(3) - Linux man page
source: "https://linux.die.net/man/3/strcoll"
---

# strcoll(3) - Linux man page

## Name

strcoll - compare two strings using the current locale

## Synopsis

```
#include <string.h>
int strcoll(const char *s1, const char *s2);
```

## Description

The **strcoll** () function compares the two strings *s1* and *s2* . It returns an integer less than, equal to, or greater than zero if *s1* is found, respectively, to be less than, to match, or be greater than *s2* . The comparison is based on strings interpreted as appropriate for the program's current locale for category **LC_COLLATE** . (See ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* .)

## Return Value

The **strcoll** () function returns an integer less than, equal to, or greater than zero if *s1* is found, respectively, to be less than, to match, or be greater than *s2* , when both are interpreted as appropriate for the current locale.

## Conforming to

SVr4, 4.3BSD, C89, C99.

## Notes

In the *"POSIX"* or *"C"* locales **strcoll** () is equivalent to ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* .

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)*

## Referenced By

**[locale](https://linux.die.net/man/7/locale)** (7), **[localeconv](https://linux.die.net/man/3/localeconv)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[strverscmp](https://linux.die.net/man/3/strverscmp)** (3)