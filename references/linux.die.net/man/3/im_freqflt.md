---
title: im_freqflt(3) - Linux man page
source: "https://linux.die.net/man/3/im_freqflt"
---

# im_freqflt(3) - Linux man page

## Name

im_freqflt - filters an image with a float filter mask in the frequency domain

## Synopsis

**#include <vips/vips.h>**

**int im_freqflt(in, filtermask, out)**  
IMAGE *in, *filtermask, *out;

## Description

im_freqflt() performs filtering in the frequency domain of the input image held by the image descriptor in with a mask held by the descriptor filtermask and writes the result on the image descriptor out.

Image sizes should be power of two and less or equal to 512. All images should be one channel square images. Image filtermask is a non-complex one channel image created by im_create_fmask(). Input image can be any type. If input is complex, in and filtermask are multiplied using the function ***im_cmultim** (3)* .

If input is not complex then it is transformed into the frequency domain and then it is multiplied with the filtermask. In the latter case the result is inverse fourier transformed and clipped to the input image format using the function ***[im_clip2fmt](https://linux.die.net/man/3/im_clip2fmt)** (3)* .

## Return Value

The function returns 0 on success and -1 on error.

## Bugs

The function has not been fully tested.

## See Also

***[im_fwfft](https://linux.die.net/man/3/im_fwfft)** (3)* , ***[im_invfft](https://linux.die.net/man/3/im_invfft)** (3)* , ***[im_create_fmask](https://linux.die.net/man/3/im_create_fmask)** (3)* , ***im_cmultim** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 10/05/1991

## Referenced By

**[im_flt_imag_freq](https://linux.die.net/man/3/im_flt_imag_freq)** (3)