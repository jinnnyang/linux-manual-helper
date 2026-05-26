---
title: "strtoimax(3): convert string to integer - Linux man page"
source: "https://linux.die.net/man/3/strtoimax"
---

# strtoimax(3) - Linux man page

## Name

strtoimax, strtoumax - convert string to integer

## Synopsis

```
#include <inttypes.h>
intmax_t strtoimax(const char *nptr, char **endptr, int base);
uintmax_t strtoumax(const char *nptr, char **endptr, int base);
```

## Description

These functions are just like ***[strtol](https://linux.die.net/man/3/strtol)** (3)* and ***[strtoul](https://linux.die.net/man/3/strtoul)** (3)* , except that they return a value of type *intmax_t* and *uintmax_t* , respectively.

## Return Value

On success, the converted value is returned. If nothing was found to convert, zero is returned. On overflow or underflow **INTMAX_MAX** or **INTMAX_MIN** or **UINTMAX_MAX** is returned, and *errno* is set to **ERANGE** .

## Conforming to

C99, POSIX.1-2001.

## See Also

***[imaxabs](https://linux.die.net/man/3/imaxabs)** (3)* , ***[imaxdiv](https://linux.die.net/man/3/imaxdiv)** (3)* , ***[strtol](https://linux.die.net/man/3/strtol)** (3)* , ***[strtoul](https://linux.die.net/man/3/strtoul)** (3)* , ***[wcstoimax](https://linux.die.net/man/3/wcstoimax)** (3)*