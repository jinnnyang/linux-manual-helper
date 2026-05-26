---
title: im_project(3) - Linux man page
source: "https://linux.die.net/man/3/im_project"
---

# im_project(3) - Linux man page

## Name

im_project - find horizontal and vertical projections

## Synopsis

#include <vips/vips.h>

int im_histplot(IMAGE *in, IMAGE *hout, IMAGE *vout)

## Description

*****im_project** (3)*** finds the horizontal and vertical projections of an image, that is, the sum of each row and the sum of each column.

The **hout** result image is 1 x in->Ysize pixels, where each pixel is the sum of all the pixels in that row of the input image. The **vout** result image is in->Xsize x 1 pixels, where each pixel is the sum of all the pixels in that column of the input image.

The output images are of the largest appropriate type for the input image: so unsigned integer images produce UINT output, and so on. The output images have the same number of bands as the input.

The operation does not work for complex images, or for coded images.

## Returned Value

The function returns 0 on success and -1 on error.

## See Also

***[im_histplot](https://linux.die.net/man/3/im_histplot)** (3)* , ***[im_histnorm](https://linux.die.net/man/3/im_histnorm)** (3)* , ***[im_extract](https://linux.die.net/man/3/im_extract)** (3)* .

## Copyright

Imperial College, 2006