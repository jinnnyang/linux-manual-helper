---
title: "ppmmix(1): blend together two PPM images - Linux man page"
source: "https://linux.die.net/man/1/ppmmix"
---

# ppmmix(1) - Linux man page

## Name

ppmmix - blend together two PPM images

## Synopsis

ppmmix *fadefactor ppmfile1 ppmfile2*

## Description

This program is part of **Netpbm** (1).

**ppmmix** reads two PPM images as input and mixes them together using the specified fade factor. The fade factor may be in the range from 0.0 (only ppmfile1's image data) to 1.0 (only ppmfile2's image data). Anything in between specifies a smooth blend between the two images.

The two images must have the same dimensions.

**pamcomp** is a more general alternative. It allows you to mix images of different size and to have the fade factor vary throughout the image (through the use of an alpha mask).

## See Also

**[pamcomp](https://linux.die.net/man/1/pamcomp)** (1), **ppm** (1)

## Author

Copyright © 1993 by Frank Neumann