---
title: im_remosaic(3) - Linux man page
source: "https://linux.die.net/man/3/im_remosaic"
---

# im_remosaic(3) - Linux man page

## Name

im_remosaic - rebuild a mosaic, substituting filenames

## Synopsis

#include <vips/vips.h>

int im_remosaic( IMAGE *in, IMAGE *out,  
const char *old_str, const char *new_str )

## Description

*****im_remosaic** (3)*** works rather as im_global_balance(). It takes apart the mosaiced image in and rebuilds it, substituting images.

Unlike *****[im_global_balance](https://linux.die.net/man/3/im_global_balance)** (3)*** images are substituted based on their filenames. The rightmost occurence of the string old_str is swapped for new_str, that file is opened, and that image substituted for the old image.

It's convenient for multispectral images. You can mosaic one band, then use that mosaic as a template for mosaicing the others automatically.

## Return Value

Functions return 0 on success and -1 on error.

## See Also

***[im_global_balance](https://linux.die.net/man/3/im_global_balance)** (3)*