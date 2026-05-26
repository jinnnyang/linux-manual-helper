---
title: erand48_r(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/erand48_r"
---

# erand48_r(3) - Linux man page

## Name

drand48_r, erand48_r, lrand48_r, nrand48_r, mrand48_r, jrand48_r, srand48_r, seed48_r, lcong48_r - generate uniformly distributed pseudo-random numbers reentrantly

## Synopsis

```
#include <stdlib.h>

int drand48_r(struct drand48_data *  buffer  , double *  result  );

int erand48_r(unsigned short   xsubi  [3]  ,
                struct drand48_data *  buffer  , double *  result  );

int lrand48_r(struct drand48_data *  buffer  , long int *  result  );

int nrand48_r(unsigned short int   xsubi[3]  ,
              struct drand48_data *  buffer  , long int *  result  );

int mrand48_r(struct drand48_data *  buffer  ,long int *  result  );

int jrand48_r(unsigned short int   xsubi[3]  ,
              struct drand48_data *  buffer  , long int *  result  );

int srand48_r(long int   seedval  , struct drand48_data *  buffer  );

int seed48_r(unsigned short int   seed16v[3]  ,
             struct drand48_data *  buffer  );

int lcong48_r(unsigned short int   param[7]  ,
              struct drand48_data *  buffer  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

All functions shown above: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE

## Description

These functions are the reentrant analogs of the functions described in **[drand48](https://linux.die.net/man/3/drand48)** (3). Instead of modifying the global random generator state, they use the supplied data *buffer* .

Before the first use, this struct must be initialized, for example, by filling it with zeros, or by calling one of the functions **srand48_r** (), **seed48_r** (), or **lcong48_r** ().

## Return Value

The return value is 0.

## Conforming To

These functions are GNU extensions and are not portable.

## See Also

**[drand48](https://linux.die.net/man/3/drand48)** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[random](https://linux.die.net/man/3/random)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGob4BlrdeC3PEfKeU27Nkg&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRvllbLq8Cgik0YayOGFWzsyfKHIO-JlAAWgimU-x1qd8aASNA0JJpHpfJhagCovN6fgkI-KvricjvTKDcXsKbjAM1D-g)