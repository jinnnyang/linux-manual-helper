---
title: "j0f(3): Bessel functions of first kind - Linux man pagetemu"
source: "https://linux.die.net/man/3/j0f"
---

# j0f(3) - Linux man page

## Name

j0, j0f, j0l, j1, j1f, j1l, jn, jnf, jnl - Bessel functions of the first kind

## Synopsis

```
#include <math.h>
```

**double j0(double** *x* **);  
double j1(double** *x* **);  
double jn(int** *n* **, double** *x* **);**

**float j0f(float** *x* **);  
float j1f(float** *x* **);  
float jnf(int** *n* **, float** *x* **);**

**long double j0l(long double** *x* **);  
long double j1l(long double** *x* **);  
long double jnl(int** *n* **, long double** *x* **);**

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**j0** (), **j1** (), **jn** ():
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE

**j0f** (), **j0l** (), **j1f** (), **j1l** (), **jnf** (), **jnl** ():
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE >= 600

## Description

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDdM643_5SPGCScNzuo7GII&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQTl_U7-qhskh4HAJAbENCOG-rXJjVldXCqIvP1l45m1lcG4bPP7tRMcYCkaaPmPbyfAMDg9nCOrqHXRpKxTTVGS4qzWw)

The **j0** () and **j1** () functions return Bessel functions of *x* of the first kind of orders 0 and 1, respectively. The **jn** () function returns the Bessel function of *x* of the first kind of order *n* .

The **j0f** () etc. and **j0l** () etc. functions are versions that take and return *float* and *long double* values, respectively.

## Return Value

On success, these functions return the appropriate Bessel value of the first kind for *x* .

If *x* is a NaN, a NaN is returned.

If *x* is too large in magnitude, or the result underflows, a range error occurs, and the return value is 0.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Range error: result underflow, or *x* is too large in magnitude
: *errno* is set to **ERANGE** .

These functions do not raise exceptions for **[fetestexcept](https://linux.die.net/man/3/fetestexcept)** (3).

## Conforming To

The functions returning *double* conform to SVr4, 4.3BSD, POSIX.1-2001. The others are nonstandard functions that also exist on the BSDs.

## Bugs

There are errors of up to 2e-16 in the values returned by **j0** (), **j1** () and **jn** () for values of *x* between -8 and 8.

## See Also

**[y0](https://linux.die.net/man/3/y0)** (3)