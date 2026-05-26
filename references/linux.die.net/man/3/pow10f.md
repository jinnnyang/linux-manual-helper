---
title: "pow10f(3): base-10 power functions - Linux man page"
source: "https://linux.die.net/man/3/pow10f"
---

# pow10f(3) - Linux man page

## Name

pow10, pow10f, pow10l - base-10 power functions

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */#include <math.h>
double pow10(double x);
float pow10f(float x);
long double pow10l(long double x);
```

Link with *-lm* .

## Description

The **pow10** () function returns the value of 10 raised to the power *x* .

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

This is a GNU extension.

## Notes

These functions are identical to the functions listed under ***[exp10](https://linux.die.net/man/3/exp10)** (3)* .

## See Also

***[exp10](https://linux.die.net/man/3/exp10)** (3)* , ***[pow](https://linux.die.net/man/3/pow)** (3)*