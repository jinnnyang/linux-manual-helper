---
title: im_openout(3) - Linux man page
source: "https://linux.die.net/man/3/im_openout"
---

# im_openout(3) - Linux man page

## Name

im_openout - sets an image descriptor corresponding to an output file

## Synopsis

**#include <vips/vips.h>**

**IMAGE *im_openout(file_name)**  
**char *file_name;**

## Description

*****im_openout** (3)*** returns a descriptor which when written to will write pels to file_name. This function has been replaced by ***[im_open](https://linux.die.net/man/3/im_open)** (3)* .

## Return Value

The function returns a valid image descriptor on success and NULL on error.

## See Also

***[im_open](https://linux.die.net/man/3/im_open)** (3)* , ***[im_close](https://linux.die.net/man/3/im_close)** (3)* , ***[im_mmapin](https://linux.die.net/man/3/im_mmapin)** (3)* , ***im_intro** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 22/04/1991

## Referenced By

**[im_binfile](https://linux.die.net/man/3/im_binfile)** (3), **[im_black](https://linux.die.net/man/3/im_black)** (3), **[im_vips2mask](https://linux.die.net/man/3/im_vips2mask)** (3), **[im_writeline](https://linux.die.net/man/3/im_writeline)** (3)