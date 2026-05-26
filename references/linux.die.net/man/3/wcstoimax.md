---
title: wcstoimax(3) - Linux man page
source: "https://linux.die.net/man/3/wcstoimax"
---

# wcstoimax(3) - Linux man page

## Name

wcstoimax, wcstoumax - convert wide-character string to integer

## Synopsis

```
#include <stddef.h>
#include <inttypes.h>
intmax_t wcstoimax(const wchar_t *nptr, wchar_t **endptrint " base );

uintmax_t wcstoumax(const wchar_t *nptr, wchar_t **endptrint " base );
```

## Description

These functions are just like ***[wcstol](https://linux.die.net/man/3/wcstol)** (3)* and ***[wcstoul](https://linux.die.net/man/3/wcstoul)** (3)* , except that they return a value of type *intmax_t* and *uintmax_t* , respectively.

## Conforming to

C99.

## See Also

***[imaxabs](https://linux.die.net/man/3/imaxabs)** (3)* , ***[imaxdiv](https://linux.die.net/man/3/imaxdiv)** (3)* , ***[strtoimax](https://linux.die.net/man/3/strtoimax)** (3)* , ***[strtoumax](https://linux.die.net/man/3/strtoumax)** (3)* , ***[wcstol](https://linux.die.net/man/3/wcstol)** (3)* , ***[wcstoul](https://linux.die.net/man/3/wcstoul)** (3)*