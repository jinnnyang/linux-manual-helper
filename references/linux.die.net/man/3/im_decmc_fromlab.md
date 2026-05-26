---
title: "im_decmc_fromlab(3): calculate colour diff - Linux man page"
source: "https://linux.die.net/man/3/im_decmc_fromlab"
---

# im_decmc_fromlab(3) - Linux man page

## Name

im_dE_fromLab, im_dECMC_fromLab, im_dE00_fromLab - calculate colour differences

## Synopsis

#include <vips/vips.h>  
#include <vips/colour.h>

int im_dE_fromLab(in1, in2, out)  
IMAGE *in1, *in2, *out;

int im_dECMC_fromLab(in1, in2, out)  
IMAGE *in1, *in2, *out;

int im_dE00_fromLab(in1, in2, out)  
IMAGE *in1, *in2, *out;

## Description

Given a pair of images in Lab format, these functions calculate CIE76, CMC(1:1) and CIEDE2000 colour difference images. These are the basic colour difference calculators in VIPS --- other colour difference functions, such as *****[im_de_fromxyz](https://linux.die.net/man/3/im_de_fromxyz)** (3)*** **,** are provided as a convenience to the programmer.

See *****[im_lab2xyz](https://linux.die.net/man/3/im_lab2xyz)** (3)*** for an explanation of the various colour spaces VIPS supports and how to convert between them.

## Return Value

The functions return 0 on success and -1 on error.

## See Also

***[im_col_xyz2rgb](https://linux.die.net/man/3/im_col_xyz2rgb)** (3)* , ***im_XYZ2rgb** (3)* , ***[im_de_fromxyz](https://linux.die.net/man/3/im_de_fromxyz)** (3)* .

## Copyright

National Gallery, 1990 - 1993

## Author

J.Ph. Laurent - 2/12/1992  
J. Cupitt - 21/7/93