---
title: im_minpos_vec(3) - Linux man page
source: "https://linux.die.net/man/3/im_minpos_vec"
---

# im_minpos_vec(3) - Linux man page

## Name

im_maxpos_vec, im_minpos_vec - Find highest or lowest pixel values

## Synopsis

```
#include <vips/vips.h>
int im_maxpos_vec( IMAGE *im, int *xpos, int *ypos, double *maxima, int
n );
int im_minpos_vec( IMAGE *im, int *xpos, int *ypos, double *minima, int
n );
```

## Description

*****im_maxpos_vec** (3)*** fills the arrays *xpos* and *ypos* with the x and y coordinates of the *n* pixels in the image *im* which have the highest values. It writes those values (at double-precsion) into the corresponding elements in the array *maxima* .

If there is a draw for the *n* th pixel, then which of the drawing pixels is used is not defined.

*****im_minpos_vec** (3)*** performs the same operation, looking for the lowest valued pixels.

## Return Value

The functions returns 0 on success and -1 on error.

## See Also

***[im_maxpos](https://linux.die.net/man/3/im_maxpos)** (3)* , ***[im_minpos](https://linux.die.net/man/3/im_minpos)** (3)*

## Copyright

Copyright 2006, The Nottingham Trent University. Copyright 2006, Tom Vajzovic.

## Author

Tom Vajzovic