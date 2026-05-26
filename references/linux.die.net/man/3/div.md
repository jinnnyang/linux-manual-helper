---
title: div(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/div"
---

# div(3) - Linux man page

## Name

div, ldiv, lldiv, imaxdiv - compute quotient and remainder of an integer division

## Synopsis

```
#include <stdlib.h>

div_t div(int   numerator  , int   denominator  );
ldiv_t ldiv(long   numerator  , long   denominator  );
lldiv_t lldiv(long long   numerator  , long long   denominator  );

#include <inttypes.h>

imaxdiv_t imaxdiv(intmax_t   numerator  , intmax_t   denominator  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**lldiv** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The **div** () function computes the value *numerator* / *denominator* and returns the quotient and remainder in a structure named *div_t* that contains two integer members (in unspecified order) named *quot* and *rem* . The quotient is rounded toward zero. The result satisfies *quot* * *denominator* + *rem* = *numerator* .

The **ldiv** (), **lldiv** (), and **imaxdiv** () functions do the same, dividing numbers of the indicated type and returning the result in a structure of the indicated name, in all cases with fields *quot* and *rem* of the same type as the function arguments.

## Return Value

The *div_t* (etc.) structure.

## Conforming To

SVr4, 4.3BSD, C89. C99. The functions **lldiv** () and **imaxdiv** () were added in C99.

## Example

After

```
div_t q = div(-5, 3);
```

the values *q.quot* and *q.rem* are -1 and -2, respectively.

## See Also

**[abs](https://linux.die.net/man/3/abs)** (3), **[remainder](https://linux.die.net/man/3/remainder)** (3)

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%92&7&ptpf/%72bgipf+!3=215106%9aihwc)!725201`dopb/%temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2VKrbpQhAUWJ3z_1jtt1Y&pixel=true) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/transfer/327855ad/22f2e8ee-0e5d-47e7-a132-e4b55ea1c94f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/transfer/327855ad/22f2e8ee-0e5d-47e7-a132-e4b55ea1c94f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR1WPKF8PajrHAmcKtFEWjNUe2ak7LRA5hp-Kt12pJVNTbiRzbahrbWcU6os2LZ7Ee1WtwL3SIbO3ekVOJ49bxMqEHcDA)