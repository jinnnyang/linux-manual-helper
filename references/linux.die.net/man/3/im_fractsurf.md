---
title: "im_fractsurf(3): creates fractal surface - Linux man page"
source: "https://linux.die.net/man/3/im_fractsurf"
---

# im_fractsurf(3) - Linux man page

## Name

im_fractsurf - creates a fractal surface

## Synopsis

**#include <vips/vips.h>**

**int im_fractsurf(in, frdim, size)**  
**IMAGE *in;**  
**double frdim;**  
**int size;**

## Description

**im_fractsurf** creates a fracta surface. The program initially creates a gaussian noise image ( ***im_gausnoise** (3)* ) of sizes size x size. The image is then filtered ( ***im_flt_image_freq** (3)* ) in order to force the power spectrum to decay according to the desired fractal dimension frdim. The result is a one band float image and should be scaled for display.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***im_flt_image_freq** (3)* , ***im_gausnoise** (3)*

## Copyright

N. Dessipris,

## Author

N. Dessipris - 06/07/1990