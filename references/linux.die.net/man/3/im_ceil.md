---
title: im_ceil(3) - Linux man page
source: "https://linux.die.net/man/3/im_ceil"
---

# im_ceil(3) - Linux man page

## Name

im_ceil - for each pixel, find the smallest integral value not less than

## Synopsis

#include <vips/vips.h>

int im_ceil( in, out )  
IMAGE *in, *out;

## Description

*****im_ceil** (3)*** finds the smallest integral value not less than. Copy for integer types, call ***[ceil](https://linux.die.net/man/3/ceil)** (3)* for float and complex types. Output type == input type.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_abs](https://linux.die.net/man/3/im_abs)** (3)* , ***[im_clip2fmt](https://linux.die.net/man/3/im_clip2fmt)** (3)* , ***[im_floor](https://linux.die.net/man/3/im_floor)** (3)*