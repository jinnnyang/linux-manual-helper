---
title: "fmod(3): floating-point remainder function - Linux man pagetemu"
source: "https://linux.die.net/man/3/fmod"
---

# fmod(3) - Linux man page

## Name

fmod, fmodf, fmodl - floating-point remainder function

## Synopsis

```
#include <math.h>

double fmod(double   x  , double   y  );
float fmodf(float   x  , float   y  );
long double fmodl(long double   x  , long double   y  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fmodf** (), **fmodl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPRmiLbd4K3hpCXt35aLWDc&pixel=true) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQNNDSNertG9MUK12Dp9raoioQ756j1RkkacsouUIkboXg3OJ2QP2jZZB5nV_vTAa1ZHyPHu7hgPYBm4HMaeadR7sQm5Q)

The **fmod** () function computes the floating-point remainder of dividing *x* by *y* . The return value is *x* - *n* * *y* , where *n* is the quotient of *x* / *y* , rounded toward zero to an integer.

## Return Value

On success, these functions return the value *x* - *n* * *y* , for some integer *n* , such that the returned value has the same sign as *x* and a magnitude less than the magnitude of *y* .

If *x* or *y* is a NaN, a NaN is returned.

If *x* is an infinity, a domain error occurs, and a NaN is returned.

If *y* is zero, a domain error occurs, and a NaN is returned.

If *x* is +0 (-0), and *y* is not zero, +0 (-0) is returned.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* is an infinity
: *errno* is set to **EDOM** (but see BUGS). An invalid floating-point exception ( **FE_INVALID** ) is raised.

Domain error: *y* is zero
: *errno* is set to **EDOM** . An invalid floating-point exception ( **FE_INVALID** ) is raised.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Bugs

Before version 2.10, the glibc implementation did not set *errno* to **EDOM** when a domain error occurred for an infinite *x* .

## See Also

**[remainder](https://linux.die.net/man/3/remainder)** (3)

## Referenced By

**[remquo](https://linux.die.net/man/3/remquo)** (3)