---
title: fmax(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/fmax"
---

# fmax(3) - Linux man page

## Name

fmax, fmaxf, fmaxl - determine maximum of two floating-point numbers

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPRmiLbd4K3hpCXt35aLWDc&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSdi6G5GQ3adSOKascdxErur8zweZ_lVD5Hq6lyPdFyHdEdJqDReCV_lA141P3NxSlsSSLLqHJZBnCxCaLqbaAsQPd-Sg)

**#include <[math.h](https://linux.die.net/include/math.h)>**

**double fmax(double** *x* **, double** *y* **);  
float fmaxf(float** *x* **, float** *y* **);  
long double fmaxl(long double** *x* **, long double** *y* **);**

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fmax** (), **fmaxf** (), **fmaxl** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

These functions return the larger value of *x* and *y* .

## Return Value

These functions return the maximum of *x* and *y* .

If one argument is a NaN, the other argument is returned.

If both arguments are NaN, a NaN is returned.

## Errors

No errors occur.

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming To

C99, POSIX.1-2001.

## See Also

**[fmin](https://linux.die.net/man/3/fmin)** (3)

## Referenced By

**[fdiml](https://linux.die.net/man/3/fdiml)** (3)