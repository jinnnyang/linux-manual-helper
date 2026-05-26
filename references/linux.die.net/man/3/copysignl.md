---
title: "copysignl(3): copy sign of number - Linux man pagetemu"
source: "https://linux.die.net/man/3/copysignl"
---

# copysignl(3) - Linux man page

## Name

copysign, copysignf, copysignl - copy sign of a number

## Synopsis

```
#include <math.h>

double copysign(double   x  , double   y  );
float copysignf(float   x  , float   y  );
long double copysignl(long double   x  , long double   y  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**copysign** (), **copysignf** (), **copysignl** ():
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **copysign** () functions return a value whose absolute value matches that of *x* , but whose sign bit matches that of *y* .

For example, *copysign(42.0, -1.0)* and *copysign(-42.0, -1.0)* both return -42.0.

## Return Value

On success, these functions return a value whose magnitude is taken from *x* and whose sign is taken from *y* .

If *x* is a NaN, a NaN with the sign bit of *y* is returned.

## Errors

No errors occur.

## Conforming To

C99, POSIX.1-2001. This function is defined in IEC 559 (and the appendix with recommended functions in IEEE 754/IEEE 854).

## Notes

On architectures where the floating-point formats are not IEEE 754 compliant, the **copysign** () functions may treat a negative zero as positive.

## See Also

**[signbit](https://linux.die.net/man/3/signbit)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENlYu7OwdQZBMeBZDepOfbQ&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQSAhkSfBlPnPhTLOYpifSOjg7YFsVs976B5Hqly9tw_QJfPkSckQ7VxnCCeX1YMkgCPVtQR6agzDdaXSp3hdOedvtmaw)