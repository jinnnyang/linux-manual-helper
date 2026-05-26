---
title: "im_bandmean(3): average bands in image - Linux man page"
source: "https://linux.die.net/man/3/im_bandmean"
---

# im_bandmean(3) - Linux man page

## Name

im_bandmean - average bands in an image

## Synopsis

#include <vips/vips.h>

int im_bandmean( in, out )  
IMAGE *in, *out;

## Description

*****im_bandmean** (3)*** writes a one-band image where each pixel is the average of the bands for that pixel in the input image. The output band format is the same as the input band format.

Any size, any number of bands, any type.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_add](https://linux.die.net/man/3/im_add)** (3)* , ***im_mean** (3)* , ***[im_recomb](https://linux.die.net/man/3/im_recomb)** (3)*