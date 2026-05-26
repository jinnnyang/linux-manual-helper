---
title: "im_acostra(3): basic trig functions - Linux man page"
source: "https://linux.die.net/man/3/im_acostra"
---

# im_acostra(3) - Linux man page

## Name

im_costra, im_sintra, im_tantra, im_acostra, im_asintra, im_atantra - basic trig functions

## Synopsis

#include <vips/vips.h>

int im_costra(in, out)  
IMAGE *in, *out;

int im_sintra(in, out)  
IMAGE *in, *out;

int im_tantra(in, out)  
IMAGE *in, *out;

int im_acostra(in, out)  
IMAGE *in, *out;

int im_asintra(in, out)  
IMAGE *in, *out;

int im_atantra(in, out)  
IMAGE *in, *out;

## Description

Basic trig functions. The input image is mapped through either ***[cos](https://linux.die.net/man/3/cos)** (3)* , ***[sin](https://linux.die.net/man/3/sin)** (3)* or ***[tan](https://linux.die.net/man/3/tan)** (3)* and written to out. All work in degrees.

The size and number of bands are unchanged, the output type is float, unless the input is double, in which case the output is double. Non-complex images only!

## Return Value

Each function returns 0 on success and -1 on error.

## See Also

***[im_add](https://linux.die.net/man/3/im_add)** (3)* , ***[im_lintra](https://linux.die.net/man/3/im_lintra)** (3)* , ***[im_abs](https://linux.die.net/man/3/im_abs)** (3)* , ***im_mean** (3)* , ***[im_logtra](https://linux.die.net/man/3/im_logtra)** (3)*

## Copyright

National Gallery, 1995.

## Author

J. Cupitt - 21/7/93