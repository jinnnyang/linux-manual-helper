---
title: im_setbuf(3) - Linux man page
source: "https://linux.die.net/man/3/im_setbuf"
---

# im_setbuf(3) - Linux man page

## Name

im_setbuf - sets an image descriptor to keep an image in ram

## Synopsis

**#include <vips/vips.h>**

**IMAGE *im_setbuf(buffer_name)**  
**char *buffer_image;**

## Description

*****im_setbuf** (3)*** returns an image descriptor which, when written to, will save pels in a memory buffer. It is generally more convenient to call ***[im_open](https://linux.die.net/man/3/im_open)** (3)* .

## Return Value

The function returns a valid image descriptor on success or NULL on error.

## See Also

***[im_close](https://linux.die.net/man/3/im_close)** (3)* , ***[im_open](https://linux.die.net/man/3/im_open)** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 11/04/1990

## Referenced By

**[im_binfile](https://linux.die.net/man/3/im_binfile)** (3), **[im_black](https://linux.die.net/man/3/im_black)** (3), **[im_dif_std](https://linux.die.net/man/3/im_dif_std)** (3), **[im_init](https://linux.die.net/man/3/im_init)** (3), **[im_vips2mask](https://linux.die.net/man/3/im_vips2mask)** (3), **[im_writeline](https://linux.die.net/man/3/im_writeline)** (3)