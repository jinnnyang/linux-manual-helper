---
title: "clog(3): natural logarithm of complex number - Linux man pagetemu"
source: "https://linux.die.net/man/3/clog"
---

# clog(3) - Linux man page

## Name

clog, clogf, clogl - natural logarithm of a complex number

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex clog(double complex** *z* **);**  
**float complex clogf(float complex** *z* **);**  
**long double complex clogl(long double complex** *z* **);**

Link with *-lm* .

## Description

The logarithm **clog** () is the inverse function of the exponential ***[cexp](https://linux.die.net/man/3/cexp)** (3)* . Thus, if *y = **clog** (z)* , then *z = **cexp** (y)* . The imaginary part of *y* is chosen in the interval [-pi,pi].

One has:

```
clog (z) = log( cabs (z)) + I *  carg (z)
```

Note that *z* close to zero will cause an overflow.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[clog10](https://linux.die.net/man/3/clog10)** (3)* , ***[clog2](https://linux.die.net/man/3/clog2)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*

## Referenced By

**[cacos](https://linux.die.net/man/3/cacos)** (3), **[casin](https://linux.die.net/man/3/casin)** (3), **[catan](https://linux.die.net/man/3/catan)** (3), **[log](https://linux.die.net/man/3/log)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFSfNsGrsi1IpN9SM03v1GQ&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQa_hBdKHGhY03nhLSmc2OEnNN76T7gSjX46cJG2NGl_oLSBRTi8h-C8G29xBhtXQDumDsEBJcqyQzZTj8HUIA-SSQ4OQ)