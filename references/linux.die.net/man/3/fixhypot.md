---
title: fixhypot(3) - Linux man page
source: "https://linux.die.net/man/3/fixhypot"
---

# fixhypot(3) - Linux man page

## Name

fixhypot - Fixed point hypotenuse. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**fixed fixhypot(fixed x, fixed y);**

## Description

Fixed point hypotenuse (returns the square root of 'x*x + y*y'). This should be better than calculating the formula yourself manually, since the error is much smaller.

## See Also