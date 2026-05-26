---
title: fixsqrt(3) - Linux man page
source: "https://linux.die.net/man/3/fixsqrt"
---

# fixsqrt(3) - Linux man page

## Name

fixsqrt - Fixed point square root. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**fixed fixsqrt(fixed x);**

## Description

This finds out the non negative square root of 'x'. If 'x' is negative, 'errno' is set to EDOM and the function returns zero.

## See Also

, ***[exfixed](https://linux.die.net/man/3/exfixed)** (3)* , ***[exlights](https://linux.die.net/man/3/exlights)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)*