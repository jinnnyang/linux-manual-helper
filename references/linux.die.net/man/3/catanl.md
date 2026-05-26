---
title: "catanl(3): complex arc tangents - Linux man pagetemu"
source: "https://linux.die.net/man/3/catanl"
---

# catanl(3) - Linux man page

## Name

catan, catanf, catanl - complex arc tangents

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex catan(double complex** *z* **);**  
**float complex catanf(float complex** *z* **);**  
**long double complex catanl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **catan** () function calculates the complex arc tangent of *z* . If *y = **catan** (z)* , then *z = **ctan** (y)* . The real part of y is chosen in the interval [-pi/2,pi/2].

One has:

```
catan (z) = (clog(1 + i * z) - clog(1 - i * z)) / (2 * i)
```

## Versions

These functions first appeared in glibc in version 2.1.

## Conforming to

C99.

## Example

```
/* Link with "-lm" */
#include <complex.h>
#include <stdlib.h>
#include <unistd.h>
#include <stdio.h>
int
main(int argc, char *argv[])
{
    double complex z, c, f;
    double complex i = I;
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <real> <imag>\n", argv[0]);
        exit(EXIT_FAILURE);
    }
    z = atof(argv[1]) + atof(argv[2]) * I;
    c =  catan (z);
    printf("catan() = %6.3f %6.3f*i\n",  creal (c),  cimag (c));
    f = (clog(1 + i * z) - clog(1 - i * z)) / (2 * i);
    printf("formula = %6.3f %6.3f*i\n", creal(f2), cimag(f2));
    exit(EXIT_SUCCESS);
}
```

## See Also

***[ccos](https://linux.die.net/man/3/ccos)** (3)* , ***[clog](https://linux.die.net/man/3/clog)** (3)* , ***[ctan](https://linux.die.net/man/3/ctan)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPWm70sXtz5jLWY5JNV63-A&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRjqw_YUnT8WeutpPRI6E1WZqFWAF-YnBIt5SYs0-2QsAr9xfma0MIFGBbFkRZAxMXvnRw9mtxe1gyhlpdsmWV9HrrDKQ)