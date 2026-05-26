---
title: "im_black(3): make black image - Linux man page"
source: "https://linux.die.net/man/3/im_black"
---

# im_black(3) - Linux man page

## Name

im_black - make a black image

## Synopsis

**#include <vips/vips.h>**

**int im_black(out, x, y, bands)**  
**IMAGE *out;**  
**int x, y, bands;**

## Description

im_black() makes a black uchar image of the specified size and number of bands.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***im_openin** (3)* , ***[im_openout](https://linux.die.net/man/3/im_openout)** (3)* , ***[im_setbuf](https://linux.die.net/man/3/im_setbuf)** (3)* .

## Copyright

National Gallery 1990 - 1993

## Author

J. Cupitt - 11/04/1990

## Referenced By

**[im_demand_hint_array](https://linux.die.net/man/3/im_demand_hint_array)** (3), **[im_grey](https://linux.die.net/man/3/im_grey)** (3)