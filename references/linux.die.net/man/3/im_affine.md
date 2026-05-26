---
title: "im_affine(3): apply affine transform to image - Linux man page"
source: "https://linux.die.net/man/3/im_affine"
---

# im_affine(3) - Linux man page

## Name

im_affine - apply an affine transform to an image

## Synopsis

**#include <vips/vips.h>**

int im_affine(in, out, a, b, c, d, dx, dy, x, y, w, h)  
**IMAGE *in, *out;**  
**double a, b, c, d, dx, dy;**  
**int x, y;**  
**int w, h;**

## Description

**im_affine()** applies an affine transformation on the image held by the IMAGE descriptor in and puts the result at the location pointed by the IMAGE descriptor out. in many have any number of bands, be any size, and have any non-complex type.

The transformation is described by a, b, c, d, dx, dy. The point (x,y) in the input is mapped onto point (X,Y) in the output by

X = a * x + b * y + dx  
Y = c * x + d * y + dy

The area of the output image given by w, h, x, y is generated. (0,0) is the position of the transformed top-left-hand corner of the input image. Function im_affine resamples the transformed image using bilinear interpolation.

## Return Value

The functions return 0 on success and -1 on error.

## Bugs

As with most resamplers, ***im_affine** (3)* performs poorly at the edges of images.

## See Also

***[im_similarity](https://linux.die.net/man/3/im_similarity)** (3)*

## Referenced By

**[im_rightshift_size](https://linux.die.net/man/3/im_rightshift_size)** (3), **[im_zoom](https://linux.die.net/man/3/im_zoom)** (3)