---
title: "complex(5): basics of complex mathematics - Linux man page"
source: "https://linux.die.net/man/5/complex"
---

# complex(5) - Linux man page

## Name

complex - basics of complex mathematics

## Synopsis

**#include <[complex.h](https://linux.die.net/include/complex.h)>**

## Description

Complex numbers are numbers of the form z = a+b*i, where a and b are real numbers and i = sqrt(-1), so that i*i = -1.  
There are other ways to represent that number. The pair (a,b) of real numbers may be viewed as a point in the plane, given by X- and Y-coordinates. This same point may also be described by giving the pair of real numbers (r,phi), where r is the distance to the origin O, and phi the angle between the X-axis and the line Oz. Now z = r*exp(i*phi) = r*( *cos(phi)* +i* *sin(phi)* ).

The basic operations are defined on z = a+b*i and w = c+d*i as:

**addition: z+w = (a+c) + (b+d)*i**
**multiplication: z*w = (a*c - b*d) + (a*d + b*c)*i**
**division: z/w = ((a*c + b*d)/(c*c + d*d)) + ((b*c - a*d)/(c*c + d*d))*i**

Nearly all math function have a complex counterpart but there are some complex only functions.

## Example

Your C-compiler can work with complex numbers if it supports the C99 standard. Link with -lm. The imaginary unit is represented by I.

```
/* check that exp(i*pi) == -1 */
#include <math.h>    /* for atan */
#include <complex.h>
main() {
    double pi = 4* atan (1);
    complex z = cexp(I*pi);
    printf("%f+%f*i\n",  creal (z),  cimag (z));
}
```

## See Also

***[cabs](https://linux.die.net/man/3/cabs)** (3)* , ***[carg](https://linux.die.net/man/3/carg)** (3)* , ***[cexp](https://linux.die.net/man/3/cexp)** (3)* , ***[cimag](https://linux.die.net/man/3/cimag)** (3)* , ***[creal](https://linux.die.net/man/3/creal)** (3)*

## Referenced By

**[qconf](https://linux.die.net/man/1/qconf)** (1), **[qmon](https://linux.die.net/man/1/qmon)** (1), **[qrsub](https://linux.die.net/man/1/qrsub)** (1), **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8), **[sge_host_conf](https://linux.die.net/man/5/sge_host_conf)** (5), **[sge_priority](https://linux.die.net/man/5/sge_priority)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[sge_resource_quota](https://linux.die.net/man/5/sge_resource_quota)** (5), **[sge_sched_conf](https://linux.die.net/man/5/sge_sched_conf)** (5), **[sge_types](https://linux.die.net/man/1/sge_types)** (1), **[submit](https://linux.die.net/man/1/submit)** (1)