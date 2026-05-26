---
title: "cerfcl(3): complex error function - Linux man pagetemu"
source: "https://linux.die.net/man/3/cerfcl"
---

# cerfcl(3) - Linux man page

## Name

cerf, cerff, cerfl, cerfc, cerfcf, cerfcl - complex error function

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEVTDnw6pluCYEROi0UVAug&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTBDBrGk1quABb09eLWvHjROlXr1T8_2Nwy42KbCC42FpvU_WlFtJ1okG4XSlbQ--poYh1vgjyydMYfn_rOBbHOCWIHtw) **#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cerf(double complex** *z* **);**  
**float complex cerff(float complex** *z* **);**  
**long double complex cerfl(long double complex** *z* **);**

**double complex cerfc(double complex** *z* **);**  
**float complex cerfcf(float complex** *z* **);**  
**long double complex cerfcl(long double complex** *z* **);**

Link with *-lm* .

## Description

The (unimplemented) function **cerf** () is the complex version of the error function. **erf** (z) = 2/ *sqrt(pi)* * integral from 0 to z of exp(-t*t) dt. The function **cerfc** () is defined as **cerfc** (z) = **1-cerf** (z).

## Conforming to

The function names are reserved for future use in C99.

## Availability

Not yet in glibc, as at version 2.12.

## See Also

***[erf](https://linux.die.net/man/3/erf)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*