---
title: im_abs(3) - Linux man page
source: "https://linux.die.net/man/3/im_abs"
---

# im_abs(3) - Linux man page

## Name

im_abs - finds the absolute value or the magnitude of an image

## Synopsis

#include <vips/vips.h>

int im_abs( in, out )  
IMAGE *in, *out;

## Description

*****im_abs** (3)*** finds the absolute value of an image. Copy for UNSIGNED types, negate for int types, ***[fabs](https://linux.die.net/man/3/fabs)** (3)* for float types, and calculate modulus for complex types. Any size, any number of bands.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_exp10tra](https://linux.die.net/man/3/im_exp10tra)** (3)* , ***[im_sign](https://linux.die.net/man/3/im_sign)** (3)*

## Referenced By

**[im_ceil](https://linux.die.net/man/3/im_ceil)** (3), **[im_floor](https://linux.die.net/man/3/im_floor)** (3), **[im_minpos](https://linux.die.net/man/3/im_minpos)** (3), **[im_rint](https://linux.die.net/man/3/im_rint)** (3), **[im_tantra](https://linux.die.net/man/3/im_tantra)** (3)