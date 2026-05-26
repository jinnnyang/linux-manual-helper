---
title: "strxfrm(3): string transformation - Linux man page"
source: "https://linux.die.net/man/3/strxfrm"
---

# strxfrm(3) - Linux man page

## Name

strxfrm - string transformation

## Synopsis

```
#include <string.h>
size_t strxfrm(char *dest, const char *src, size_t n);
```

## Description

The **strxfrm** () function transforms the *src* string into a form such that the result of ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* on two strings that have been transformed with **strxfrm** () is the same as the result of ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* on the two strings before their transformation. The first *n* bytes of the transformed string are placed in *dest* . The transformation is based on the program's current locale for category **LC_COLLATE** . (See ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* ).

## Return Value

The **strxfrm** () function returns the number of bytes required to store the transformed string in *dest* excluding the terminating null byte (aq\0aq). If the value returned is *n* or more, the contents of *dest* are indeterminate.

## Conforming to

SVr4, 4.3BSD, C89, C99.

## Notes

In the *"POSIX"* or *"C"* locales **strxfrm** () is equivalent to copying the string with ***[strncpy](https://linux.die.net/man/3/strncpy)** (3)* .

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)*

## Referenced By

**[locale](https://linux.die.net/man/7/locale)** (7)