---
title: "cacoshl(3): complex arc hyperbolic cosine - Linux man page"
source: "https://linux.die.net/man/3/cacoshl"
---

# cacoshl(3) - Linux man page

## Name

cacosh, cacoshf, cacoshl - complex arc hyperbolic cosine

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

**double complex cacosh(double complex** *z* **);**  
**float complex cacoshf(float complex** *z* **);**  
**long double complex cacoshl(long double complex** *z* **);**

Link with *-lm* .

## Description

The **cacosh** () function calculates the complex arc hyperpolic cosine of *z* . If *y = **cacosh** (z)* , then *z = **ccosh** (y)* . The imaginary part of *y* is chosen in the interval [-pi,pi]. The real part of *y* is chosen nonnegative.

One has:

```
cacosh (z) = 2 * clog(csqrt((z + 1) / 2) + csqrt((z - 1) / 2))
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
    if (argc != 3) {
        fprintf(stderr, "Usage: %s <real> <imag>\n", argv[0]);
        exit(EXIT_FAILURE);
    }
    z = atof(argv[1]) + atof(argv[2]) * I;
    c =  cacosh (z);
    printf("cacosh() = %6.3f %6.3f*i\n",  creal (c),  cimag (c));
    f = 2 * clog(csqrt((z + 1)/2) + csqrt((z - 1)/2));
    printf("formula  = %6.3f %6.3f*i\n", creal(f2), cimag(f2));
    exit(EXIT_SUCCESS);
}
```

## See Also

***[acosh](https://linux.die.net/man/3/acosh)** (3)* , ***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[ccosh](https://linux.die.net/man/3/ccosh)** (3)* , ***[cimag](https://linux.die.net/man/3/cimag)** (3)* , ***[complex](https://linux.die.net/man/7/complex)** (7)*