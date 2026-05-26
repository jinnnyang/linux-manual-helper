---
title: "im_shiftright(3): bit shift operations - Linux man page"
source: "https://linux.die.net/man/3/im_shiftright"
---

# im_shiftright(3) - Linux man page

## Name

im_shiftleft, im_shiftright - bit shift operations

## Synopsis

**#include <vips/vips.h>**

**int im_shiftleft( in, out, n )**  
**IMAGE *in, *out;**  
**int n;**

**int im_shiftright( in, out, n )**  
**IMAGE *in, *out;**  
**int n;**

## Description

Shift integer images n bits left or right. Shifts on signed images are sign-preserving.

## Return Value

All functions return 0 on success and -1 on error.

## See Also

***[im_ifthenelse](https://linux.die.net/man/3/im_ifthenelse)** (3)* , ***[im_equal](https://linux.die.net/man/3/im_equal)** (3)* , ***[im_andimage](https://linux.die.net/man/3/im_andimage)** (3)* .

## Copyright

National Gallery, 1992

## Author

J. Cupitt