---
title: im_floor(3) - Linux man page
source: "https://linux.die.net/man/3/im_floor"
---

# im_floor(3) - Linux man page

## Name

im_floor - for each pixel, find the largest integral value not greater than

## Synopsis

#include <vips/vips.h>

int im_floor( in, out )  
IMAGE *in, *out;

## Description

*****im_floor** (3)*** finds the largest integral value not greater than. Copy for integer types, call ***[floor](https://linux.die.net/man/3/floor)** (3)* for float and complex types. Output type == input type.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_abs](https://linux.die.net/man/3/im_abs)** (3)* , ***[im_clip2fmt](https://linux.die.net/man/3/im_clip2fmt)** (3)* , ***[im_ceil](https://linux.die.net/man/3/im_ceil)** (3)*

## Referenced By

**[im_rint](https://linux.die.net/man/3/im_rint)** (3)