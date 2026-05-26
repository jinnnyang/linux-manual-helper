---
title: "gamma(3): gamma function - Linux man page"
source: "https://linux.die.net/man/3/gamma"
---

# gamma(3) - Linux man page

## Name

gamma, gammaf, gammal - (logarithm of the) gamma function

## Synopsis

**#include <[math.h](https://linux.die.net/include/math.h)>**

**double gamma(double** *x* **);  
float gammaf(float** *x* **);  
long double gammal(long double** *x* **);**

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**gamma** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE

**gammaf** (), **gammal** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600

## Description

These functions are deprecated: instead, use either the **[tgamma](https://linux.die.net/man/3/tgamma)** (3) or the **[lgamma](https://linux.die.net/man/3/lgamma)** (3) functions, as appropriate.

For the definition of the Gamma function, see **[tgamma](https://linux.die.net/man/3/tgamma)** (3).

***BSD version**

The libm in 4.4BSD and some versions of FreeBSD had a **gamma** () function that computes the Gamma function, as one would expect.

**glibc version**

Glibc has a **gamma** () function that is equivalent to **[lgamma](https://linux.die.net/man/3/lgamma)** (3) and computes the natural logarithm of the Gamma function.

## Return Value

See **[lgamma](https://linux.die.net/man/3/lgamma)** (3).

## Errors

See **[lgamma](https://linux.die.net/man/3/lgamma)** (3).

## Conforming To

Because of historical variations in behavior across systems, this function is not specified in any standard.

## Notes

**History**

4.2BSD had a **gamma** () that computed ln(|Gamma(| *x* |)|), leaving the sign of Gamma(| *x* |) in the external integer *signgam* . In 4.3BSD the name was changed to **[lgamma](https://linux.die.net/man/3/lgamma)** (3), and the man page promises
: "At some time in the future the name gamma will be rehabilitated and used for the Gamma function"

This did indeed happen in 4.4BSD, where **gamma** () computes the Gamma function (with no effect on *signgam* ). However, this came too late, and we now have **[tgamma](https://linux.die.net/man/3/tgamma)** (3), the "true gamma" function.

## See Also

**[lgamma](https://linux.die.net/man/3/lgamma)** (3), **[signgam](https://linux.die.net/man/3/signgam)** (3), **[tgamma](https://linux.die.net/man/3/tgamma)** (3)

## Referenced By

**[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)