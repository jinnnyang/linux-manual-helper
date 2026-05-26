---
title: "taia_frac(3): current time - Linux man page"
source: "https://linux.die.net/man/3/taia_frac"
---

# taia_frac(3) - Linux man page

## Name

taia_frac - get current time

## Syntax

**#include <taia.h>**

int **taia_frac** (const struct taia* *t* );

## Description

taia_frac returns a double-precision approximation to the fraction part of *t* . The result of taia_frac is always nonnegative.

## See Also

***[taia_approx](https://linux.die.net/man/3/taia_approx)** (3)*