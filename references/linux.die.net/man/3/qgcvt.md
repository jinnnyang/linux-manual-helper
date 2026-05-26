---
title: qgcvt(3) - Linux man page
source: "https://linux.die.net/man/3/qgcvt"
---

# qgcvt(3) - Linux man page

## Name

qecvt, qfcvt, qgcvt - convert a floating-point number to a string

## Synopsis

**#include <[stdlib.h](https://linux.die.net/include/stdlib.h)>**

**char *qecvt(long double** *number* **, int** *ndigits* **, int *** *decpt* **, int *** *sign* **);**

**char *qfcvt(long double** *number* **, int** *ndigits* **, int *** *decpt* **, int *** *sign* **);**

**char *qgcvt(long double** *number* **, int** *ndigit* **, char *** *buf* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**qecvt** (), **qfcvt** (), **qgcvt** (): _SVID_SOURCE

## Description

The functions **qecvt** (), **qfcvt** () and **qgcvt** () are identical to **[ecvt](https://linux.die.net/man/3/ecvt)** (3), **[fcvt](https://linux.die.net/man/3/fcvt)** (3) and **[gcvt](https://linux.die.net/man/3/gcvt)** (3) respectively, except that they use a *long double* argument *number* . See **[ecvt](https://linux.die.net/man/3/ecvt)** (3) and **[gcvt](https://linux.die.net/man/3/gcvt)** (3).

## Conforming To

SVr4. Not seen in most common UNIX implementations, but occurs in SunOS. Not supported by libc4 and libc5. Supported by glibc.

## Notes

These functions are obsolete. Instead, **[sprintf](https://linux.die.net/man/3/sprintf)** (3) is recommended.

## See Also

**[ecvt](https://linux.die.net/man/3/ecvt)** (3), **[ecvt_r](https://linux.die.net/man/3/ecvt_r)** (3), **[gcvt](https://linux.die.net/man/3/gcvt)** (3), **[sprintf](https://linux.die.net/man/3/sprintf)** (3)