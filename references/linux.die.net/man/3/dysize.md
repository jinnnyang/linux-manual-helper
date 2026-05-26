---
title: "dysize(3): number of days for given year - Linux man page"
source: "https://linux.die.net/man/3/dysize"
---

# dysize(3) - Linux man page

## Name

dysize - get number of days for a given year

## Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>**

**int dysize(int** *year* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**dysize** (): _BSD_SOURCE || _SVID_SOURCE

## Description

The function returns 365 for a normal year and 366 for a leap year. The calculation for leap year is based on:

(year) %4 == 0 && ((year) %100 != 0 || (year) %400 == 0)

The formula is defined in the macro *__isleap(year)* also found in *<[time.h](https://linux.die.net/include/time.h)>* .

## Conforming To

This function occurs in SunOS 4.x.

## Notes

This is a compatibility function only. Don't use it in new programs.

## See Also

**[strftime](https://linux.die.net/man/3/strftime)** (3)